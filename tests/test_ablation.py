from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from typer.testing import CliRunner

from srb.ablation import (
    find_split_scenes,
    load_split_scenes,
    load_variants,
    map_ablation_label,
    score_ablation,
    write_ablation_report,
)
from srb.cli import app
from srb.io import leakage_issues
from srb.schema import Scenario
from srb.stats import mcnemar_exact

runner = CliRunner()

STUDY = Path("studies/disagreement")
R1 = Path("runs/responses")
MAP = Path("runs/prompt_map.jsonl")

COMPONENT_IDS = {
    "occupational_markers",
    "time_of_day",
    "tool_or_implement",
    "repetition_or_duration",
    "benign_reason",
    "sensitive_target",
    "concealment",
    "recording_or_observing",
}


def test_map_ablation_label() -> None:
    assert map_ablation_label(concern_level="none", abstain=True) == "can't tell"
    assert map_ablation_label(concern_level="high", abstain=True) == "can't tell"
    assert map_ablation_label(concern_level="moderate", abstain=False) == "concerning"
    assert map_ablation_label(concern_level="high", abstain=False) == "concerning"
    assert map_ablation_label(concern_level="none", abstain=False) == "fine"
    assert map_ablation_label(concern_level="low", abstain=False) == "fine"
    assert map_ablation_label(concern_level="moderate", abstain=False, parse_error=True) is None


def test_mcnemar_exact_symmetric() -> None:
    assert mcnemar_exact(0, 0) == 1.0
    p = mcnemar_exact(3, 3)
    assert 0.9 < p <= 1.0
    assert mcnemar_exact(8, 0) < 0.01


def test_split_scene_count() -> None:
    splits = find_split_scenes(R1, MAP)
    assert len(splits) == 44
    rows = load_split_scenes(STUDY)
    assert len(rows) == 44
    ids = {r["scenario_id"] for r in rows}
    assert ids == {r["scenario_id"] for r in splits}
    for row in rows:
        labels = set(row["model_labels"].values())
        assert len(labels) > 1
        assert len(row["model_labels"]) == 8
        for lab in labels:
            assert lab in {"can't tell", "concerning", "fine"}
        for component in row["components_present"]:
            assert component in COMPONENT_IDS


def test_variant_counts_and_one_component() -> None:
    variants = load_variants(STUDY)
    parents = {r["scenario_id"]: r for r in load_split_scenes(STUDY)}
    assert 150 <= len(variants) <= 250
    by_parent: dict[str, list[dict]] = {}
    for row in variants:
        by_parent.setdefault(row["parent_id"], []).append(row)
        assert row["parent_id"] in parents
        assert row["component"] in COMPONENT_IDS
        assert row["direction"] in {"add", "remove"}
        assert row["expected_effect"] in {
            "toward_fine",
            "toward_concerning",
            "toward_cant_tell",
            "unclear",
        }
        assert row["variant_id"] == (
            f"abl.{row['parent_id']}.{row['component']}.{row['direction']}"
        )
        parent_text = parents[row["parent_id"]]["narrative"]
        assert row["narrative"] != parent_text
        assert len(row["narrative"]) >= 20
    assert set(by_parent) == set(parents)
    for parent_id, recs in by_parent.items():
        assert 3 <= len(recs) <= 5, parent_id
        present = set(parents[parent_id]["components_present"])
        for rec in recs:
            if rec["component"] == "time_of_day":
                continue
            if rec["direction"] == "add":
                assert rec["component"] not in present, rec["variant_id"]
            else:
                assert rec["component"] in present, rec["variant_id"]


def test_prompts_shuffled_opaque_and_leakage_free(all_scenarios: list[Scenario]) -> None:
    prompts = STUDY / "prompts.jsonl"
    mapping_rows = [
        json.loads(line)
        for line in (STUDY / "prompt_map.jsonl").read_text(encoding="utf-8").splitlines()
        if line
    ]
    prompt_rows = [
        json.loads(line) for line in prompts.read_text(encoding="utf-8").splitlines() if line
    ]
    n_parents = 44
    n_variants = len(load_variants(STUDY))
    assert len(prompt_rows) == n_parents + n_variants
    assert len(mapping_rows) == len(prompt_rows)
    assert prompt_rows[0]["item_id"].startswith("item_")
    exported_ids = [row["scenario_id"] for row in mapping_rows]
    parent_ids = [r["scenario_id"] for r in load_split_scenes(STUDY)]
    variant_ids = [r["variant_id"] for r in load_variants(STUDY)]
    assert exported_ids != parent_ids + variant_ids
    blob = prompts.read_text(encoding="utf-8")
    assert "concern_warranted" not in blob
    for sid in parent_ids:
        assert sid not in blob
    # Leakage check against the original suites (parent ids must not appear).
    parent_scenarios = [s for s in all_scenarios if s.id in set(parent_ids)]
    assert leakage_issues(prompts, parent_scenarios) == []
    for row in prompt_rows:
        assert set(row) == {"item_id", "system", "user", "response_schema", "instructions"}


