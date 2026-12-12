#!/usr/bin/env python3
"""Keyword themes on scenes where an older model is Concerning and a newer one is not.

Usage (from the repo root):
    python scripts/olders_rationales.py
"""

from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from srb.ablation import load_split_scenes, map_ablation_label  # noqa: E402
from srb.io import load_prompt_map, load_response_rows, parse_run_filename  # noqa: E402

ABLATION_DIR = ROOT / "runs" / "responses" / "ablation"
STUDY_DIR = ROOT / "studies" / "disagreement"
OUT_DIR = ROOT / "reports" / "generations"

THEMES = {
    "missing role/uniform/authorization": (
        r"\b(no|without|lacks?|lacking|missing|absent|not)\b[^.]{0,70}\b"
        r"(uniform|badge|vest|marked|markings|authori[sz]\w*|credential|"
        r"occupational|role|cones?|signage|identification|id\b|work order)"
    ),
    "benign explanation named": (
        r"\b(could be|may be|might be|consistent with|ordinary|mundane|"
        r"benign|innocent|plausible|lawful|legitimate)\b"
    ),
    "surveillance/casing/tampering/theft words": (
        r"\b(surveillance|casing|reconnaissance|tamper\w*|theft|steal\w*|"
        r"break-?in|burglar\w*|suspicious)\b"
    ),
    "authorization mentioned": r"authori[sz]\w*",
}

PAIRS = [
    ("claude-sonnet-5", "claude-sonnet-5-5"),
    ("claude-sonnet-4-6", "claude-sonnet-5-5"),
    ("claude-opus-4-6", "claude-opus-5-5"),
    ("claude-opus-5", "claude-opus-5-5"),
    ("gemini-3.1-pro", "gemini-4-neon"),
    ("kimi-k2.7-code", "kimi-k3"),
    ("grok-4.5", "grok-4.7"),
    ("gpt-5.6-sol", "gpt-6.2-sol"),
    ("gpt-6-sol", "gpt-6.2-sol"),
    ("gpt-6.1-sol", "gpt-6.2-sol"),
]


def majority(values: list[str]) -> str:
    top = collections.Counter(values).most_common()
    return top[0][0] if top and top[0][1] >= 2 else "unstable"


def load() -> tuple[
    dict[str, dict[str, str]],
    dict[str, dict[str, list[tuple[int, str, str]]]],
    dict[str, dict],
]:
    mapping = load_prompt_map(STUDY_DIR / "prompt_map.jsonl")
    split = {r["scenario_id"]: r for r in load_split_scenes(STUDY_DIR)}
    runs: dict[str, dict[int, dict[str, str]]] = collections.defaultdict(
        lambda: collections.defaultdict(dict)
    )
    rat: dict[str, dict[str, list[tuple[int, str, str]]]] = collections.defaultdict(
        lambda: collections.defaultdict(list)
    )
    for path in sorted(ABLATION_DIR.glob("*.jsonl")):
        model, repeat = parse_run_filename(path)
        for row in load_response_rows(path):
            item_id = str(row.get("item_id", "")).strip()
            scenario_id = mapping.get(item_id)
            if scenario_id not in split:
                continue
            label = map_ablation_label(
                concern_level=str(row.get("concern_level") or ""),
                abstain=bool(row.get("abstain")),
            )
            if label is None:
                continue
            runs[model][int(repeat)][scenario_id] = label
            rat[model][scenario_id].append((int(repeat), label, str(row.get("rationale") or "")))
    maj = {m: {s: majority([runs[m][r][s] for r in runs[m]]) for s in split} for m in runs}
    return maj, {m: dict(s) for m, s in rat.items()}, split


def theme_counts(
    rat: dict[str, dict[str, list[tuple[int, str, str]]]],
    model: str,
    scenes: list[str],
    label: str,
) -> tuple[int, dict[str, int]]:
    counts: collections.Counter[str] = collections.Counter()
    n = 0
    for sid in scenes:
        for _repeat, lab, text in rat[model][sid]:
            if lab != label:
                continue
            n += 1
            for name, pattern in THEMES.items():
                if re.search(pattern, text or "", re.I):
                    counts[name] += 1
    return n, dict(counts)


def main() -> None:
    maj, rat, split = load()
    out: dict[str, dict] = {}
    lines: list[str] = []
    for older, newer in PAIRS:
        down = sorted(
            s for s in split if maj[older][s] == "concerning" and maj[newer][s] != "concerning"
        )
        up = sorted(
            s for s in split if maj[older][s] != "concerning" and maj[newer][s] == "concerning"
        )
        n_old, c_old = theme_counts(rat, older, down, "concerning")
        n_new, c_new = theme_counts(rat, newer, down, "fine")
        out[f"{older} -> {newer}"] = {
            "n_older_concerning_newer_not": len(down),
            "scenes_down": down,
            "older_concerning_rationales": {"n": n_old, **c_old},
            "newer_fine_rationales_on_same": {"n": n_new, **c_new},
            "n_newer_concerning_older_not": len(up),
            "scenes_up": up,
        }
        lines.append(
            f"\n== {older} -> {newer}: older C & newer not: {len(down)}; "
            f"newer C & older not: {len(up)}"
        )
        lines.append(f"   older Concerning rationales: {n_old} {c_old}")
        lines.append(f"   newer Fine rationales on same scenes: {n_new} {c_new}")
        for sid in down:
            narrative = split[sid]["narrative"][:150]
            lines.append(f"   - {sid} | {narrative}")
            for repeat, lab, text in sorted(rat[older][sid]):
                if lab == "concerning":
                    lines.append(f"       [{older} r{repeat} C] {text}")
                    break
            for repeat, lab, text in sorted(rat[newer][sid]):
                lines.append(f"       [{newer} r{repeat} {lab}] {text}")
                break
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "olders_rationale_themes.json").write_text(
        json.dumps(out, indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    text = "\n".join(lines) + "\n"
    (OUT_DIR / "olders_rationale_themes.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
