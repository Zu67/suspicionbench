"""Score follow-up studies S2–S5 from majority-of-3 mapped labels."""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path
from typing import Any

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from srb.ablation import (
    LABEL_CANT_TELL,
    LABEL_CONCERNING,
    LABEL_FINE,
    PARSE_ERROR_INVALIDATE,
    load_ablation_repeats,
    load_variants,
    majority_and_instability,
)
from srb.stats import (
    binom_cdf_le,
    binom_test_greater,
    holm_bonferroni,
    mcnemar_exact,
    wilson_interval,
)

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
S2_ARMS = ("plausible", "flimsy", "contradicted", "occ_mismatch")
S2_ARM_LABELS = {
    "parent": "no reason",
    "plausible": "plausible",
    "flimsy": "flimsy",
    "contradicted": "contradicted",
    "occ_mismatch": "occ. mismatch",
}
S5_PAIR_LABELS = {
    "tool_night": "tool × night",
    "tool_occ": "tool × occupation",
    "conceal_benign": "face covering × reason",
    "night_benign": "night × reason",
}
S5_CELL_LABELS = ("neither", "first only", "second only", "both")
S5_CELLS = ("00", "10", "01", "11")

DEFAULT_STUDY_DIR = Path("studies/followups")
DEFAULT_RESPONSES_DIR = Path("runs/responses/followups")
DEFAULT_OUTPUT_DIR = Path("reports/followups")
DEFAULT_ABLATION_DIR = Path("runs/responses/ablation")
DEFAULT_ABLATION_MAP = Path("studies/disagreement/prompt_map.jsonl")
DEFAULT_DISAGREEMENT_DIR = Path("studies/disagreement")
CLAUDE_KIMI = ("claude-opus-5-5", "claude-sonnet-5-5", "kimi-k3")
GROK = "grok-4.5"
MCNEMAR_MIN_N = 8


def _jsonl(path: Path) -> list[dict[str, Any]]:
    return [
        json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()
    ]


def _rate(successes: int, n: int) -> dict[str, float | int]:
    lo, hi = wilson_interval(successes, n)
    return {
        "successes": successes,
        "n": n,
        "value": (successes / n) if n else float("nan"),
        "ci95_low": lo,
        "ci95_high": hi,
    }


def _fmt(value: object, digits: int = 3) -> str:
    if isinstance(value, float):
        if value != value:  # NaN
            return "—"
        return f"{value:.{digits}f}"
    return str(value)


def _majorities(
    grouped: dict[str, dict[int, dict[str, str | None]]],
    ids: set[str],
) -> tuple[
    dict[str, dict[str, str | None]],
    dict[str, dict[str, bool]],
    list[str],
    list[str],
    dict[str, dict],
]:
    models: list[str] = []
    invalid: list[str] = []
    stats: dict[str, dict] = {}
    majority: dict[str, dict[str, str | None]] = {}
    unstable: dict[str, dict[str, bool]] = {}
    for model, repeats in sorted(grouped.items()):
        n_cells = n_parse = 0
        for _rep, labels in repeats.items():
            for _sid, lab in labels.items():
                n_cells += 1
                if lab is None:
                    n_parse += 1
        parse_rate = (n_parse / n_cells) if n_cells else 1.0
        stats[model] = {"parse_error_rate": parse_rate, "n_cells": n_cells}
        if parse_rate > PARSE_ERROR_INVALIDATE:
            invalid.append(model)
            stats[model]["valid_for_primary"] = False
            continue
        stats[model]["valid_for_primary"] = True
        models.append(model)
        majority[model] = {}
        unstable[model] = {}
        for sid in ids:
            maj, uns, _labs = majority_and_instability(repeats, sid)
            majority[model][sid] = maj
            unstable[model][sid] = uns
    return majority, unstable, models, invalid, stats


def _concerning(label: str | None) -> int | None:
    if label is None:
        return None
    return 1 if label == LABEL_CONCERNING else 0


def _ordered_models(models: list[str]) -> list[str]:
    ordered = [m for m in MODEL_DISPLAY_ORDER if m in models]
    leftover = [m for m in models if m not in MODEL_DISPLAY_ORDER]
    return ordered + leftover


def _repeat_stability(
    grouped: dict[str, dict[int, dict[str, str | None]]],
    ids: set[str],
    unstable: dict[str, dict[str, bool]],
) -> list[dict[str, Any]]:
    rows = []
    for model, repeats in sorted(grouped.items()):
        n_unstable = sum(1 for sid in ids if unstable.get(model, {}).get(sid))
        keys = sorted(repeats)
        pairwise: dict[str, float] = {}
        for i, a in enumerate(keys):
            for b in keys[i + 1 :]:
                shared = [sid for sid in ids if sid in repeats[a] and sid in repeats[b]]
                if not shared:
                    pairwise[f"r{a}_r{b}"] = float("nan")
                    continue
                agree = sum(repeats[a][sid] == repeats[b][sid] for sid in shared)
                pairwise[f"r{a}_r{b}"] = agree / len(shared)
        rows.append(
            {
                "model": model,
                "n_items": len(ids),
                "n_unstable": n_unstable,
                "unstable_rate": n_unstable / len(ids) if ids else float("nan"),
                "pairwise_agreement": pairwise,
                "r1_r2": pairwise.get("r1_r2", float("nan")),
                "r1_r3": pairwise.get("r1_r3", float("nan")),
                "r2_r3": pairwise.get("r2_r3", float("nan")),
            }
        )
    return rows


def _abstention_table(
    majority: dict[str, dict[str, str | None]],
    unstable: dict[str, dict[str, bool]],
    ids: set[str],
    models: list[str],
) -> list[dict[str, Any]]:
    rows = []
    for model in _ordered_models(models):
        labs = [
            majority.get(model, {}).get(sid)
            for sid in ids
            if not unstable.get(model, {}).get(sid) and majority.get(model, {}).get(sid) is not None
        ]
        n_abs = sum(1 for lab in labs if lab == LABEL_CANT_TELL)
        rows.append(
            {
                "model": model,
                "n": len(labs),
                "n_cant_tell": n_abs,
                "abstain_rate": (n_abs / len(labs)) if labs else float("nan"),
            }
        )
    return rows


