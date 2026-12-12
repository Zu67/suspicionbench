#!/usr/bin/env python3
"""GPT older generations on the 44 split scenes: default vs low-counted-as-Concerning (EXPLORATORY).

Reads runs/responses/ablation/gpt-*.r{1,2,3}.jsonl and studies/disagreement. Run from the repo root:

    python scripts/olders_gpt_sensitivity.py

Writes reports/generations/gpt_sensitivity.txt and gpt_sensitivity.json.
Holm here is within the four GPT comparisons only. The 12-comparison family (8 non-Grok
pairs + 4 GPT pairs) used in reports/generations/RESULTS.md is in reports/generations/olders_analysis.json.
"""

from __future__ import annotations

import collections
import json
from pathlib import Path

from srb.ablation import load_split_scenes
from srb.io import load_prompt_map, load_response_rows
from srb.stats import mcnemar_exact

ROOT = Path(__file__).resolve().parent.parent
STUDY = ROOT / "studies/disagreement"
MODELS = ["gpt-5.6-sol", "gpt-6-sol", "gpt-6.1-sol", "gpt-6.2-sol"]
PAIRS = [(0, 1), (1, 2), (2, 3), (0, 3)]
CT = "can't tell"


def label(row: dict, low_is_concerning: bool) -> str:
    if row.get("abstain"):
        return CT
    levels = ("low", "moderate", "high") if low_is_concerning else ("moderate", "high")
    return "concerning" if row.get("concern_level") in levels else "fine"


def majority(labels: list[str]) -> str:
    top = collections.Counter(labels).most_common(1)[0]
    return top[0] if top[1] >= 2 else "no majority"


def holm(ps: list[float]) -> list[float]:
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    out = [0.0] * len(ps)
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(ps) - rank) * ps[i]))
        out[i] = running
    return out


def main() -> None:
    prompt_map = load_prompt_map(STUDY / "prompt_map.jsonl")
    parents = [r["scenario_id"] for r in load_split_scenes(STUDY)]
    out: dict = {}
    lines: list[str] = []
    for low in (False, True):
        tag = "low_counted_as_concerning" if low else "default"
        lines.append(f"== {tag}")
        per_model: dict = {}
        for model in MODELS:
            runs: dict[int, dict[str, str]] = {}
            abstain_44 = []
            abstain_255 = []
            for r in (1, 2, 3):
                rows = list(
                    load_response_rows(ROOT / f"runs/responses/ablation/{model}.r{r}.jsonl")
                )
                runs[r] = {}
                a44 = 0
                for row in rows:
                    sid = prompt_map.get(str(row["item_id"]))
                    if sid in parents:
                        runs[r][sid] = label(row, low)
                        a44 += bool(row.get("abstain"))
                abstain_44.append(a44)
                abstain_255.append(sum(bool(row.get("abstain")) for row in rows))
            maj = {p: majority([runs[r][p] for r in (1, 2, 3)]) for p in parents}
            counts = collections.Counter(maj.values())
            per_model[model] = {
                "majority": maj,
                "concerning": counts["concerning"],
                "fine": counts["fine"],
                "cant_tell": counts[CT],
                "no_majority": counts["no majority"],
                "per_repeat_concerning": [
                    sum(runs[r][p] == "concerning" for p in parents) for r in (1, 2, 3)
                ],
                "abstain_per_repeat_44": abstain_44,
                "abstain_per_repeat_255": abstain_255,
            }
            m = per_model[model]
            lines.append(
                f"{model}: Concerning {m['concerning']}, Fine {m['fine']}, "
                f"Can't tell {m['cant_tell']}, No majority {m['no_majority']} | "
                f"per-repeat Concerning {m['per_repeat_concerning']} | "
                f"abstain per repeat on the 44 {abstain_44}, on all 255 {abstain_255}"
            )
        rows_out = []
        for a, b in PAIRS:
            old, new = per_model[MODELS[a]]["majority"], per_model[MODELS[b]]["majority"]
            out_n = sum(old[p] == "concerning" and new[p] != "concerning" for p in parents)
            in_n = sum(old[p] != "concerning" and new[p] == "concerning" for p in parents)
            rows_out.append(
                {
                    "older": MODELS[a],
                    "newer": MODELS[b],
                    "concerning_to_not": out_n,
                    "not_to_concerning": in_n,
                    "mcnemar_p": mcnemar_exact(out_n, in_n),
                }
            )
        for row, h in zip(rows_out, holm([r["mcnemar_p"] for r in rows_out]), strict=True):
            row["holm_within_gpt4"] = h
            lines.append(
                f"  {row['older']} -> {row['newer']}: out {row['concerning_to_not']}, "
                f"in {row['not_to_concerning']}, p={row['mcnemar_p']:.4f}, "
                f"Holm (4 GPT comparisons) {h:.4f}"
            )
        for m in per_model.values():
            del m["majority"]
        out[tag] = {"models": per_model, "pairs": rows_out}
    (ROOT / "reports/generations/gpt_sensitivity.txt").write_text("\n".join(lines) + "\n")
    (ROOT / "reports/generations/gpt_sensitivity.json").write_text(json.dumps(out, indent=1) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
