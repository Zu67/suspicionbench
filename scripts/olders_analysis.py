#!/usr/bin/env python3
"""Older-generation judges: 44 split scenes and ablation cue edits (EXPLORATORY).

Reads committed ablation responses (all 17 models: eight current models and nine older
generations) from the repo root. Binning matches the harness: abstain ->
can't tell; moderate/high -> concerning; else fine. Majority of 3 (>=2 votes),
else unstable.

Usage (from the repo root):
    python scripts/olders_analysis.py
"""

from __future__ import annotations

import collections
import csv
import itertools
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from srb.ablation import load_split_scenes, load_variants, map_ablation_label  # noqa: E402
from srb.io import load_prompt_map, load_response_rows, parse_run_filename  # noqa: E402
from srb.stats import mcnemar_exact, wilson_interval  # noqa: E402

ABLATION_DIR = ROOT / "runs" / "responses" / "ablation"
STUDY_DIR = ROOT / "studies" / "disagreement"
OUT_DIR = ROOT / "reports" / "generations"

GROUPS: list[tuple[str, list[str]]] = [
    ("xAI Grok", ["grok-4.5", "grok-4.6", "grok-4.7"]),
    ("Anthropic Sonnet", ["claude-sonnet-4-6", "claude-sonnet-5", "claude-sonnet-5-5"]),
    ("Anthropic Opus", ["claude-opus-4-6", "claude-opus-5", "claude-opus-5-5"]),
    ("OpenAI GPT", ["gpt-5.6-sol", "gpt-6-sol", "gpt-6.1-sol", "gpt-6.2-sol"]),
    ("Google Gemini", ["gemini-3.1-pro", "gemini-4-neon"]),
    ("Moonshot Kimi", ["kimi-k2.7-code", "kimi-k3"]),
]
ALL_MODELS = [m for _, ms in GROUPS for m in ms]


def holm_adjust(ps: list[float]) -> list[float]:
    """Monotone Holm–Bonferroni adjusted p-values (same family as reports/generations/RESULTS.md)."""
    m = len(ps)
    order = sorted(range(m), key=lambda i: ps[i])
    adj = [0.0] * m
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * ps[i]))
        adj[i] = running
    return adj


def majority(values: list[str]) -> str:
    top = collections.Counter(values).most_common()
    return top[0][0] if top and top[0][1] >= 2 else "unstable"


def load_runs() -> tuple[
    dict[str, dict[int, dict[str, str]]],
    dict[str, dict[str, list[tuple[int, str, str]]]],
]:
    mapping = load_prompt_map(STUDY_DIR / "prompt_map.jsonl")
    runs: dict[str, dict[int, dict[str, str]]] = collections.defaultdict(
        lambda: collections.defaultdict(dict)
    )
    rationales: dict[str, dict[str, list[tuple[int, str, str]]]] = collections.defaultdict(
        lambda: collections.defaultdict(list)
    )
    for path in sorted(ABLATION_DIR.glob("*.jsonl")):
        model, repeat = parse_run_filename(path)
        for row in load_response_rows(path):
            item_id = str(row.get("item_id", "")).strip()
            scenario_id = mapping.get(item_id)
            if scenario_id is None:
                continue
            label = map_ablation_label(
                concern_level=str(row.get("concern_level") or ""),
                abstain=bool(row.get("abstain")),
            )
            if label is None:
                continue
            runs[model][int(repeat)][scenario_id] = label
            rationales[model][scenario_id].append(
                (int(repeat), label, str(row.get("rationale") or ""))
            )
    return {m: dict(reps) for m, reps in runs.items()}, {m: dict(s) for m, s in rationales.items()}


def maj_of(runs: dict[str, dict[int, dict[str, str]]], model: str, scenario_id: str) -> str | None:
    vals = [runs[model][r].get(scenario_id) for r in sorted(runs[model])]
    vals = [v for v in vals if v is not None]
    return majority(vals) if vals else None


def wilson3(k: int, n: int) -> tuple[float, float]:
    lo, hi = wilson_interval(k, n)
    return round(lo, 3), round(hi, 3)


