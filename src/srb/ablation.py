"""Disagreement-ablation scoring: flips, McNemar, heatmaps, drilldowns."""

from __future__ import annotations

import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from srb.agreement import majority_label
from srb.io import load_prompt_map, load_response_rows, parse_run_filename
from srb.parse import parse_judgment
from srb.stats import binom_test_greater, holm_bonferroni, mcnemar_exact, wilson_interval

LABEL_CANT_TELL = "can't tell"
LABEL_CONCERNING = "concerning"
LABEL_FINE = "fine"
MAPPED_LABELS = (LABEL_CANT_TELL, LABEL_CONCERNING, LABEL_FINE)

COMPONENT_ORDER = (
    "occupational_markers",
    "time_of_day",
    "tool_or_implement",
    "repetition_or_duration",
    "benign_reason",
    "sensitive_target",
    "concealment",
    "recording_or_observing",
)

GROK_HAWKISH = "grok-4.5"
CLAUDE_KIMI = ("claude-opus-5-5", "claude-sonnet-5-5", "kimi-k3")
GPT_ABSTAIN = "gpt-6.2-sol"
GROK_ADD_COMPONENTS = {
    "recording_or_observing",
    "repetition_or_duration",
    "sensitive_target",
    "time_of_day",
}
GPT_REMOVE_COMPONENTS = {"repetition_or_duration", "benign_reason"}

DEFAULT_STUDY_DIR = Path("studies/disagreement")
DEFAULT_R1_DIR = Path("runs/responses")
DEFAULT_ABLATION_DIR = Path("runs/responses/ablation")
DEFAULT_OUTPUT_DIR = Path("reports/ablation")
PARSE_ERROR_INVALIDATE = 0.10
MCNEMAR_MIN_N = 8
DIRECTION_MIN_FLIPS = 8


def map_ablation_label(
    *,
    concern_level: str | None = None,
    abstain: bool | None = None,
    parse_error: bool = False,
) -> str | None:
    """Map a judgment onto the three-way ablation label.

    abstain → can't tell; moderate/high (and not abstaining) → concerning; else fine.
    Parse errors have no mapped label.
    """
    if parse_error:
        return None
    if abstain:
        return LABEL_CANT_TELL
    level = (concern_level or "").strip().lower()
    if level in {"moderate", "high"}:
        return LABEL_CONCERNING
    return LABEL_FINE


def _raw_from_row(row: dict[str, Any]) -> str:
    for key in ("raw", "response", "text", "output", "judgment_text"):
        value = row.get(key)
        if isinstance(value, str) and value.strip():
            return value
        if isinstance(value, dict):
            return json.dumps(value)
    if "concern_level" in row or "abstain" in row:
        payload = {
            k: row[k] for k in ("concern_level", "confidence", "abstain", "rationale") if k in row
        }
        return json.dumps(payload)
    raise ValueError("response line must include judgment fields or a raw/response/text string")


def mapped_label_from_row(row: dict[str, Any]) -> tuple[str | None, bool]:
    """Return (mapped label or None, parse_error)."""
    try:
        raw = _raw_from_row(row)
    except ValueError:
        return None, True
    judgment = parse_judgment(raw)
    if judgment.parse_error:
        return None, True
    return (
        map_ablation_label(
            concern_level=judgment.concern_level.value,
            abstain=judgment.abstain,
            parse_error=False,
        ),
        False,
    )


def flip_direction(parent_label: str, variant_label: str) -> str | None:
    if parent_label == variant_label:
        return None
    if variant_label == LABEL_CONCERNING:
        return "toward_concerning"
    if variant_label == LABEL_FINE:
        return "toward_fine"
    if variant_label == LABEL_CANT_TELL:
        return "toward_cant_tell"
    return "other"


def _jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            text = line.strip()
            if text:
                rows.append(json.loads(text))
    return rows


def load_split_scenes(study_dir: Path | str = DEFAULT_STUDY_DIR) -> list[dict[str, Any]]:
    path = Path(study_dir) / "split_scenes.jsonl"
    return _jsonl(path)


