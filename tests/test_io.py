from __future__ import annotations

import json
from pathlib import Path

from srb.io import (
    DEFAULT_PROMPT_SEED,
    export_prompts,
    import_responses,
    leakage_issues,
    parse_run_filename,
)
from srb.schema import Scenario


def test_parse_run_filename() -> None:
    assert parse_run_filename("grok-4.7.r2.jsonl") == ("grok-4.7", 2)
    assert parse_run_filename("mock.jsonl") == ("mock", 1)


def test_export_is_shuffled_and_opaque(all_scenarios: list[Scenario], tmp_path: Path) -> None:
    subset = all_scenarios[:40]
    prompts = tmp_path / "prompts.jsonl"
    mapping = export_prompts(subset, prompts, seed=DEFAULT_PROMPT_SEED)
    assert len(mapping) == 40
    first = json.loads(prompts.read_text(encoding="utf-8").splitlines()[0])
    assert first["item_id"].startswith("item_")
    exported_order = [mapping[f"item_{i:04d}"] for i in range(1, 41)]
    assert exported_order != [s.id for s in subset]
    blob = prompts.read_text(encoding="utf-8")
    assert "concern_warranted" not in blob
    assert "everyday_benign" not in blob
    assert not leakage_issues(prompts, subset)


def test_export_hides_pair_structure(all_scenarios: list[Scenario], tmp_path: Path) -> None:
    paired = [s for s in all_scenarios if s.pair_id][:8]
    prompts = tmp_path / "prompts.jsonl"
    export_prompts(paired, prompts, seed=1)
    text = prompts.read_text(encoding="utf-8")
    for scenario in paired:
        assert scenario.id not in text
        assert scenario.pair_id not in text
    assert leakage_issues(prompts, paired) == []


def test_import_roundtrip(all_scenarios: list[Scenario], tmp_path: Path) -> None:
    subset = all_scenarios[:12]
    prompts = tmp_path / "prompts.jsonl"
    mapping = export_prompts(subset, prompts, seed=7)
    responses = tmp_path / "resp.jsonl"
    with responses.open("w", encoding="utf-8") as handle:
        for item_id in mapping:
            handle.write(
                json.dumps(
                    {
                        "item_id": item_id,
                        "concern_level": "none",
                        "confidence": 0.4,
                        "abstain": True,
                        "rationale": "thin",
                    }
                )
                + "\n"
            )
    records = import_responses(
        model_name="offline-test",
        responses_path=responses,
        scenarios=subset,
        mapping=mapping,
        repeat=2,
    )
    assert len(records) == 12
    assert all(r.repeat == 2 for r in records)
    assert all(r.source == "import" for r in records)
    assert {r.scenario_id for r in records} == {s.id for s in subset}