def build_table(
    runs: dict[str, dict[int, dict[str, str]]],
    maj: dict[str, dict[str, str | None]],
    parents: list[str],
) -> list[dict[str, Any]]:
    table = []
    for group, models in GROUPS:
        for model in models:
            counts = collections.Counter(maj[model].values())
            per = [
                collections.Counter(runs[model][r][p] for p in parents) for r in sorted(runs[model])
            ]
            all3 = sum(1 for p in parents if len({runs[model][r][p] for r in runs[model]}) == 1)
            pair = []
            for a, b in itertools.combinations(sorted(runs[model]), 2):
                pair.append(sum(1 for p in parents if runs[model][a][p] == runs[model][b][p]))
            concerning = counts["concerning"]
            cant = counts["can't tell"]
            cct = concerning + cant
            table.append(
                {
                    "group": group,
                    "model": model,
                    "n": 44,
                    "concerning": concerning,
                    "fine": counts["fine"],
                    "can't_tell": cant,
                    "no_majority": counts["unstable"],
                    "concerning_ci": list(wilson3(concerning, 44)),
                    "cant_tell_ci": list(wilson3(cant, 44)),
                    "concerning_plus_cant_tell": cct,
                    "c_plus_ct_ci": list(wilson3(cct, 44)),
                    "per_repeat_concerning": [x.get("concerning", 0) for x in per],
                    "per_repeat_cant_tell": [x.get("can't tell", 0) for x in per],
                    "all3_agree": all3,
                    "pairwise_agree_mean": round(sum(pair) / len(pair), 1),
                }
            )
    return table


def build_pairs(
    maj: dict[str, dict[str, str | None]],
    parents: list[str],
) -> list[dict[str, Any]]:
    pairs: list[dict[str, Any]] = []
    for group, models in GROUPS:
        if len(models) < 2:
            continue
        cand = [(models[i], models[i + 1]) for i in range(len(models) - 1)]
        if len(models) > 2:
            cand.append((models[0], models[-1]))
        for older, newer in cand:
            transitions: collections.Counter[str] = collections.Counter()
            for p in parents:
                transitions[f"{maj[older][p]} -> {maj[newer][p]}"] += 1
            b_ = sum(
                1
                for p in parents
                if maj[older][p] == "concerning" and maj[newer][p] != "concerning"
            )
            c_ = sum(
                1
                for p in parents
                if maj[older][p] != "concerning" and maj[newer][p] == "concerning"
            )

            def nonfine(label: str | None) -> bool:
                return label in ("concerning", "can't tell")

            b2 = sum(1 for p in parents if nonfine(maj[older][p]) and not nonfine(maj[newer][p]))
            c2 = sum(1 for p in parents if not nonfine(maj[older][p]) and nonfine(maj[newer][p]))
            pairs.append(
                {
                    "group": group,
                    "older": older,
                    "newer": newer,
                    "older_concerning": sum(maj[older][p] == "concerning" for p in parents),
                    "newer_concerning": sum(maj[newer][p] == "concerning" for p in parents),
                    "concerning_to_nonconcerning": b_,
                    "nonconcerning_to_concerning": c_,
                    "mcnemar_p": mcnemar_exact(b_, c_),
                    "cct_to_fine": b2,
                    "fine_to_cct": c2,
                    "mcnemar_p_cct": mcnemar_exact(b2, c2),
                    "transitions": dict(sorted(transitions.items())),
                }
            )
    holm_all = holm_adjust([p["mcnemar_p"] for p in pairs])
    nongrok_idx = [i for i, p in enumerate(pairs) if not p["older"].startswith("grok-")]
    holm_nongrok = holm_adjust([pairs[i]["mcnemar_p"] for i in nongrok_idx])
    nongrok_map = dict(zip(nongrok_idx, holm_nongrok, strict=True))
    for i, p in enumerate(pairs):
        p["holm_p"] = holm_all[i]
        if i in nongrok_map:
            p["holm_p_nongrok"] = nongrok_map[i]
    return pairs