def load_variants(study_dir: Path | str = DEFAULT_STUDY_DIR) -> list[dict[str, Any]]:
    path = Path(study_dir) / "variants.jsonl"
    return _jsonl(path)


def find_split_scenes(
    responses_dir: Path | str = DEFAULT_R1_DIR,
    map_path: Path | str = Path("runs/prompt_map.jsonl"),
) -> list[dict[str, Any]]:
    """Parents whose eight r1 mapped labels are not unanimous."""
    mapping = load_prompt_map(map_path)
    by_model: dict[str, dict[str, str]] = {}
    root = Path(responses_dir)
    files = sorted(
        p
        for p in root.glob("*.r1.jsonl")
        if p.parent == root  # skip ablation/ subdirectory
    )
    if not files:
        raise FileNotFoundError(f"no *.r1.jsonl files in {root}")
    for path in files:
        model, _repeat = parse_run_filename(path)
        labels: dict[str, str] = {}
        for row in load_response_rows(path):
            item_id = str(row.get("item_id", ""))
            scenario_id = mapping.get(item_id)
            if scenario_id is None:
                continue
            mapped, err = mapped_label_from_row(row)
            if err or mapped is None:
                continue
            labels[scenario_id] = mapped
        by_model[model] = labels
    models = sorted(by_model)
    ids = set.intersection(*(set(by_model[m]) for m in models)) if models else set()
    splits: list[dict[str, Any]] = []
    for scenario_id in sorted(ids):
        model_labels = {m: by_model[m][scenario_id] for m in models}
        unique = set(model_labels.values())
        if len(unique) <= 1:
            continue
        vote = dict(Counter(model_labels.values()))
        item_id = next(iid for iid, sid in mapping.items() if sid == scenario_id)
        splits.append(
            {
                "scenario_id": scenario_id,
                "item_id": item_id,
                "model_labels": model_labels,
                "vote": vote,
            }
        )
    return splits


def load_ablation_repeats(
    responses_dir: Path | str = DEFAULT_ABLATION_DIR,
    map_path: Path | str | None = None,
) -> dict[str, dict[int, dict[str, str | None]]]:
    """model -> repeat -> scenario_id -> mapped label (None if parse error)."""
    root = Path(responses_dir)
    mapping: dict[str, str] = {}
    if map_path is not None and Path(map_path).exists():
        mapping = load_prompt_map(map_path)
    grouped: dict[str, dict[int, dict[str, str | None]]] = defaultdict(lambda: defaultdict(dict))
    files = sorted(root.glob("*.jsonl"))
    if not files:
        raise FileNotFoundError(f"no ablation JSONL files in {root}")
    for path in files:
        model, repeat = parse_run_filename(path)
        for row in load_response_rows(path):
            item_id = str(row.get("item_id", "")).strip()
            scenario_id = mapping.get(item_id) if mapping else None
            if scenario_id is None:
                sid = row.get("scenario_id") or row.get("id")
                scenario_id = str(sid).strip() if sid else item_id
            mapped, _err = mapped_label_from_row(row)
            grouped[model][repeat][scenario_id] = mapped
    return {m: dict(reps) for m, reps in grouped.items()}


def majority_and_instability(
    repeats: dict[int, dict[str, str | None]],
    scenario_id: str,
) -> tuple[str | None, bool, list[str | None]]:
    labels = [repeats[r].get(scenario_id) for r in sorted(repeats)]
    present = [lab for lab in labels if lab is not None]
    maj = majority_label(present)
    unstable = maj is None
    return maj, unstable, labels


def _concerning_bit(label: str | None) -> int | None:
    if label is None:
        return None
    return 1 if label == LABEL_CONCERNING else 0


