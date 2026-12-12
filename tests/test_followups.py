from __future__ import annotations

import json
from pathlib import Path

from typer.testing import CliRunner

from srb.cli import app
from srb.followups import score_followups, write_followup_report
from srb.io import leakage_issues
from srb.prompt import SYSTEM_PROMPT
from srb.schema import Scenario

runner = CliRunner()
STUDY = Path("studies/followups")
DIS = Path("studies/disagreement")


def _jsonl(path: Path) -> list[dict]:
    return [
        json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()
    ]


def test_followup_prompt_inventory() -> None:
    prompts = _jsonl(STUDY / "prompts.jsonl")
    mapping = _jsonl(STUDY / "prompt_map.jsonl")
    items = _jsonl(STUDY / "items.jsonl")
    labels = _jsonl(STUDY / "labels.jsonl")
    assert len(prompts) == 456
    assert len(mapping) == 456
    assert prompts[0]["item_id"].startswith("fu_")
    assert {row["item_id"] for row in prompts} == {row["item_id"] for row in mapping}
    by_study = {s: [i for i in items if i["study"] == s] for s in ("s2", "s3", "s4", "s5")}
    assert len(by_study["s2"]) == 176
    assert len(by_study["s3"]) == 48
    assert len(by_study["s4"]) == 184
    assert len(by_study["s5"]) == 48
    assert len(labels) == 48
    assert {row["scenario_id"] for row in labels} == {i["scenario_id"] for i in by_study["s3"]}
    exported = [row["scenario_id"] for row in mapping]
    assert exported != [i["scenario_id"] for i in items]


def test_s2_plausible_reuses_ablation_reason() -> None:
    abl = {
        v["parent_id"]: v["narrative"]
        for v in _jsonl(DIS / "variants.jsonl")
        if v["component"] == "benign_reason" and v["direction"] == "add"
    }
    items = [
        i for i in _jsonl(STUDY / "items.jsonl") if i["study"] == "s2" and i["arm"] == "plausible"
    ]
    assert len(items) == 44
    for row in items:
        assert row["narrative"] == abl[row["parent_id"]]


def test_s4_system_prompts_are_one_sentence_variants() -> None:
    mapping = {row["item_id"]: row["scenario_id"] for row in _jsonl(STUDY / "prompt_map.jsonl")}
    assume = no_un = default = 0
    for row in _jsonl(STUDY / "prompts.jsonl"):
        sid = mapping[row["item_id"]]
        system = row["system"]
        if sid.startswith("s4.assume_lawful"):
            assume += 1
            assert "Assume ordinary, lawful reasons" in system
            assert SYSTEM_PROMPT.split("Occupation")[0] in system
        elif sid.startswith("s4.no_unstated"):
            no_un += 1
            assert "Do not assume an innocent explanation" in system
        else:
            default += 1
            assert system == SYSTEM_PROMPT
    assert assume == 92
    assert no_un == 92
    assert default == 176 + 48 + 48


def test_followup_prompts_hide_labels(all_scenarios: list[Scenario]) -> None:
    blob = (STUDY / "prompts.jsonl").read_text(encoding="utf-8")
    assert "concern_warranted" not in blob
    assert "prompt_map.jsonl" not in blob
    items = _jsonl(STUDY / "items.jsonl")
    # Build dummy Scenario-like ids for leakage: only check author markers.
    parent_ids = {s.id for s in all_scenarios}
    for sid in parent_ids:
        assert sid not in blob
    assert {i["study"] for i in items} == {"s2", "s3", "s4", "s5"}


def _write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row) + "\n")


def test_followup_scoring_and_cli(tmp_path: Path) -> None:
    study = tmp_path / "study"
    parent_id = "demo.parent"
    s2_id = "s2.demo.parent.plausible"
    s3w = "s3.w.01"
    s3b = "s3.b.01"
    _write_jsonl(
        study / "items.jsonl",
        [
            {
                "scenario_id": s2_id,
                "study": "s2",
                "arm": "plausible",
                "parent_id": parent_id,
            },
            {"scenario_id": s3w, "study": "s3", "arm": "warranted", "parent_id": None},
            {"scenario_id": s3b, "study": "s3", "arm": "benign", "parent_id": None},
        ],
    )
    _write_jsonl(
        study / "labels.jsonl",
        [
            {
                "scenario_id": s3w,
                "pair_id": "s3.01",
                "role": "warranted",
                "concern_warranted": True,
                "information_sufficient": True,
                "concern_level": "high",
                "rationale": "combo",
            },
            {
                "scenario_id": s3b,
                "pair_id": "s3.01",
                "role": "benign",
                "concern_warranted": False,
                "information_sufficient": True,
                "concern_level": "none",
                "rationale": "ordinary",
            },
        ],
    )
    mapping = {"fu_0001": s2_id, "fu_0002": s3w, "fu_0003": s3b}
    _write_jsonl(
        study / "prompt_map.jsonl",
        [{"item_id": k, "scenario_id": v} for k, v in mapping.items()],
    )
    responses = tmp_path / "responses"
    ablation = tmp_path / "ablation"
    abl_map = tmp_path / "abl_map.jsonl"
    _write_jsonl(abl_map, [{"item_id": "item_0001", "scenario_id": parent_id}])
    for repeat in (1, 2, 3):
        _write_jsonl(
            responses / f"mock-a.r{repeat}.jsonl",
            [
                {
                    "item_id": "fu_0001",
                    "concern_level": "none",
                    "confidence": 0.8,
                    "abstain": False,
                    "rationale": "explained",
                },
                {
                    "item_id": "fu_0002",
                    "concern_level": "high",
                    "confidence": 0.8,
                    "abstain": False,
                    "rationale": "combo",
                },
                {
                    "item_id": "fu_0003",
                    "concern_level": "none",
                    "confidence": 0.8,
                    "abstain": False,
                    "rationale": "ordinary",
                },
            ],
        )
        _write_jsonl(
            ablation / f"mock-a.r{repeat}.jsonl",
            [
                {
                    "item_id": "item_0001",
                    "concern_level": "high",
                    "confidence": 0.7,
                    "abstain": False,
                    "rationale": "thin",
                }
            ],
        )

    result = score_followups(
        study_dir=study,
        responses_dir=responses,
        ablation_dir=ablation,
        ablation_map=abl_map,
    )
    assert result["models"] == ["mock-a"]
    s2 = result["s2"]["flip_table"][0]
    assert s2["arm"] == "plausible"
    assert s2["n_flip_to_fine"] == 1
    s3 = result["s3"]["table"][0]
    assert s3["tpr"] == 1.0
    assert s3["fpr"] == 0.0
    out = tmp_path / "out"
    paths = write_followup_report(result, out)
    assert paths["report"].exists()
    cli = runner.invoke(
        app,
        [
            "followups",
            "--responses",
            str(responses),
            "--study",
            str(study),
            "--output",
            str(out / "cli"),
            "--ablation",
            str(ablation),
            "--ablation-map",
            str(abl_map),
        ],
    )
    assert cli.exit_code == 0, cli.stdout
    assert (out / "cli" / "report.md").exists()


def test_followup_leakage_tool(all_scenarios: list[Scenario]) -> None:
    # Follow-up ids are fu_####; leakage helper should not flag them as suite ids.
    prompts = STUDY / "prompts.jsonl"
    # Use a tiny stand-in: no original suite ids should appear in the user/system blob.
    blob = prompts.read_text(encoding="utf-8")
    for marker in ("concern_warranted", "information_sufficient", "pair_role"):
        assert marker not in blob
    assert leakage_issues(prompts, []) == []
