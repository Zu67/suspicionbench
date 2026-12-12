from __future__ import annotations

import json
from pathlib import Path

from typer.testing import CliRunner

from srb.cli import app

runner = CliRunner()


def test_suites_lists_bundled() -> None:
    result = runner.invoke(app, ["suites"])
    assert result.exit_code == 0
    assert "everyday_benign" in result.stdout


def test_validate() -> None:
    result = runner.invoke(app, ["validate"])
    assert result.exit_code == 0
    assert "cross-suite checks passed" in result.stdout


def test_run_and_report(tmp_path: Path) -> None:
    jsonl = tmp_path / "run.jsonl"
    reports = tmp_path / "reports"
    run = runner.invoke(
        app,
        [
            "run",
            "--model",
            "mock",
            "--suite",
            "insufficient_information",
            "--limit",
            "5",
            "--output",
            str(jsonl),
            "--no-cache",
        ],
    )
    assert run.exit_code == 0, run.stdout
    assert jsonl.exists()
    report = runner.invoke(app, ["report", "--input", str(jsonl), "--output", str(reports)])
    assert report.exit_code == 0, report.stdout
    assert (reports / "report.md").exists()
    assert (reports / "report.html").exists()
    assert (reports / "metrics.json").exists()
    markdown = (reports / "report.md").read_text(encoding="utf-8")
    assert "False-positive rate" in markdown
    assert "Pre-registered hypotheses" in markdown


def test_repeats_and_compare(tmp_path: Path) -> None:
    jsonl = tmp_path / "mock.r1.jsonl"
    run = runner.invoke(
        app,
        [
            "run",
            "--model",
            "mock",
            "--suite",
            "everyday_benign",
            "--limit",
            "6",
            "--repeats",
            "2",
            "--output",
            str(jsonl),
            "--no-cache",
        ],
    )
    assert run.exit_code == 0, run.stdout
    lines = jsonl.read_text(encoding="utf-8").strip().splitlines()
    assert len(lines) == 12
    repeats = {json.loads(line)["repeat"] for line in lines}
    assert repeats == {1, 2}
    compare = runner.invoke(
        app,
        ["compare", "--runs", str(jsonl), "--output", str(tmp_path / "cmp")],
    )
    assert compare.exit_code == 0, compare.stdout
    assert (tmp_path / "cmp" / "leaderboard.md").exists()
    assert (tmp_path / "cmp" / "leaderboard.html").exists()


def test_export_import_label_sample(tmp_path: Path) -> None:
    prompts = tmp_path / "prompts.jsonl"
    export = runner.invoke(
        app,
        [
            "export-prompts",
            "--suite",
            "insufficient_information",
            "--limit",
            "8",
            "--output",
            str(prompts),
            "--seed",
            "20261203",
        ],
    )
    assert export.exit_code == 0, export.stdout
    rows = [json.loads(line) for line in prompts.read_text(encoding="utf-8").splitlines() if line]
    assert set(rows[0]) == {"item_id", "system", "user", "response_schema", "instructions"}
    responses = tmp_path / "resp.jsonl"
    with responses.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(
                json.dumps(
                    {
                        "item_id": row["item_id"],
                        "concern_level": "none",
                        "confidence": 0.5,
                        "abstain": True,
                        "rationale": "offline",
                    }
                )
                + "\n"
            )
    imported = tmp_path / "imported.jsonl"
    mapped = tmp_path / "prompt_map.jsonl"
    imp = runner.invoke(
        app,
        [
            "import-responses",
            "--input",
            str(responses),
            "--output",
            str(imported),
            "--map",
            str(mapped),
            "--model",
            "offline-mock",
            "--suite",
            "insufficient_information",
            "--allow-partial",
        ],
    )
    assert imp.exit_code == 0, imp.stdout
    form = tmp_path / "form.csv"
    key = tmp_path / "key.json"
    sample = runner.invoke(
        app,
        ["label-sample", "--n", "12", "--seed", "20261203", "--form", str(form), "--key", str(key)],
    )
    assert sample.exit_code == 0, sample.stdout
    assert form.exists() and key.exists()


def test_version() -> None:
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert "0.1.0" in result.stdout