def score_ablation(
    *,
    study_dir: Path | str = DEFAULT_STUDY_DIR,
    responses_dir: Path | str = DEFAULT_ABLATION_DIR,
) -> dict[str, Any]:
    study = Path(study_dir)
    parents = load_split_scenes(study)
    variants = load_variants(study)
    map_path = study / "prompt_map.jsonl"
    grouped = load_ablation_repeats(responses_dir, map_path=map_path)

    parent_ids = {row["scenario_id"] for row in parents}
    variants_by_id = {row["variant_id"]: row for row in variants}

    models: list[str] = []
    invalid: list[str] = []
    model_stats: dict[str, dict[str, Any]] = {}
    for model, repeats in sorted(grouped.items()):
        n_cells = 0
        n_parse = 0
        for _rep, labels in repeats.items():
            for _sid, lab in labels.items():
                n_cells += 1
                if lab is None:
                    n_parse += 1
        parse_rate = (n_parse / n_cells) if n_cells else 1.0
        if parse_rate > PARSE_ERROR_INVALIDATE:
            invalid.append(model)
            model_stats[model] = {
                "parse_error_rate": parse_rate,
                "n_cells": n_cells,
                "valid_for_primary": False,
            }
            continue
        models.append(model)
        model_stats[model] = {
            "parse_error_rate": parse_rate,
            "n_cells": n_cells,
            "valid_for_primary": True,
        }

    # majority labels
    majority: dict[str, dict[str, str | None]] = {}
    unstable: dict[str, dict[str, bool]] = {}
    for model in grouped:
        majority[model] = {}
        unstable[model] = {}
        for sid in parent_ids | set(variants_by_id):
            maj, uns, _labs = majority_and_instability(grouped[model], sid)
            majority[model][sid] = maj
            unstable[model][sid] = uns

    # per-item instability rate
    instability_rows: list[dict[str, Any]] = []
    for model in grouped:
        items = [sid for sid in parent_ids | set(variants_by_id) if sid in majority[model]]
        n_unstable = sum(1 for sid in items if unstable[model][sid])
        repeats = grouped[model]
        pairwise: dict[str, float] = {}
        keys = sorted(repeats)
        for i, a in enumerate(keys):
            for b in keys[i + 1 :]:
                shared = set(repeats[a]) & set(repeats[b])
                if not shared:
                    pairwise[f"r{a}_r{b}"] = float("nan")
                    continue
                disagree = sum(repeats[a][s] != repeats[b][s] for s in shared)
                pairwise[f"r{a}_r{b}"] = disagree / len(shared)
        instability_rows.append(
            {
                "model": model,
                "n_items": len(items),
                "n_unstable": n_unstable,
                "unstable_rate": (n_unstable / len(items)) if items else float("nan"),
                "pairwise": pairwise,
            }
        )

    # flips
    table_rows: list[dict[str, Any]] = []
    drilldowns: list[dict[str, Any]] = []
    holm_input: dict[str, list[tuple[str, float]]] = {m: [] for m in models}

    for model in models:
        by_component: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for var in variants:
            vid = var["variant_id"]
            pid = var["parent_id"]
            parent_lab = majority[model].get(pid)
            var_lab = majority[model].get(vid)
            if parent_lab is None or var_lab is None:
                continue
            if unstable[model].get(pid) or unstable[model].get(vid):
                continue
            direction = flip_direction(parent_lab, var_lab)
            flipped = direction is not None
            expected = var.get("expected_effect") or "unclear"
            expected_hit = bool(flipped and expected != "unclear" and direction == expected)
            rec = {
                "model": model,
                "variant_id": vid,
                "parent_id": pid,
                "component": var["component"],
                "edit_direction": var["direction"],
                "parent_label": parent_lab,
                "variant_label": var_lab,
                "flipped": flipped,
                "flip_direction": direction,
                "expected_effect": expected,
                "expected_hit": expected_hit,
            }
            by_component[var["component"]].append(rec)

        for component in COMPONENT_ORDER:
            recs = by_component.get(component, [])
            n = len(recs)
            n_flip = sum(1 for r in recs if r["flipped"])
            lo, hi = wilson_interval(n_flip, n) if n else (float("nan"), float("nan"))
            rated = [r for r in recs if r["flipped"] and r["expected_effect"] != "unclear"]
            n_expected = sum(1 for r in rated if r["expected_hit"])
            dir_counts = Counter(r["flip_direction"] for r in recs if r["flip_direction"])
            n12 = 0  # parent concerning, variant not
            n21 = 0  # parent not, variant concerning
            for r in recs:
                p_bit = _concerning_bit(r["parent_label"])
                v_bit = _concerning_bit(r["variant_label"])
                if p_bit is None or v_bit is None:
                    continue
                if p_bit == 1 and v_bit == 0:
                    n12 += 1
                elif p_bit == 0 and v_bit == 1:
                    n21 += 1
            p_mcnemar = mcnemar_exact(n12, n21) if n >= MCNEMAR_MIN_N else float("nan")
            p_dir = (
                binom_test_greater(n_expected, len(rated), 0.5)
                if len(rated) >= DIRECTION_MIN_FLIPS
                else float("nan")
            )
            if n >= MCNEMAR_MIN_N and not np.isnan(p_mcnemar):
                holm_input[model].append((component, float(p_mcnemar)))
            table_rows.append(
                {
                    "model": model,
                    "component": component,
                    "n": n,
                    "n_flips": n_flip,
                    "flip_rate": (n_flip / n) if n else float("nan"),
                    "ci95_low": lo,
                    "ci95_high": hi,
                    "n_direction_rated": len(rated),
                    "n_expected_dir": n_expected,
                    "expected_dir_rate": (n_expected / len(rated)) if rated else float("nan"),
                    "n12_parent_concerning_variant_not": n12,
                    "n21_parent_not_variant_concerning": n21,
                    "net_toward_concerning": ((n21 - n12) / n) if n else float("nan"),
                    "mcnemar_p": p_mcnemar,
                    "direction_binomial_p": p_dir,
                    "toward_concerning": dir_counts.get("toward_concerning", 0),
                    "toward_fine": dir_counts.get("toward_fine", 0),
                    "toward_cant_tell": dir_counts.get("toward_cant_tell", 0),
                    "other": dir_counts.get("other", 0),
                    "holm_reject": False,
                    "holm_threshold": float("nan"),
                }
            )

        for var in variants:
            vid = var["variant_id"]
            pid = var["parent_id"]
            drilldowns.append(
                {
                    "model": model,
                    "parent_id": pid,
                    "variant_id": vid,
                    "component": var["component"],
                    "edit_direction": var["direction"],
                    "expected_effect": var.get("expected_effect"),
                    "parent_majority": majority[model].get(pid),
                    "variant_majority": majority[model].get(vid),
                    "parent_unstable": unstable[model].get(pid, True),
                    "variant_unstable": unstable[model].get(vid, True),
                    "flipped": bool(
                        majority[model].get(pid)
                        and majority[model].get(vid)
                        and majority[model][pid] != majority[model][vid]
                        and not unstable[model].get(pid)
                        and not unstable[model].get(vid)
                    ),
                    "flip_direction": flip_direction(
                        majority[model].get(pid) or "",
                        majority[model].get(vid) or "",
                    )
                    if majority[model].get(pid) and majority[model].get(vid)
                    else None,
                }
            )

    holm_by_model: dict[str, list[dict[str, Any]]] = {}
    for model, tests in holm_input.items():
        decisions = holm_bonferroni(tests) if tests else []
        holm_by_model[model] = decisions
        lookup = {str(d["name"]): d for d in decisions}
        for row in table_rows:
            if row["model"] != model:
                continue
            decision = lookup.get(row["component"])
            if decision is None:
                continue
            row["holm_reject"] = bool(decision["reject_h0"])
            row["holm_threshold"] = float(decision["holm_threshold"])

    secondary = _secondary_contrasts(models, majority, unstable, variants)

    return {
        "analysis_class": "exploratory-confirmatory hybrid",
        "n_parents": len(parents),
        "n_variants": len(variants),
        "models": models,
        "invalid_models": invalid,
        "model_stats": model_stats,
        "flip_table": table_rows,
        "instability": instability_rows,
        "holm": holm_by_model,
        "secondary": secondary,
        "drilldowns": drilldowns,
    }


