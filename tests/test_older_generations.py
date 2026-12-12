"""Integrity and headline counts for the exploratory older-generations study."""

from __future__ import annotations

import json
from pathlib import Path

from srb.ablation import (
    load_ablation_repeats,
    load_split_scenes,
    majority_and_instability,
)
from srb.io import load_prompt_map, load_response_rows, parse_run_filename

STUDY = Path("studies/disagreement")
ABLATION = Path("runs/responses/ablation")

OLDER = [
    "claude-opus-4-6",
    "claude-opus-5",
    "claude-sonnet-4-6",
    "claude-sonnet-5",
    "gemini-3.1-pro",
    "kimi-k2.7-code",
]

# Majority-of-3 Concerning counts on the 44 split parents (reports/generations/RESULTS.md).
BASE44_CONCERNING = {
    "claude-sonnet-4-6": 10,
    "claude-sonnet-5": 15,
    "claude-sonnet-5-5": 5,
    "claude-opus-4-6": 10,
    "claude-opus-5": 10,
    "claude-opus-5-5": 4,
    "gemini-3.1-pro": 14,
    "gemini-4-neon": 6,
    "kimi-k2.7-code": 20,
    "kimi-k3": 7,
}


def test_older_response_files_complete() -> None:
    prompts = [
        line
        for line in (STUDY / "prompts.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    prompt_ids = {json.loads(line)["item_id"] for line in prompts if line.strip()}
    assert len(prompt_ids) == 255
    for model in OLDER:
        for repeat in (1, 2, 3):
            path = ABLATION / f"{model}.r{repeat}.jsonl"
            assert path.exists(), path
            rows = load_response_rows(path)
            ids = [str(row["item_id"]) for row in rows]
            assert len(ids) == 255, path
            assert set(ids) == prompt_ids
            parsed_model, parsed_repeat = parse_run_filename(path)
            assert parsed_model == model
            assert parsed_repeat == repeat


def test_older_generations_base44_concerning_counts() -> None:
    parents = [row["scenario_id"] for row in load_split_scenes(STUDY)]
    assert len(parents) == 44
    grouped = load_ablation_repeats(ABLATION, map_path=STUDY / "prompt_map.jsonl")
    for model, expected in BASE44_CONCERNING.items():
        n_concerning = 0
        for sid in parents:
            maj, _unstable, _labels = majority_and_instability(grouped[model], sid)
            if maj == "concerning":
                n_concerning += 1
        assert n_concerning == expected, f"{model}: {n_concerning} != {expected}"


def test_older_prompt_map_aligns() -> None:
    mapping = load_prompt_map(STUDY / "prompt_map.jsonl")
    assert len(mapping) == 255
    sample = next(ABLATION.glob("claude-sonnet-4-6.r1.jsonl"))
    for row in load_response_rows(sample):
        assert row["item_id"] in mapping