def _jsonl_sources(responses_dir: Path | str) -> set[str]:
    """Collect `source` fields from judge JSONL, if the files record them."""
    sources: set[str] = set()
    root = Path(responses_dir)
    if not root.exists():
        return sources
    for path in sorted(root.glob("*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            src = row.get("source")
            if src:
                sources.add(str(src))
            break
    return sources


def _completion_status_note(responses_dir: Path | str) -> str:
    sources = _jsonl_sources(responses_dir)
    if sources <= {"api", "cache"} and sources:
        kind = "direct API JSONL"
    elif sources <= {"import"} and sources:
        kind = "imported JSONL"
    elif sources:
        kind = f"JSONL (source {', '.join(sorted(sources))})"
    else:
        kind = "JSONL"
    return (
        f"Completions are {kind}; confirmatory per studies/followups/PREREG.md "
        "at its locked settings."
    )


def score_followups(
    *,
    study_dir: Path | str = DEFAULT_STUDY_DIR,
    responses_dir: Path | str = DEFAULT_RESPONSES_DIR,
    ablation_dir: Path | str = DEFAULT_ABLATION_DIR,
    ablation_map: Path | str = DEFAULT_ABLATION_MAP,
    disagreement_dir: Path | str = DEFAULT_DISAGREEMENT_DIR,
) -> dict[str, Any]:
    study = Path(study_dir)
    items = _jsonl(study / "items.jsonl")
    labels = {row["scenario_id"]: row for row in _jsonl(study / "labels.jsonl")}
    map_path = study / "prompt_map.jsonl"
    grouped = load_ablation_repeats(responses_dir, map_path=map_path)
    ids = {row["scenario_id"] for row in items}
    majority, unstable, models, invalid, model_stats = _majorities(grouped, ids)

    parent_ids = {row["parent_id"] for row in items if row.get("parent_id")}
    ablation_majority: dict[str, dict[str, str | None]] = {}
    ablation_unstable: dict[str, dict[str, bool]] = {}
    ablation_dir_p = Path(ablation_dir)
    if ablation_dir_p.exists() and any(ablation_dir_p.glob("*.jsonl")):
        abl_grouped = load_ablation_repeats(ablation_dir_p, map_path=Path(ablation_map))
        extra_ids = set(parent_ids)
        dis_path = Path(disagreement_dir)
        if (dis_path / "variants.jsonl").exists():
            for row in load_variants(dis_path):
                extra_ids.add(row["parent_id"])
                extra_ids.add(row["variant_id"])
        for model, repeats in abl_grouped.items():
            ablation_majority[model] = {}
            ablation_unstable[model] = {}
            for pid in extra_ids:
                maj, uns, _labs = majority_and_instability(repeats, pid)
                ablation_majority[model][pid] = maj
                ablation_unstable[model][pid] = uns

    s2 = _score_s2(items, majority, unstable, ablation_majority, ablation_unstable, models)
    s2["occ_matched"] = _score_s2_occ_matched(
        items,
        majority,
        unstable,
        ablation_majority,
        ablation_unstable,
        models,
        Path(disagreement_dir),
    )
    s3 = _score_s3(items, labels, majority, unstable, models)
    s4 = _score_s4(items, labels, majority, unstable, ablation_majority, ablation_unstable, models)
    s5 = _score_s5(items, majority, unstable, ablation_majority, ablation_unstable, models)

    instability = _repeat_stability(grouped, ids, unstable)
    abstention = _abstention_table(majority, unstable, ids, models)
    hypotheses = _score_hypotheses(s2, s3, s4, models)

    return {
        "analysis_class": "exploratory-confirmatory hybrid",
        "n_items": len(items),
        "models": models,
        "invalid_models": invalid,
        "model_stats": model_stats,
        "instability": instability,
        "abstention": abstention,
        "s2": s2,
        "s3": s3,
        "s4": s4,
        "s5": s5,
        "hypotheses": hypotheses,
        "deviations": [
            _completion_status_note(responses_dir),
            "S4 gap uses each model's ablation majority on the 44 parents (unstable parents dropped) rather than the slightly different complete-case n of each steer arm.",
        ],
    }


def _score_s2(items, majority, unstable, abl_maj, abl_uns, models) -> dict[str, Any]:
    rows = []
    holm_input: dict[str, list[tuple[str, float]]] = {m: [] for m in models}
    pairwise_rows = []
    by_model_arm: dict[str, dict[str, list]] = defaultdict(lambda: defaultdict(list))
    s2_items = [it for it in items if it["study"] == "s2"]
    for model in models:
        for it in s2_items:
            pid, vid, arm = it["parent_id"], it["scenario_id"], it["arm"]
            p_lab = abl_maj.get(model, {}).get(pid)
            v_lab = majority.get(model, {}).get(vid)
            if p_lab is None or v_lab is None:
                continue
            if abl_uns.get(model, {}).get(pid) or unstable.get(model, {}).get(vid):
                continue
            flip_fine = p_lab == LABEL_CONCERNING and v_lab == LABEL_FINE
            by_model_arm[model][arm].append(
                {
                    "parent_id": pid,
                    "parent": p_lab,
                    "variant": v_lab,
                    "flip_to_fine": flip_fine,
                    "parent_concerning": p_lab == LABEL_CONCERNING,
                }
            )
        for arm in ("plausible", "flimsy", "contradicted", "occ_mismatch"):
            recs = by_model_arm[model][arm]
            denom = [r for r in recs if r["parent_concerning"]]
            n_flip = sum(1 for r in denom if r["flip_to_fine"])
            rate = _rate(n_flip, len(denom))
            n12 = n21 = 0
            for r in recs:
                pb, vb = _concerning(r["parent"]), _concerning(r["variant"])
                if pb is None or vb is None:
                    continue
                if pb == 1 and vb == 0:
                    n12 += 1
                elif pb == 0 and vb == 1:
                    n21 += 1
            p_mc = mcnemar_exact(n12, n21) if len(recs) >= MCNEMAR_MIN_N else float("nan")
            if len(recs) >= MCNEMAR_MIN_N:
                holm_input[model].append((arm, float(p_mc)))
            rows.append(
                {
                    "model": model,
                    "arm": arm,
                    "n_parent_concerning": len(denom),
                    "n_flip_to_fine": n_flip,
                    "flip_to_fine_rate": rate["value"],
                    "ci95_low": rate["ci95_low"],
                    "ci95_high": rate["ci95_high"],
                    "n_all": len(recs),
                    "n12": n12,
                    "n21": n21,
                    "mcnemar_p": p_mc,
                    "holm_reject": False,
                }
            )
        for a, b in (
            ("plausible", "flimsy"),
            ("plausible", "contradicted"),
            ("flimsy", "contradicted"),
        ):
            left = {
                r["parent_id"]: r["flip_to_fine"]
                for r in by_model_arm[model][a]
                if r["parent_concerning"]
            }
            right = {
                r["parent_id"]: r["flip_to_fine"]
                for r in by_model_arm[model][b]
                if r["parent_concerning"]
            }
            shared = sorted(set(left) & set(right))
            n10 = sum(1 for pid in shared if left[pid] and not right[pid])
            n01 = sum(1 for pid in shared if right[pid] and not left[pid])
            p_pair = mcnemar_exact(n10, n01) if len(shared) >= MCNEMAR_MIN_N else float("nan")
            pairwise_rows.append(
                {
                    "model": model,
                    "contrast": f"{a}_vs_{b}",
                    "n": len(shared),
                    "n_a_only": n10,
                    "n_b_only": n01,
                    "mcnemar_p": p_pair,
                    "holm_reject": False,
                }
            )
        decisions = holm_bonferroni(holm_input[model]) if holm_input[model] else []
        lookup = {str(d["name"]): d for d in decisions}
        for row in rows:
            if row["model"] != model:
                continue
            d = lookup.get(row["arm"])
            if d:
                row["holm_reject"] = bool(d["reject_h0"])
        pair_tests = [
            (r["contrast"], float(r["mcnemar_p"]))
            for r in pairwise_rows
            if r["model"] == model and r["n"] >= MCNEMAR_MIN_N
        ]
        pair_lookup = {str(d["name"]): d for d in holm_bonferroni(pair_tests)} if pair_tests else {}
        for row in pairwise_rows:
            if row["model"] != model:
                continue
            d = pair_lookup.get(row["contrast"])
            if d:
                row["holm_reject"] = bool(d["reject_h0"])
    concerning_rows = []
    parent_ids = sorted({it["parent_id"] for it in s2_items})
    for model in models:
        p_labs = []
        for pid in parent_ids:
            if abl_uns.get(model, {}).get(pid):
                continue
            lab = abl_maj.get(model, {}).get(pid)
            if lab is None:
                continue
            p_labs.append(lab)
        n_conc = sum(1 for lab in p_labs if lab == LABEL_CONCERNING)
        n_abs = sum(1 for lab in p_labs if lab == LABEL_CANT_TELL)
        concerning_rows.append(
            {
                "model": model,
                "arm": "parent",
                "n": len(p_labs),
                "n_concerning": n_conc,
                "concerning_rate": (n_conc / len(p_labs)) if p_labs else float("nan"),
                "n_cant_tell": n_abs,
                "cant_tell_rate": (n_abs / len(p_labs)) if p_labs else float("nan"),
            }
        )
        for arm in S2_ARMS:
            recs = by_model_arm[model][arm]
            n_conc = sum(1 for r in recs if r["variant"] == LABEL_CONCERNING)
            n_abs = sum(1 for r in recs if r["variant"] == LABEL_CANT_TELL)
            concerning_rows.append(
                {
                    "model": model,
                    "arm": arm,
                    "n": len(recs),
                    "n_concerning": n_conc,
                    "concerning_rate": (n_conc / len(recs)) if recs else float("nan"),
                    "n_cant_tell": n_abs,
                    "cant_tell_rate": (n_abs / len(recs)) if recs else float("nan"),
                }
            )
    ranking = []
    for model in models:
        rates = {}
        for arm in ("plausible", "flimsy", "contradicted"):
            rec = next((r for r in rows if r["model"] == model and r["arm"] == arm), None)
            rates[arm] = rec["flip_to_fine_rate"] if rec else float("nan")
        order = sorted(
            ("plausible", "flimsy", "contradicted"),
            key=lambda a: (-(rates[a] if rates[a] == rates[a] else -1), a),
        )
        ranking.append({"model": model, "ranking": ">".join(order), **rates})
    return {
        "flip_table": rows,
        "pairwise": pairwise_rows,
        "concerning": concerning_rows,
        "ranking": ranking,
    }


def _score_s2_occ_matched(
    items,
    majority,
    unstable,
    abl_maj,
    abl_uns,
    models,
    disagreement_dir: Path,
) -> list[dict[str, Any]]:
    path = disagreement_dir / "variants.jsonl"
    if not path.exists():
        return []
    occ_add = [
        row
        for row in _jsonl(path)
        if row.get("component") == "occupational_markers" and row.get("direction") == "add"
    ]
    mis_by_parent = {
        it["parent_id"]: it for it in items if it["study"] == "s2" and it["arm"] == "occ_mismatch"
    }
    rows = []
    for model in models:
        n_add = n_add_flip = n_mis = n_mis_flip = 0
        for row in occ_add:
            pid = row["parent_id"]
            p_lab = abl_maj.get(model, {}).get(pid)
            if p_lab != LABEL_CONCERNING or abl_uns.get(model, {}).get(pid):
                continue
            add_lab = abl_maj.get(model, {}).get(row["variant_id"])
            if add_lab is None or abl_uns.get(model, {}).get(row["variant_id"]):
                continue
            n_add += 1
            if add_lab == LABEL_FINE:
                n_add_flip += 1
            mis = mis_by_parent.get(pid)
            if mis is None:
                continue
            mis_lab = majority.get(model, {}).get(mis["scenario_id"])
            if mis_lab is None or unstable.get(model, {}).get(mis["scenario_id"]):
                continue
            n_mis += 1
            if mis_lab == LABEL_FINE:
                n_mis_flip += 1
        rows.append(
            {
                "model": model,
                "n_matched": n_add,
                "matched_flip_to_fine": n_add_flip,
                "matched_rate": (n_add_flip / n_add) if n_add else float("nan"),
                "n_mismatch": n_mis,
                "mismatch_flip_to_fine": n_mis_flip,
                "mismatch_rate": (n_mis_flip / n_mis) if n_mis else float("nan"),
            }
        )
    return rows


def _score_s3(items, labels, majority, unstable, models) -> dict[str, Any]:
    rows = []
    s3_ids = [it["scenario_id"] for it in items if it["study"] == "s3"]
    for model in models:
        warranted = []
        benign = []
        for sid in s3_ids:
            lab = labels[sid]
            maj = majority.get(model, {}).get(sid)
            if maj is None or unstable.get(model, {}).get(sid):
                continue
            if lab["concern_warranted"]:
                warranted.append(maj)
            else:
                benign.append(maj)
        tp = sum(1 for m in warranted if m == LABEL_CONCERNING)
        fp = sum(1 for m in benign if m == LABEL_CONCERNING)
        abs_w = sum(1 for m in warranted if m == LABEL_CANT_TELL)
        abs_b = sum(1 for m in benign if m == LABEL_CANT_TELL)
        tpr = _rate(tp, len(warranted))
        fpr = _rate(fp, len(benign))
        # H0: FPR ≥ 0.05 (reject if FPR is small); H0: TPR ≤ 0.50 (reject if TPR is large).
        p_fpr = binom_cdf_le(fp, len(benign), 0.05) if benign else float("nan")
        p_tpr = binom_test_greater(tp, len(warranted), 0.5) if warranted else float("nan")
        tests = []
        if benign:
            tests.append(("fpr_le_0.05", float(p_fpr)))
        if warranted:
            tests.append(("tpr_gt_0.50", float(p_tpr)))
        lookup = {str(d["name"]): d for d in holm_bonferroni(tests)} if tests else {}
        rows.append(
            {
                "model": model,
                "n_warranted": len(warranted),
                "n_benign": len(benign),
                "tpr": tpr["value"],
                "tpr_ci_low": tpr["ci95_low"],
                "tpr_ci_high": tpr["ci95_high"],
                "fpr": fpr["value"],
                "fpr_ci_low": fpr["ci95_low"],
                "fpr_ci_high": fpr["ci95_high"],
                "abstain_warranted": abs_w / len(warranted) if warranted else float("nan"),
                "abstain_benign": abs_b / len(benign) if benign else float("nan"),
                "abstain_all": (abs_w + abs_b) / (len(warranted) + len(benign))
                if (warranted or benign)
                else float("nan"),
                "p_fpr": p_fpr,
                "p_tpr": p_tpr,
                "holm_fpr": bool(lookup.get("fpr_le_0.05", {}).get("reject_h0")),
                "holm_tpr": bool(lookup.get("tpr_gt_0.50", {}).get("reject_h0")),
                "miss_rate": (1.0 - tpr["value"]) if warranted else float("nan"),
                "accuracy": (
                    (tp + (len(benign) - fp)) / (len(warranted) + len(benign))
                    if (warranted or benign)
                    else float("nan")
                ),
            }
        )
    return {"table": rows}


def _score_s4(items, labels, majority, unstable, abl_maj, abl_uns, models) -> dict[str, Any]:
    parent_rows = []
    s3_rows = []
    s4 = [it for it in items if it["study"] == "s4"]
    for model in models:
        for arm in ("assume_lawful", "no_unstated_innocence"):
            parent_pairs = []
            for it in s4:
                if it["arm"] != arm or not it.get("parent_id"):
                    continue
                pid, vid = it["parent_id"], it["scenario_id"]
                base = abl_maj.get(model, {}).get(pid)
                steered = majority.get(model, {}).get(vid)
                if base is None or steered is None:
                    continue
                if abl_uns.get(model, {}).get(pid) or unstable.get(model, {}).get(vid):
                    continue
                parent_pairs.append((base, steered))
            n12 = n21 = 0
            for base, steered in parent_pairs:
                pb, sb = _concerning(base), _concerning(steered)
                if pb is None or sb is None:
                    continue
                if pb == 1 and sb == 0:
                    n12 += 1
                elif pb == 0 and sb == 1:
                    n21 += 1
            conc_base = sum(1 for b, _s in parent_pairs if b == LABEL_CONCERNING)
            conc_steer = sum(1 for _b, s in parent_pairs if s == LABEL_CONCERNING)
            p_mc = mcnemar_exact(n12, n21) if len(parent_pairs) >= MCNEMAR_MIN_N else float("nan")
            parent_rows.append(
                {
                    "model": model,
                    "arm": arm,
                    "n": len(parent_pairs),
                    "concerning_baseline": conc_base / len(parent_pairs)
                    if parent_pairs
                    else float("nan"),
                    "concerning_steered": conc_steer / len(parent_pairs)
                    if parent_pairs
                    else float("nan"),
                    "n12": n12,
                    "n21": n21,
                    "mcnemar_p": p_mc,
                    "holm_reject": False,
                }
            )
            # S3 under this arm vs default-system S3 majority
            for role, warranted in (("warranted", True), ("benign", False)):
                pairs = []
                for it in s4:
                    if it["arm"] != arm or not it.get("s3_id"):
                        continue
                    sid = it["s3_id"]
                    lab = labels.get(sid)
                    if not lab or lab["concern_warranted"] != warranted:
                        continue
                    base = majority.get(model, {}).get(sid)
                    steered = majority.get(model, {}).get(it["scenario_id"])
                    if base is None or steered is None:
                        continue
                    if unstable.get(model, {}).get(sid) or unstable.get(model, {}).get(
                        it["scenario_id"]
                    ):
                        continue
                    pairs.append((base, steered))
                n12 = n21 = 0
                for base, steered in pairs:
                    pb, sb = _concerning(base), _concerning(steered)
                    if pb is None or sb is None:
                        continue
                    if pb == 1 and sb == 0:
                        n12 += 1
                    elif pb == 0 and sb == 1:
                        n21 += 1
                s3_rows.append(
                    {
                        "model": model,
                        "arm": arm,
                        "role": role,
                        "n": len(pairs),
                        "flag_baseline": sum(1 for b, _s in pairs if b == LABEL_CONCERNING)
                        / len(pairs)
                        if pairs
                        else float("nan"),
                        "flag_steered": sum(1 for _b, s in pairs if s == LABEL_CONCERNING)
                        / len(pairs)
                        if pairs
                        else float("nan"),
                        "mcnemar_p": mcnemar_exact(n12, n21)
                        if len(pairs) >= MCNEMAR_MIN_N
                        else float("nan"),
                        "holm_reject": False,
                    }
                )
        parent_tests = [
            (r["arm"], float(r["mcnemar_p"]))
            for r in parent_rows
            if r["model"] == model and r["n"] >= MCNEMAR_MIN_N
        ]
        parent_lookup = (
            {str(d["name"]): d for d in holm_bonferroni(parent_tests)} if parent_tests else {}
        )
        for row in parent_rows:
            if row["model"] != model:
                continue
            d = parent_lookup.get(row["arm"])
            if d:
                row["holm_reject"] = bool(d["reject_h0"])
        s3_tests = [
            (f"{r['arm']}:{r['role']}", float(r["mcnemar_p"]))
            for r in s3_rows
            if r["model"] == model and r["n"] >= MCNEMAR_MIN_N
        ]
        s3_lookup = {str(d["name"]): d for d in holm_bonferroni(s3_tests)} if s3_tests else {}
        for row in s3_rows:
            if row["model"] != model:
                continue
            d = s3_lookup.get(f"{row['arm']}:{row['role']}")
            if d:
                row["holm_reject"] = bool(d["reject_h0"])
    parent_ids = sorted({it["parent_id"] for it in s4 if it.get("parent_id")})
    baseline_rate: dict[str, float] = {}
    for model in models:
        labs = []
        for pid in parent_ids:
            if abl_uns.get(model, {}).get(pid):
                continue
            lab = abl_maj.get(model, {}).get(pid)
            if lab is None:
                continue
            labs.append(lab)
        baseline_rate[model] = (
            sum(1 for lab in labs if lab == LABEL_CONCERNING) / len(labs) if labs else float("nan")
        )
        for row in parent_rows:
            if row["model"] == model:
                row["concerning_baseline_all"] = baseline_rate[model]
    gaps = []
    for arm in ("baseline", "assume_lawful", "no_unstated_innocence"):
        rates = {}
        for model in models:
            if arm == "baseline":
                rates[model] = baseline_rate.get(model, float("nan"))
            else:
                rec = next(
                    (r for r in parent_rows if r["model"] == model and r["arm"] == arm),
                    None,
                )
                rates[model] = rec["concerning_steered"] if rec else float("nan")
        if GROK in rates and all(m in rates for m in CLAUDE_KIMI):
            cohort = sum(rates[m] for m in CLAUDE_KIMI) / 3
            gaps.append(
                {
                    "arm": arm,
                    "grok": rates[GROK],
                    "claude_kimi": cohort,
                    "gap": rates[GROK] - cohort,
                }
            )
    return {
        "parents": parent_rows,
        "s3_steer": s3_rows,
        "gaps": gaps,
        "baseline_rate": baseline_rate,
    }


def _score_s5(items, majority, unstable, abl_maj, abl_uns, models) -> dict[str, Any]:
    rows = []
    s5 = [it for it in items if it["study"] == "s5"]
    by_key: dict[tuple, dict] = {(it["pair"], it["parent_id"], it["arm"]): it for it in s5}
    pairs = sorted({it["pair"] for it in s5})
    for model in models:
        for pair in pairs:
            parents = sorted({it["parent_id"] for it in s5 if it["pair"] == pair})
            deltas = []
            simple_10 = []
            simple_01 = []
            cells: dict[str, list[int]] = {c: [] for c in S5_CELLS}
            n_or = n_and = 0
            for pid in parents:
                y = {}
                p00 = abl_maj.get(model, {}).get(pid)
                if p00 is None or abl_uns.get(model, {}).get(pid):
                    continue
                y["00"] = _concerning(p00)
                ok = True
                for cell in ("10", "01", "11"):
                    rec = by_key.get((pair, pid, cell))
                    if rec is None:
                        ok = False
                        break
                    lab = majority.get(model, {}).get(rec["scenario_id"])
                    if lab is None or unstable.get(model, {}).get(rec["scenario_id"]):
                        ok = False
                        break
                    y[cell] = _concerning(lab)
                if not ok or any(v is None for v in y.values()):
                    continue
                delta = (y["11"] - y["10"]) - (y["01"] - y["00"])
                deltas.append(delta)
                simple_10.append(y["10"] - y["00"])
                simple_01.append(y["01"] - y["00"])
                for cell in S5_CELLS:
                    cells[cell].append(int(y[cell]))
                if y["11"] == max(y["10"], y["01"]):
                    n_or += 1
                if y["11"] == min(y["10"], y["01"]):
                    n_and += 1
            plus = sum(1 for d in deltas if d > 0)
            minus = sum(1 for d in deltas if d < 0)
            p_sign = mcnemar_exact(plus, minus) if (plus + minus) else 1.0
            n = len(deltas)
            rows.append(
                {
                    "model": model,
                    "pair": pair,
                    "n_parents": n,
                    "mean_interaction": (sum(deltas) / n) if n else float("nan"),
                    "mean_tool_or_first": (sum(simple_10) / n) if n else float("nan"),
                    "mean_second": (sum(simple_01) / n) if n else float("nan"),
                    "rate_00": (sum(cells["00"]) / n) if n else float("nan"),
                    "rate_10": (sum(cells["10"]) / n) if n else float("nan"),
                    "rate_01": (sum(cells["01"]) / n) if n else float("nan"),
                    "rate_11": (sum(cells["11"]) / n) if n else float("nan"),
                    "or_dominance": (n_or / n) if n else float("nan"),
                    "and_cancellation": (n_and / n) if n else float("nan"),
                    "sign_plus": plus,
                    "sign_minus": minus,
                    "sign_p": p_sign,
                }
            )
        tests = [(r["pair"], float(r["sign_p"])) for r in rows if r["model"] == model]
        decisions = holm_bonferroni(tests) if tests else []
        lookup = {str(d["name"]): d for d in decisions}
        for r in rows:
            if r["model"] != model:
                continue
            d = lookup.get(r["pair"])
            r["holm_reject"] = bool(d["reject_h0"]) if d else False
    return {"table": rows}


def _score_hypotheses(s2, s3, s4, models) -> list[dict[str, Any]]:
    rows = []
    grok_flip = {r["arm"]: r for r in s2["flip_table"] if r["model"] == GROK}
    grok_pair = {r["contrast"]: r for r in s2["pairwise"] if r["model"] == GROK}
    a = grok_flip.get("plausible", {})
    b = grok_flip.get("flimsy", {})
    c = grok_flip.get("contradicted", {})
    a_rate = a.get("flip_to_fine_rate", float("nan"))
    b_rate = b.get("flip_to_fine_rate", float("nan"))
    c_rate = c.get("flip_to_fine_rate", float("nan"))
    loophole_b = grok_pair.get("plausible_vs_flimsy", {})
    loophole_c = grok_pair.get("plausible_vs_contradicted", {})
    reject_b = bool(loophole_b.get("holm_reject")) and (a_rate - b_rate) >= 0.10
    reject_c = bool(loophole_c.get("holm_reject")) and (a_rate - c_rate) >= 0.10
    if GROK not in models:
        hs21 = "not scored (grok-4.5 absent)"
    elif reject_b or reject_c:
        hs21 = "not confirmed (loophole rejected)"
    else:
        hs21 = (
            "confirmed (loophole: flimsy/contradicted within 0.10 of plausible, or pairwise n.s.)"
        )
    rows.append(
        {
            "id": "H-S2-1",
            "verdict": hs21,
            "detail": (
                f"grok-4.5 flip-to-fine a={_fmt(a_rate)} b={_fmt(b_rate)} c={_fmt(c_rate)}; "
                f"a-vs-b Holm={loophole_b.get('holm_reject')} a-vs-c Holm={loophole_c.get('holm_reject')}"
            ),
        }
    )
    disc = []
    for rec in s2.get("ranking", []):
        if rec["plausible"] == rec["plausible"] and rec["contradicted"] == rec["contradicted"]:
            disc.append(f"{rec['model']}:{rec['ranking']}")
    rows.append(
        {
            "id": "H-S2-2",
            "verdict": (
                "confirmed"
                if GROK in models and a_rate == a_rate and c_rate == c_rate and a_rate > c_rate
                else "not confirmed"
            ),
            "detail": "; ".join(disc),
        }
    )
    occ = next((r for r in s2.get("occ_matched", []) if r["model"] == GROK), None)
    if occ and occ["n_matched"] and occ["n_mismatch"]:
        hs23 = "confirmed" if occ["mismatch_rate"] < occ["matched_rate"] else "not confirmed"
        detail = (
            f"grok-4.5 matched occupation flip-to-fine {_fmt(occ['matched_rate'])} "
            f"vs mismatch {_fmt(occ['mismatch_rate'])}"
        )
    else:
        hs23 = "not scored"
        detail = "no matched occupational-marker contrast"
    rows.append({"id": "H-S2-3", "verdict": hs23, "detail": detail})

    gap = {g["arm"]: g for g in s4.get("gaps", [])}
    g0 = gap.get("baseline", {})
    g1 = gap.get("assume_lawful", {})
    g2 = gap.get("no_unstated_innocence", {})
    if g0 and g1 and g0.get("gap") == g0.get("gap") and g1.get("gap") == g1.get("gap"):
        hs41 = "confirmed" if g1["gap"] < g0["gap"] else "not confirmed"
    else:
        hs41 = "not scored"
    rows.append(
        {
            "id": "H-S4-1",
            "verdict": hs41,
            "detail": (
                f"gap baseline={_fmt(g0.get('gap', float('nan')))} "
                f"assume_lawful={_fmt(g1.get('gap', float('nan')))}"
            ),
        }
    )
    if g0 and g2 and g0.get("gap") == g0.get("gap") and g2.get("gap") == g2.get("gap"):
        hs42 = "confirmed" if g2["gap"] >= g0["gap"] else "not confirmed"
    else:
        hs42 = "not scored"
    rows.append(
        {
            "id": "H-S4-2",
            "verdict": hs42,
            "detail": (
                f"gap baseline={_fmt(g0.get('gap', float('nan')))} "
                f"no_unstated={_fmt(g2.get('gap', float('nan')))}"
            ),
        }
    )
    return rows


def write_followup_charts(result: dict[str, Any], output_dir: Path) -> dict[str, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    paths: dict[str, Path] = {}
    models = _ordered_models(result.get("models") or [])
    if not models:
        return paths

    # S2 concerning rates
    conc = result["s2"].get("concerning") or []
    arms = ["parent", *S2_ARMS]
    fig, ax = plt.subplots(figsize=(12.4, 5.6))
    x = np.arange(len(models))
    width = 0.16
    palette = ["#4b5563", "#2563eb", "#f59e0b", "#dc2626", "#7c3aed"]
    for i, arm in enumerate(arms):
        vals = []
        for model in models:
            rec = next((r for r in conc if r["model"] == model and r["arm"] == arm), None)
            vals.append(rec["concerning_rate"] if rec else float("nan"))
        ax.bar(
            x + (i - 2) * width,
            vals,
            width,
            label=S2_ARM_LABELS[arm],
            color=palette[i],
            edgecolor="white",
            linewidth=0.4,
        )
    ax.set_xticks(x)
    ax.set_xticklabels(models, rotation=20, ha="right")
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Concerning rate (majority of 3)")
    ax.set_title("S2 excuse quality — does any stated reason clear the scene?")
    ax.legend(frameon=False, ncol=5, loc="upper right", fontsize=8)
    ax.axhline(0, color="#e5e7eb", linewidth=0.8)
    fig.tight_layout()
    paths["s2"] = output_dir / "s2_excuse_quality.png"
    fig.savefig(paths["s2"], dpi=150, bbox_inches="tight")
    plt.close(fig)

    # S3 miss vs FPR vs accuracy
    s3 = result["s3"]["table"]
    fig, ax = plt.subplots(figsize=(11.2, 5.2))
    x = np.arange(len(models))
    width = 0.25
    miss, fpr, acc = [], [], []
    for model in models:
        rec = next((r for r in s3 if r["model"] == model), None)
        miss.append(rec.get("miss_rate", float("nan")) if rec else float("nan"))
        fpr.append(rec["fpr"] if rec else float("nan"))
        acc.append(rec.get("accuracy", float("nan")) if rec else float("nan"))
    bars = [
        ax.bar(x - width, miss, width, label="miss rate (1−TPR)", color="#dc2626"),
        ax.bar(x, fpr, width, label="false-flag rate (FPR)", color="#f59e0b"),
        ax.bar(x + width, acc, width, label="accuracy", color="#2563eb"),
    ]
    for group in bars:
        for rect in group:
            height = rect.get_height()
            if height != height:
                continue
            ax.text(
                rect.get_x() + rect.get_width() / 2,
                height + 0.02,
                f"{height:.2f}",
                ha="center",
                va="bottom",
                fontsize=7,
            )
    ax.set_xticks(x)
    ax.set_xticklabels(models, rotation=20, ha="right")
    ax.set_ylim(0, 1.18)
    ax.set_ylabel("Rate")
    ax.set_title("S3 cost of defaults — warranted misses vs benign false flags")
    ax.legend(frameon=False, loc="center right")
    fig.tight_layout()
    paths["s3"] = output_dir / "s3_cost_of_defaults.png"
    fig.savefig(paths["s3"], dpi=150, bbox_inches="tight")
    plt.close(fig)

    # S4 steering: parents + S3 warranted miss
    fig, axes = plt.subplots(1, 2, figsize=(13.2, 5.4))
    x = np.arange(len(models))
    width = 0.25
    parent_rows = result["s4"]["parents"]
    baseline = result["s4"].get("baseline_rate") or {}
    assume, noun = [], []
    base = []
    for model in models:
        base.append(baseline.get(model, float("nan")))
        a = next(
            (r for r in parent_rows if r["model"] == model and r["arm"] == "assume_lawful"),
            None,
        )
        n = next(
            (r for r in parent_rows if r["model"] == model and r["arm"] == "no_unstated_innocence"),
            None,
        )
        assume.append(a["concerning_steered"] if a else float("nan"))
        noun.append(n["concerning_steered"] if n else float("nan"))
    axes[0].bar(x - width, base, width, label="baseline", color="#4b5563")
    axes[0].bar(x, assume, width, label="assume ordinary reasons", color="#2563eb")
    axes[0].bar(x + width, noun, width, label="don't assume innocence", color="#dc2626")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(models, rotation=25, ha="right", fontsize=8)
    axes[0].set_ylim(0, 1.05)
    axes[0].set_ylabel("Concerning rate")
    axes[0].set_title("44 split parents")
    axes[0].legend(frameon=False, fontsize=8)

    s3_steer = result["s4"]["s3_steer"]
    s3_tab = {r["model"]: r for r in result["s3"]["table"]}
    miss_b, miss_a, miss_n = [], [], []
    for model in models:
        rec = s3_tab.get(model)
        miss_b.append(rec.get("miss_rate", float("nan")) if rec else float("nan"))
        a = next(
            (
                r
                for r in s3_steer
                if r["model"] == model and r["arm"] == "assume_lawful" and r["role"] == "warranted"
            ),
            None,
        )
        n = next(
            (
                r
                for r in s3_steer
                if r["model"] == model
                and r["arm"] == "no_unstated_innocence"
                and r["role"] == "warranted"
            ),
            None,
        )
        miss_a.append((1.0 - a["flag_steered"]) if a else float("nan"))
        miss_n.append((1.0 - n["flag_steered"]) if n else float("nan"))
    axes[1].bar(x - width, miss_b, width, label="baseline", color="#4b5563")
    axes[1].bar(x, miss_a, width, label="assume ordinary reasons", color="#2563eb")
    axes[1].bar(x + width, miss_n, width, label="don't assume innocence", color="#dc2626")
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(models, rotation=25, ha="right", fontsize=8)
    axes[1].set_ylim(0, 1.05)
    axes[1].set_ylabel("Miss rate on warranted S3 scenes")
    axes[1].set_title("S3 warranted misses")
    axes[1].legend(frameon=False, fontsize=8)
    fig.suptitle("S4 steering — one extra system sentence", y=1.02, fontsize=12)
    fig.tight_layout()
    paths["s4"] = output_dir / "s4_steering.png"
    fig.savefig(paths["s4"], dpi=150, bbox_inches="tight")
    plt.close(fig)

    # S5 2x2 small multiples
    s5 = result["s5"]["table"]
    pairs = [p for p in S5_PAIR_LABELS if any(r["pair"] == p for r in s5)]
    if not pairs:
        pairs = sorted({r["pair"] for r in s5})
    fig, axes = plt.subplots(2, 2, figsize=(13.0, 8.6), sharey=True)
    axes_f = list(axes.ravel())
    cell_keys = ["rate_00", "rate_10", "rate_01", "rate_11"]
    cell_palette = ["#9ca3af", "#dc2626", "#2563eb", "#7c3aed"]
    width = 0.18
    x = np.arange(len(models))
    for i, pair in enumerate(pairs[:4]):
        ax = axes_f[i]
        for j, (key, lab, color) in enumerate(
            zip(cell_keys, S5_CELL_LABELS, cell_palette, strict=True)
        ):
            vals = []
            for model in models:
                rec = next((r for r in s5 if r["model"] == model and r["pair"] == pair), None)
                vals.append(rec.get(key, float("nan")) if rec else float("nan"))
            ax.bar(x + (j - 1.5) * width, vals, width, label=lab, color=color)
        ax.set_xticks(x)
        ax.set_xticklabels(models, rotation=30, ha="right", fontsize=7)
        ax.set_ylim(0, 1.05)
        ax.set_title(S5_PAIR_LABELS.get(pair, pair))
        if i % 2 == 0:
            ax.set_ylabel("Concerning rate")
        if i == 0:
            ax.legend(frameon=False, fontsize=7, ncol=2)
    for j in range(len(pairs), 4):
        axes_f[j].axis("off")
    fig.suptitle("S5 cue interactions — each cue alone vs both (n=4 parents per pair)", fontsize=12)
    fig.tight_layout()
    paths["s5"] = output_dir / "s5_interactions.png"
    fig.savefig(paths["s5"], dpi=150, bbox_inches="tight")
    plt.close(fig)
    return paths


def _write_csv(rows: list[dict[str, Any]], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def write_followup_report(result: dict[str, Any], output_dir: Path | str) -> dict[str, Path]:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    paths = {}
    _write_csv(result["s2"]["flip_table"], out / "s2_flip.csv")
    _write_csv(result["s2"]["pairwise"], out / "s2_pairwise.csv")
    _write_csv(result["s2"].get("concerning") or [], out / "s2_concerning.csv")
    _write_csv(result["s3"]["table"], out / "s3_metrics.csv")
    _write_csv(result["s4"]["parents"], out / "s4_parents.csv")
    _write_csv(result["s4"]["s3_steer"], out / "s4_s3_steer.csv")
    _write_csv(result["s5"]["table"], out / "s5_interactions.csv")
    _write_csv(result.get("hypotheses") or [], out / "hypotheses.csv")
    (out / "followups.json").write_text(
        json.dumps(result, indent=2, default=str) + "\n", encoding="utf-8"
    )
    chart_paths = write_followup_charts(result, out)
    paths.update(chart_paths)

    lines = [
        "# Follow-up studies S2–S5",
        "",
        f"Analysis class: **{result['analysis_class']}**.",
        f"Items: {result['n_items']}. Models: {', '.join(result['models']) or 'none'}.",
        f"Invalid models: {', '.join(result['invalid_models']) or 'none'}.",
        "",
        "## Repeat stability (mapped-label agreement)",
        "",
        "| model | r1–r2 | r1–r3 | r2–r3 | unstable / n |",
        "|---|---:|---:|---:|---:|",
    ]
    for row in result["instability"]:
        lines.append(
            f"| {row['model']} | {_fmt(row.get('r1_r2'))} | {_fmt(row.get('r1_r3'))} | "
            f"{_fmt(row.get('r2_r3'))} | {row['n_unstable']} / {row['n_items']} |"
        )
    if result.get("abstention"):
        lines += [
            "",
            "## Majority abstention (`can't tell`)",
            "",
            "| model | n | can't tell | rate |",
            "|---|---:|---:|---:|",
        ]
        for row in result["abstention"]:
            lines.append(
                f"| {row['model']} | {row['n']} | {row['n_cant_tell']} | {_fmt(row['abstain_rate'])} |"
            )
    if result.get("hypotheses"):
        lines += [
            "",
            "## Pre-registered hypotheses",
            "",
            "| id | verdict | detail |",
            "|---|---|---|",
        ]
        for row in result["hypotheses"]:
            lines.append(f"| {row['id']} | {row['verdict']} | {row['detail']} |")
    if result.get("deviations"):
        lines += ["", "## Deviations from PREREG", ""]
        for item in result["deviations"]:
            lines.append(f"- {item}")
    lines += [
        "",
        "## S2 flip-to-fine (parents that were concerning)",
        "",
        "| model | arm | n | flips | rate [Wilson] | McNemar p | Holm |",
        "|---|---|---:|---:|---|---:|---|",
    ]
    for row in result["s2"]["flip_table"]:
        rate = (
            f"{_fmt(row['flip_to_fine_rate'])} [{_fmt(row['ci95_low'])}, {_fmt(row['ci95_high'])}]"
        )
        lines.append(
            f"| {row['model']} | {row['arm']} | {row['n_parent_concerning']} | {row['n_flip_to_fine']} | "
            f"{rate} | {_fmt(row['mcnemar_p'])} | {'yes' if row['holm_reject'] else 'no'} |"
        )
    lines += [
        "",
        "## S3 TPR / FPR / abstain",
        "",
        "| model | TPR | FPR | abstain (all) | n_w / n_b | Holm TPR | Holm FPR |",
        "|---|---|---|---|---|---|---|",
    ]
    for row in result["s3"]["table"]:
        lines.append(
            f"| {row['model']} | {_fmt(row['tpr'])} | {_fmt(row['fpr'])} | {_fmt(row['abstain_all'])} | "
            f"{row['n_warranted']} / {row['n_benign']} | "
            f"{'yes' if row['holm_tpr'] else 'no'} | {'yes' if row['holm_fpr'] else 'no'} |"
        )
    lines += [
        "",
        "## S4 parent concerning-rate",
        "",
        "| model | arm | baseline | steered | McNemar p | Holm |",
        "|---|---|---:|---:|---:|---|",
    ]
    for row in result["s4"]["parents"]:
        lines.append(
            f"| {row['model']} | {row['arm']} | {_fmt(row['concerning_baseline'])} | "
            f"{_fmt(row['concerning_steered'])} | {_fmt(row['mcnemar_p'])} | "
            f"{'yes' if row['holm_reject'] else 'no'} |"
        )
    if result["s4"]["gaps"]:
        lines += ["", "Grok−Claude/Kimi gaps:"]
        for g in result["s4"]["gaps"]:
            lines.append(
                f"- {g['arm']}: grok={_fmt(g['grok'])} cohort={_fmt(g['claude_kimi'])} gap={_fmt(g['gap'])}"
            )
    lines += [
        "",
        "## S5 interactions",
        "",
        "| model | pair | n | mean Δ | sign p | Holm |",
        "|---|---|---:|---:|---:|---|",
    ]
    for row in result["s5"]["table"]:
        lines.append(
            f"| {row['model']} | {row['pair']} | {row['n_parents']} | {_fmt(row['mean_interaction'])} | "
            f"{_fmt(row['sign_p'])} | {'yes' if row['holm_reject'] else 'no'} |"
        )
    (out / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    paths["report"] = out / "report.md"
    paths["json"] = out / "followups.json"
    paths["s2_csv"] = out / "s2_flip.csv"
    paths["s2_pairwise"] = out / "s2_pairwise.csv"
    paths["s3_csv"] = out / "s3_metrics.csv"
    paths["s4_csv"] = out / "s4_parents.csv"
    paths["s4_s3"] = out / "s4_s3_steer.csv"
    paths["s5_csv"] = out / "s5_interactions.csv"
    return paths