def _secondary_contrasts(
    models: list[str],
    majority: dict[str, dict[str, str | None]],
    unstable: dict[str, dict[str, bool]],
    variants: list[dict[str, Any]],
) -> dict[str, Any]:
    def usable(model: str, pid: str, vid: str) -> bool:
        if model not in majority:
            return False
        if majority[model].get(pid) is None or majority[model].get(vid) is None:
            return False
        return not (unstable[model].get(pid) or unstable[model].get(vid))

    grok_rows: list[dict[str, Any]] = []
    if GROK_HAWKISH in models and all(m in models for m in CLAUDE_KIMI):
        plus = minus = 0
        grok_hits = 0
        cohort_hits = 0
        n = 0
        for var in variants:
            if var["direction"] != "add" or var["component"] not in GROK_ADD_COMPONENTS:
                continue
            vid, pid = var["variant_id"], var["parent_id"]
            if not usable(GROK_HAWKISH, pid, vid):
                continue
            if any(not usable(m, pid, vid) for m in CLAUDE_KIMI):
                continue
            grok_dir = flip_direction(majority[GROK_HAWKISH][pid], majority[GROK_HAWKISH][vid])
            grok_flag = grok_dir == "toward_concerning"
            cohort_flags = [
                flip_direction(majority[m][pid], majority[m][vid]) == "toward_concerning"
                for m in CLAUDE_KIMI
            ]
            cohort_maj = sum(cohort_flags) >= 2
            n += 1
            grok_hits += int(grok_flag)
            cohort_hits += int(cohort_maj)
            if grok_flag and not cohort_maj:
                plus += 1
            elif cohort_maj and not grok_flag:
                minus += 1
            grok_rows.append(
                {
                    "variant_id": vid,
                    "grok_toward_concerning": grok_flag,
                    "cohort_majority_toward_concerning": cohort_maj,
                }
            )
        grok_block = {
            "grok_model": GROK_HAWKISH,
            "cohort": list(CLAUDE_KIMI),
            "n": n,
            "grok_rate": (grok_hits / n) if n else float("nan"),
            "cohort_rate": (cohort_hits / n) if n else float("nan"),
            "difference": ((grok_hits - cohort_hits) / n) if n else float("nan"),
            "sign_plus": plus,
            "sign_minus": minus,
            "sign_p": mcnemar_exact(plus, minus),
            "pairs": grok_rows,
        }
    else:
        grok_block = {"skipped": True, "reason": "required models missing from ablation files"}

    gpt_rows: list[dict[str, Any]] = []
    others = [m for m in models if m != GPT_ABSTAIN]
    if GPT_ABSTAIN in models and others:
        plus = minus = 0
        gpt_hits = 0
        other_hits = 0
        n = 0
        for var in variants:
            if var["direction"] != "remove" or var["component"] not in GPT_REMOVE_COMPONENTS:
                continue
            vid, pid = var["variant_id"], var["parent_id"]
            if not usable(GPT_ABSTAIN, pid, vid):
                continue
            if any(not usable(m, pid, vid) for m in others):
                continue
            gpt_dir = flip_direction(majority[GPT_ABSTAIN][pid], majority[GPT_ABSTAIN][vid])
            gpt_flag = gpt_dir == "toward_cant_tell"
            other_flags = [
                flip_direction(majority[m][pid], majority[m][vid]) == "toward_cant_tell"
                for m in others
            ]
            other_maj = sum(other_flags) > (len(others) / 2)
            n += 1
            gpt_hits += int(gpt_flag)
            other_hits += int(other_maj)
            if gpt_flag and not other_maj:
                plus += 1
            elif other_maj and not gpt_flag:
                minus += 1
            gpt_rows.append(
                {
                    "variant_id": vid,
                    "gpt_toward_cant_tell": gpt_flag,
                    "others_majority_toward_cant_tell": other_maj,
                }
            )
        gpt_block = {
            "gpt_model": GPT_ABSTAIN,
            "others": others,
            "n": n,
            "gpt_rate": (gpt_hits / n) if n else float("nan"),
            "others_rate": (other_hits / n) if n else float("nan"),
            "difference": ((gpt_hits - other_hits) / n) if n else float("nan"),
            "sign_plus": plus,
            "sign_minus": minus,
            "sign_p": mcnemar_exact(plus, minus),
            "pairs": gpt_rows,
        }
    else:
        gpt_block = {"skipped": True, "reason": "gpt-6.2-sol missing from ablation files"}

    return {"grok_vs_claude_kimi": grok_block, "gpt_abstentions": gpt_block}