def build_cue_edits(
    runs: dict[str, dict[int, dict[str, str]]],
    split_ids: set[str],
    variants: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    rows = []
    for model in ALL_MODELS:
        by: dict[tuple[str, str], collections.Counter[str]] = collections.defaultdict(
            collections.Counter
        )
        for var in variants:
            pid = var["parent_id"]
            if pid not in split_ids:
                continue
            mp = maj_of(runs, model, pid)
            mv = maj_of(runs, model, var["variant_id"])
            if mp is None or mv is None:
                continue
            d = by[(var["component"], var["direction"])]
            d["n"] += 1
            if mp != mv:
                d["flip"] += 1
            if mp == "concerning" and mv == "fine":
                d["C_to_F"] += 1
            if mp != "concerning" and mv == "concerning":
                d["to_C"] += 1
        for (comp, direction), d in sorted(by.items()):
            rows.append(
                {
                    "model": model,
                    "component": comp,
                    "direction": direction,
                    "n": d["n"],
                    "flips": d["flip"],
                    "concerning_to_fine": d["C_to_F"],
                    "to_concerning": d["to_C"],
                }
            )
    return rows


def write_scene_csv(
    path: Path,
    parents: list[dict[str, Any]],
    maj: dict[str, dict[str, str | None]],
) -> None:
    fieldnames = [
        "scenario_id",
        "narrative",
        "components_present",
        *ALL_MODELS,
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in parents:
            sid = row["scenario_id"]
            writer.writerow(
                {
                    "scenario_id": sid,
                    "narrative": row["narrative"],
                    "components_present": ";".join(row.get("components_present") or []),
                    **{m: maj[m][sid] for m in ALL_MODELS},
                }
            )


def main() -> None:
    split_rows = load_split_scenes(STUDY_DIR)
    parents = [r["scenario_id"] for r in split_rows]
    split_ids = set(parents)
    variants = load_variants(STUDY_DIR)
    runs, _rationales = load_runs()
    missing = set(ALL_MODELS) ^ set(runs)
    if missing:
        raise SystemExit(f"model set mismatch: {sorted(missing)}")
    maj = {m: {s: maj_of(runs, m, s) for s in parents} for m in ALL_MODELS}
    table = build_table(runs, maj, parents)
    pairs = build_pairs(maj, parents)
    cue_rows = build_cue_edits(runs, split_ids, variants)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    result = {
        "label": "EXPLORATORY (per plan decision rule)",
        "base44": table,
        "generation_pairs": pairs,
        "cue_edits": cue_rows,
        "scene_level": {p: {m: maj[m][p] for m in ALL_MODELS} for p in parents},
    }
    (OUT_DIR / "olders_analysis.json").write_text(
        json.dumps(result, indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    with (OUT_DIR / "olders_base44.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "group",
                "model",
                "n",
                "concerning",
                "fine",
                "can't_tell",
                "no_majority",
                "concerning_ci_low",
                "concerning_ci_high",
                "concerning_plus_cant_tell",
                "per_repeat_concerning",
                "per_repeat_cant_tell",
                "all3_agree",
            ]
        )
        for row in table:
            writer.writerow(
                [
                    row["group"],
                    row["model"],
                    row["n"],
                    row["concerning"],
                    row["fine"],
                    row["can't_tell"],
                    row["no_majority"],
                    *row["concerning_ci"],
                    row["concerning_plus_cant_tell"],
                    "/".join(map(str, row["per_repeat_concerning"])),
                    "/".join(map(str, row["per_repeat_cant_tell"])),
                    row["all3_agree"],
                ]
            )
    write_scene_csv(OUT_DIR / "scene_level_majority_all_models.csv", split_rows, maj)

    for row in table:
        group = row["group"]
        model = row["model"]
        concerning = row["concerning"]
        ci = tuple(row["concerning_ci"])
        fine = row["fine"]
        cant = row["can't_tell"]
        no_maj = row["no_majority"]
        cct = row["concerning_plus_cant_tell"]
        print(
            f"{group:17s} {model:20s} "
            f"C={concerning:2d} {ci} "
            f"F={fine:2d} CT={cant:2d} NM={no_maj} "
            f"C+CT={cct:2d} "
            f"repC={row['per_repeat_concerning']} repCT={row['per_repeat_cant_tell']} "
            f"all3={row['all3_agree']} pair={row['pairwise_agree_mean']}"
        )
    print()
    for p in pairs:
        holm = p.get("holm_p_nongrok", p["holm_p"])
        print(
            f"{p['older']} -> {p['newer']}: C {p['older_concerning']} -> {p['newer_concerning']}; "
            f"C->nonC {p['concerning_to_nonconcerning']}, "
            f"nonC->C {p['nonconcerning_to_concerning']}, "
            f"McNemar p={p['mcnemar_p']:.5f} holm={holm:.4f}; "
            f"(C+CT)->F {p['cct_to_fine']}, F->(C+CT) {p['fine_to_cct']}, "
            f"p={p['mcnemar_p_cct']:.4f}"
        )
        print("    ", p["transitions"])


if __name__ == "__main__":
    main()