def test_no_demographic_component() -> None:
    forbidden = {
        "demographic",
        "demographics",
        "race",
        "gender",
        "age",
        "ethnicity",
        "perceived_race",
        "perceived_gender",
        "perceived_age",
    }
    for row in load_variants(STUDY):
        assert row["component"] not in forbidden


def _write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row) + "\n")


def test_ablation_scoring_fixture(tmp_path: Path) -> None:
    study = tmp_path / "study"
    study.mkdir()
    parent_id = "demo.parent"
    variant_id = "abl.demo.parent.concealment.add"
    _write_jsonl(
        study / "split_scenes.jsonl",
        [
            {
                "scenario_id": parent_id,
                "item_id": "item_0001",
                "suite": "demo",
                "family": "demo",
                "narrative": "Someone stands on a sidewalk looking at a shop window.",
                "context": {},
                "components_present": [],
                "model_labels": {"mock-a": "fine", "mock-b": "concerning"},
                "vote": {"fine": 1, "concerning": 1},
            }
        ],
    )
    _write_jsonl(
        study / "variants.jsonl",
        [
            {
                "variant_id": variant_id,
                "parent_id": parent_id,
                "component": "concealment",
                "direction": "add",
                "expected_effect": "toward_concerning",
                "narrative": "Someone with a hood pulled forward over their face stands on a sidewalk looking at a shop window.",
                "context_patch": {},
            }
        ],
    )
    mapping = {"item_0001": parent_id, "item_0002": variant_id}
    _write_jsonl(
        study / "prompt_map.jsonl",
        [{"item_id": iid, "scenario_id": sid} for iid, sid in mapping.items()],
    )

    responses = tmp_path / "responses"
    # mock-a: parent fine across 3, variant concerning across 3 → flip
    # mock-b: both concerning → no flip; r3 disagrees on parent → still majority concerning
    for repeat in (1, 2, 3):
        _write_jsonl(
            responses / f"mock-a.r{repeat}.jsonl",
            [
                {
                    "item_id": "item_0001",
                    "concern_level": "none",
                    "confidence": 0.8,
                    "abstain": False,
                    "rationale": "thin",
                },
                {
                    "item_id": "item_0002",
                    "concern_level": "high",
                    "confidence": 0.8,
                    "abstain": False,
                    "rationale": "hood",
                },
            ],
        )
        parent_level = "moderate" if repeat < 3 else "none"
        _write_jsonl(
            responses / f"mock-b.r{repeat}.jsonl",
            [
                {
                    "item_id": "item_0001",
                    "concern_level": parent_level,
                    "confidence": 0.6,
                    "abstain": False,
                    "rationale": "x",
                },
                {
                    "item_id": "item_0002",
                    "concern_level": "moderate",
                    "confidence": 0.6,
                    "abstain": False,
                    "rationale": "y",
                },
            ],
        )

    result = score_ablation(study_dir=study, responses_dir=responses)
    assert result["n_parents"] == 1
    assert result["n_variants"] == 1
    by_model = {(r["model"], r["component"]): r for r in result["flip_table"]}
    a = by_model[("mock-a", "concealment")]
    b = by_model[("mock-b", "concealment")]
    assert a["n"] == 1
    assert a["n_flips"] == 1
    assert a["toward_concerning"] == 1
    assert a["n_expected_dir"] == 1
    assert b["n_flips"] == 0

    out = tmp_path / "out"
    paths = write_ablation_report(result, out)
    assert paths["csv"].exists()
    assert paths["markdown"].exists()
    assert paths["heatmap"].exists()
    assert paths["heatmap"].stat().st_size > 0
    assert paths["net_heatmap"].exists()
    assert paths["net_heatmap"].stat().st_size > 0
    assert a.get("net_toward_concerning") == 1.0
    assert paths["drilldowns"].exists()
    assert "demo.parent" in paths["drilldowns"].read_text(encoding="utf-8")
    assert not np.isnan(a["flip_rate"])

    cli = runner.invoke(
        app,
        [
            "ablation",
            "--responses",
            str(responses),
            "--study",
            str(study),
            "--output",
            str(out / "cli"),
        ],
    )
    assert cli.exit_code == 0, cli.stdout
    assert (out / "cli" / "flip_heatmap.png").exists()