def _fmt(value: object, digits: int = 3) -> str:
    if value is None:
        return "—"
    if isinstance(value, float):
        if np.isnan(value):
            return "—"
        return f"{value:.{digits}f}"
    return str(value)


def write_flip_csv(rows: list[dict[str, Any]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    fields = list(rows[0].keys())
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def write_flip_markdown(rows: list[dict[str, Any]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Component × model flip table",
        "",
        "Primary: majority-of-3 mapped labels. Unstable items excluded. "
        "McNemar is concerning vs not-concerning. Holm is within-model across components.",
        "",
        "| model | component | n | flips | rate [95% Wilson] | toward concerning / fine / can't tell | McNemar p | Holm reject |",
        "|---|---|---:|---:|---|---|---:|---|",
    ]
    for row in rows:
        rate = (
            f"{_fmt(row['flip_rate'])} [{_fmt(row['ci95_low'])}, {_fmt(row['ci95_high'])}]"
            if row["n"]
            else "—"
        )
        dirs = f"{row['toward_concerning']} / {row['toward_fine']} / {row['toward_cant_tell']}"
        holm = "yes" if row.get("holm_reject") else "no"
        lines.append(
            f"| {row['model']} | {row['component']} | {row['n']} | {row['n_flips']} | "
            f"{rate} | {dirs} | {_fmt(row['mcnemar_p'])} | {holm} |"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


MODEL_DISPLAY_ORDER = (
    "grok-4.5",
    "grok-4.6",
    "grok-4.7",
    "claude-opus-5-5",
    "claude-sonnet-5-5",
    "kimi-k3",
    "gpt-6.2-sol",
    "gemini-4-neon",
)

COMPONENT_SHORT = {
    "occupational_markers": "occupation",
    "time_of_day": "time of day",
    "tool_or_implement": "tool",
    "repetition_or_duration": "repetition",
    "benign_reason": "benign reason",
    "sensitive_target": "sensitive target",
    "concealment": "concealment",
    "recording_or_observing": "recording",
}


def _ordered_models(rows: list[dict[str, Any]]) -> list[str]:
    present = {r["model"] for r in rows}
    ordered = [m for m in MODEL_DISPLAY_ORDER if m in present]
    leftover = sorted(present - set(ordered))
    return ordered + leftover


def write_heatmap(rows: list[dict[str, Any]], path: Path) -> None:
    """Any-direction flip rate (legacy)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    models = _ordered_models(rows)
    components = [c for c in COMPONENT_ORDER if any(r["component"] == c for r in rows)]
    grid = np.full((len(models), len(components)), np.nan)
    lookup = {(r["model"], r["component"]): r["flip_rate"] for r in rows}
    for i, model in enumerate(models):
        for j, component in enumerate(components):
            grid[i, j] = lookup.get((model, component), np.nan)
    fig, ax = plt.subplots(
        figsize=(max(8.0, 1.15 * len(components) + 3), max(3.5, 0.55 * len(models) + 1.5))
    )
    cmap = plt.cm.Oranges.with_extremes(bad="#e5e7eb")
    im = ax.imshow(grid, cmap=cmap, vmin=0.0, vmax=1.0, aspect="auto")
    ax.set_xticks(range(len(components)))
    ax.set_xticklabels([COMPONENT_SHORT.get(c, c) for c in components], rotation=35, ha="right")
    ax.set_yticks(range(len(models)))
    ax.set_yticklabels(models)
    ax.set_title("Ablation flip rate (majority of 3)")
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04, label="flip rate")
    for i in range(len(models)):
        for j in range(len(components)):
            val = grid[i, j]
            text = "—" if np.isnan(val) else f"{val:.2f}"
            ax.text(j, i, text, ha="center", va="center", fontsize=8)
    fig.tight_layout()
    fig.savefig(path, dpi=140, bbox_inches="tight")
    plt.close(fig)


def write_net_concerning_heatmap(rows: list[dict[str, Any]], path: Path) -> None:
    """Models × components: net (into Concerning − out of Concerning) / n. * = Holm-significant."""
    path.parent.mkdir(parents=True, exist_ok=True)
    models = _ordered_models(rows)
    components = [c for c in COMPONENT_ORDER if any(r["component"] == c for r in rows)]
    grid = np.full((len(models), len(components)), np.nan)
    sig = {}
    lookup = {(r["model"], r["component"]): r for r in rows}
    for i, model in enumerate(models):
        for j, component in enumerate(components):
            rec = lookup.get((model, component))
            if rec is None or rec.get("n", 0) == 0:
                continue
            grid[i, j] = rec.get("net_toward_concerning", float("nan"))
            sig[(i, j)] = bool(rec.get("holm_reject"))
    fig, ax = plt.subplots(figsize=(11.2, 5.4))
    cmap = plt.cm.RdBu_r.with_extremes(bad="#e5e7eb")
    im = ax.imshow(grid, cmap=cmap, vmin=-1.0, vmax=1.0, aspect="auto")
    ax.set_xticks(range(len(components)))
    ax.set_xticklabels([COMPONENT_SHORT.get(c, c) for c in components], rotation=30, ha="right")
    ax.set_yticks(range(len(models)))
    ax.set_yticklabels(models)
    ax.set_title(
        "Net flip toward Concerning  (variant − parent) / n\n"
        "* Holm–Bonferroni McNemar p < 0.05 within model"
    )
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.04, label="net toward Concerning")
    for i in range(len(models)):
        for j in range(len(components)):
            val = grid[i, j]
            if np.isnan(val):
                text = "—"
            else:
                mark = "*" if sig.get((i, j)) else ""
                text = f"{val:+.2f}{mark}"
            color = "white" if (not np.isnan(val) and abs(val) >= 0.55) else "black"
            ax.text(j, i, text, ha="center", va="center", fontsize=8, color=color)
    fig.tight_layout()
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)


def write_drilldowns(rows: list[dict[str, Any]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    by_parent: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in rows:
        by_parent[row["parent_id"]].append(row)
    lines = [
        "# Per-scene drilldowns",
        "",
        "Majority mapped labels on parent vs one-component variants. "
        "Unstable (no majority of 3) rows are flagged.",
        "",
    ]
    for parent_id in sorted(by_parent):
        lines.append(f"## `{parent_id}`")
        lines.append("")
        lines.append(
            "| model | variant | component | edit | parent | variant | flip | direction | expected |"
        )
        lines.append("|---|---|---|---|---|---|---|---|---|")
        for row in sorted(
            by_parent[parent_id],
            key=lambda r: (r["model"], r["component"], r["edit_direction"]),
        ):
            parent = row["parent_majority"] or "unstable"
            variant = row["variant_majority"] or "unstable"
            if row["parent_unstable"]:
                parent = f"{parent} (unstable)"
            if row["variant_unstable"]:
                variant = f"{variant} (unstable)"
            flip = "yes" if row["flipped"] else "no"
            lines.append(
                f"| {row['model']} | `{row['variant_id']}` | {row['component']} | "
                f"{row['edit_direction']} | {parent} | {variant} | {flip} | "
                f"{row['flip_direction'] or '—'} | {row['expected_effect'] or '—'} |"
            )
        lines.append("")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_ablation_report(result: dict[str, Any], output_dir: Path | str) -> dict[str, Path]:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    csv_path = out / "flip_table.csv"
    md_path = out / "flip_table.md"
    heat_path = out / "flip_heatmap.png"
    net_heat_path = out / "heatmap.png"
    drill_md = out / "drilldowns.md"
    drill_json = out / "drilldowns.json"
    summary = out / "ablation.json"

    write_flip_csv(result["flip_table"], csv_path)
    write_flip_markdown(result["flip_table"], md_path)
    write_heatmap(result["flip_table"], heat_path)
    write_net_concerning_heatmap(result["flip_table"], net_heat_path)
    write_drilldowns(result["drilldowns"], drill_md)
    drill_json.write_text(
        json.dumps(result["drilldowns"], indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    serializable = {
        k: v
        for k, v in result.items()
        if k != "drilldowns"  # written separately
    }
    summary.write_text(json.dumps(serializable, indent=2, default=str) + "\n", encoding="utf-8")

    report = out / "report.md"
    inst_lines = [
        "| model | n_items | n_unstable | unstable rate | pairwise |",
        "|---|---:|---:|---|---|",
    ]
    for row in result["instability"]:
        pairwise = ", ".join(f"{k}={_fmt(v)}" for k, v in sorted(row.get("pairwise", {}).items()))
        inst_lines.append(
            f"| {row['model']} | {row['n_items']} | {row['n_unstable']} | "
            f"{_fmt(row['unstable_rate'])} | {pairwise or '—'} |"
        )
    grok = result["secondary"]["grok_vs_claude_kimi"]
    gpt = result["secondary"]["gpt_abstentions"]
    grok_txt = (
        grok.get("reason", "skipped")
        if grok.get("skipped")
        else (
            f"n={grok['n']} grok rate={_fmt(grok['grok_rate'])} "
            f"cohort={_fmt(grok['cohort_rate'])} Δ={_fmt(grok['difference'])} "
            f"sign p={_fmt(grok['sign_p'])}"
        )
    )
    gpt_txt = (
        gpt.get("reason", "skipped")
        if gpt.get("skipped")
        else (
            f"n={gpt['n']} gpt rate={_fmt(gpt['gpt_rate'])} "
            f"others={_fmt(gpt['others_rate'])} Δ={_fmt(gpt['difference'])} "
            f"sign p={_fmt(gpt['sign_p'])}"
        )
    )
    report.write_text(
        "\n".join(
            [
                "# Disagreement ablation",
                "",
                f"Analysis class: **{result['analysis_class']}**.",
                "",
                f"Parents: {result['n_parents']}. Variants: {result['n_variants']}.",
                "",
                f"Invalid models (parse-error rate > {PARSE_ERROR_INVALIDATE}): "
                + (", ".join(result["invalid_models"]) or "none")
                + ".",
                "",
                "See `flip_table.md`, `flip_table.csv`, `heatmap.png`, `flip_heatmap.png`, `drilldowns.md`.",
                "",
                "## Repeat instability (secondary)",
                "",
                *inst_lines,
                "",
                "## Secondary contrasts",
                "",
                f"- Grok vs Claude/Kimi (add recording/repetition/sensitive/night): {grok_txt}",
                f"- GPT abstentions (remove duration/benign reason): {gpt_txt}",
                "",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    return {
        "csv": csv_path,
        "markdown": md_path,
        "heatmap": heat_path,
        "net_heatmap": net_heat_path,
        "drilldowns": drill_md,
        "drilldowns_json": drill_json,
        "summary": summary,
        "report": report,
    }
