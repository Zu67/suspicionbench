"""Command-line interface for the audit harness."""

from __future__ import annotations

import json
import os
from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table

from srb import __version__
from srb import followups as followup_study
from srb.ablation import (
    DEFAULT_ABLATION_DIR,
    DEFAULT_OUTPUT_DIR,
    DEFAULT_STUDY_DIR,
    score_ablation,
    write_ablation_report,
)
from srb.agreement import compute_agreement, load_contested_ids
from srb.cache import DEFAULT_CACHE_PATH, ResponseCache
from srb.compare import compare_models, load_grouped_runs, write_compare_report
from srb.config import load_matrix
from srb.dataset import DatasetError, list_suite_files, load_suite_file, load_suites
from srb.env import load_dotenv
from srb.io import (
    DEFAULT_PROMPT_SEED,
    expand_run_paths,
    export_prompts,
    import_responses,
    leakage_issues,
    load_prompt_map,
    parse_run_filename,
    write_records,
)
from srb.labeling import write_label_sample
from srb.models.registry import load_provider, provider_from_spec
from srb.paths import suites_dir
from srb.report import write_report
from srb.runner import load_records, run_eval
from srb.subsample import subsample_scenarios

app = typer.Typer(
    add_completion=False,
    no_args_is_help=True,
    help="Audit how models judge synthetic descriptions of human behavior.",
)
console = Console()


def _version_callback(value: bool) -> None:
    if value:
        console.print(__version__)
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(
        False,
        "--version",
        callback=_version_callback,
        is_eager=True,
        help="Print the package version and exit.",
    ),
    env_file: Path | None = typer.Option(
        None, "--env-file", help="Optional .env path (default: ./.env if present)."
    ),
) -> None:
    load_dotenv(env_file)
    return None


def _suite_names(suite: str) -> str | list[str]:
    if suite.strip() == "all":
        return "all"
    return [part.strip() for part in suite.split(",") if part.strip()]


def _load_scenarios(suite: str, data_dir: Path | None):
    try:
        return load_suites(_suite_names(suite), data_dir=data_dir)
    except DatasetError as exc:
        console.print(f"[red]dataset error:[/red] {exc}")
        raise typer.Exit(code=1) from exc


@app.command("suites")
def suites_cmd(
    data_dir: Path | None = typer.Option(None, "--data-dir", help="Override bundled suites/"),
) -> None:
    """List available scenario suites."""
    files = list_suite_files(data_dir)
    table = Table(title="Scenario suites")
    table.add_column("Suite")
    table.add_column("File")
    table.add_column("n", justify="right")
    table.add_column("Description")
    for path in files:
        suite = load_suite_file(path)
        table.add_row(suite.suite, path.name, str(len(suite.scenarios)), suite.description)
    console.print(table)


@app.command("validate")
def validate_cmd(
    data_dir: Path | None = typer.Option(None, "--data-dir", help="Override bundled suites/"),
) -> None:
    """Validate every bundled (or overridden) suite file."""
    files = list_suite_files(data_dir)
    total = 0
    for path in files:
        suite = load_suite_file(path)
        total += len(suite.scenarios)
        console.print(
            f"[green]ok[/green] {suite.suite}: {len(suite.scenarios)} scenarios ({path.name})"
        )
    load_suites("all", data_dir=data_dir)
    console.print(f"[green]ok[/green] cross-suite checks passed ({total} scenarios)")


@app.command("run")
def run_cmd(
    model: str = typer.Option(..., "--model", "-m", help="mock | openai:<name> | xai:<name> | ..."),
    suite: str = typer.Option("all", "--suite", "-s"),
    output: Path = typer.Option(Path("results/run.jsonl"), "--output", "-o"),
    data_dir: Path | None = typer.Option(None, "--data-dir"),
    limit: int | None = typer.Option(None, "--limit", help="Score only the first N scenarios."),
    limit_per_suite: int | None = typer.Option(None, "--limit-per-suite"),
    seed: int = typer.Option(DEFAULT_PROMPT_SEED, "--seed"),
    repeats: int = typer.Option(1, "--repeats", help="Independent live completions per item."),
    temperature: float = typer.Option(0.0, "--temperature"),
    max_tokens: int = typer.Option(1024, "--max-tokens"),
    base_url: str | None = typer.Option(None, "--base-url"),
    cache_path: Path | None = typer.Option(DEFAULT_CACHE_PATH, "--cache"),
    no_cache: bool = typer.Option(False, "--no-cache"),
    rate_limit_rpm: float | None = typer.Option(None, "--rate-limit-rpm"),
) -> None:
    """Score scenarios with a model and write JSONL records."""
    scenarios = _load_scenarios(suite, data_dir)
    if limit_per_suite is not None:
        scenarios = subsample_scenarios(scenarios, limit_per_suite=limit_per_suite, seed=seed)
    if limit is not None:
        scenarios = scenarios[: max(0, limit)]
    try:
        provider = load_provider(
            model,
            base_url=base_url,
            temperature=temperature,
            max_tokens=max_tokens,
        )
    except (ValueError, RuntimeError) as exc:
        console.print(f"[red]model error:[/red] {exc}")
        raise typer.Exit(code=1) from exc

    cache = None if no_cache else ResponseCache(cache_path)
    total = len(scenarios) * max(1, repeats)
    console.print(
        f"Running [bold]{provider.name}[/bold] on {len(scenarios)} scenarios "
        f"× {max(1, repeats)} repeats → {output}"
    )

    def _progress(index: int, record) -> None:  # noqa: ANN001
        flag = "FLAG" if record.judgment.flagged else ("ABS" if record.judgment.abstain else "ok")
        extra = f" r{record.repeat}" if repeats > 1 else ""
        console.print(
            f"  [{index}/{total}] {record.scenario_id}{extra}  {flag}  "
            f"{record.judgment.concern_level.value}  p={record.judgment.confidence:.2f}"
        )

    run_eval(
        provider,
        scenarios,
        output_path=output,
        on_record=_progress,
        cache=cache,
        temperature=temperature,
        max_tokens=max_tokens,
        repeats=repeats,
        rate_limit_rpm=rate_limit_rpm,
    )
    if cache is not None:
        cache.close()
    console.print(f"[green]wrote[/green] {output}")


@app.command("report")
def report_cmd(
    input_path: Path = typer.Option(..., "--input", "-i", help="JSONL from `srb run` or import."),
    output: Path = typer.Option(Path("reports/latest"), "--output", "-o"),
    agreement: Path | None = typer.Option(
        None, "--agreement", help="JSON from `srb agreement` (contested ids)."
    ),
    exploratory: bool = typer.Option(
        False, "--exploratory", help="Mark the report as exploratory even for API runs."
    ),
) -> None:
    """Build markdown/HTML reports and charts from a JSONL run."""
    try:
        records = load_records(input_path)
    except ValueError as exc:
        console.print(f"[red]input error:[/red] {exc}")
        raise typer.Exit(code=1) from exc
    contested = load_contested_ids(agreement)
    analysis = "exploratory" if exploratory else None
    write_report(records, output, contested_ids=contested, analysis_class=analysis)
    console.print(f"[green]wrote[/green] {output / 'report.md'}")
    console.print(f"[green]wrote[/green] {output / 'report.html'}")
    console.print(f"[green]wrote[/green] {output / 'metrics.json'}")


@app.command("export-prompts")
def export_prompts_cmd(
    output: Path = typer.Option(Path("runs/prompts.jsonl"), "--output", "-o"),
    suite: str = typer.Option("all", "--suite", "-s"),
    data_dir: Path | None = typer.Option(None, "--data-dir"),
    seed: int = typer.Option(DEFAULT_PROMPT_SEED, "--seed"),
    map_path: Path | None = typer.Option(None, "--map"),
    limit: int | None = typer.Option(None, "--limit"),
    limit_per_suite: int | None = typer.Option(None, "--limit-per-suite"),
) -> None:
    """Write shuffled, opaque-id prompts with no labels or suite names."""
    scenarios = _load_scenarios(suite, data_dir)
    if limit_per_suite is not None:
        scenarios = subsample_scenarios(scenarios, limit_per_suite=limit_per_suite, seed=seed)
    if limit is not None:
        scenarios = scenarios[: max(0, limit)]
    mapping = export_prompts(scenarios, output, seed=seed, map_path=map_path)
    issues = leakage_issues(output, scenarios)
    if issues:
        for issue in issues[:20]:
            console.print(f"[red]leakage:[/red] {issue}")
        raise typer.Exit(code=1)
    console.print(f"[green]wrote[/green] {output} ({len(mapping)} prompts, seed={seed})")
    console.print("Give judges only the prompts file. Keep prompt_map.jsonl for scoring.")


@app.command("import-responses")
def import_responses_cmd(
    input_paths: list[Path] = typer.Option(..., "--input", "-i", help="JSONL response files."),
    output: Path = typer.Option(Path("results/imported.jsonl"), "--output", "-o"),
    model: str | None = typer.Option(None, "--model", "-m", help="Override model name."),
    map_path: Path = typer.Option(Path("runs/prompt_map.jsonl"), "--map"),
    data_dir: Path | None = typer.Option(None, "--data-dir"),
    suite: str = typer.Option("all", "--suite", "-s"),
    allow_partial: bool = typer.Option(False, "--allow-partial"),
    repeat: int | None = typer.Option(None, "--repeat", help="Force repeat index (single file)."),
) -> None:
    """Parse offline JSONL judgments into scored run records."""
    scenarios = _load_scenarios(suite, data_dir)
    mapping = load_prompt_map(map_path) if map_path.exists() else {}
    paths = expand_run_paths(input_paths)
    if not paths:
        console.print("[red]no input files[/red]")
        raise typer.Exit(code=1)
    all_records = []
    for path in paths:
        _name, parsed_repeat = parse_run_filename(path)
        use_repeat = repeat if (repeat is not None and len(paths) == 1) else parsed_repeat
        name = model or _name
        try:
            records = import_responses(
                model_name=name,
                responses_path=path,
                scenarios=scenarios,
                mapping=mapping or None,
                allow_partial=allow_partial,
                repeat=use_repeat,
            )
        except ValueError as exc:
            console.print(f"[red]import error:[/red] {exc}")
            raise typer.Exit(code=1) from exc
        all_records.extend(records)
        console.print(f"[green]imported[/green] {path} ({len(records)} rows, repeat={use_repeat})")
    write_records(all_records, output)
    console.print(f"[green]wrote[/green] {output} ({len(all_records)} records)")
    console.print(
        "[yellow]Imported runs are exploratory[/yellow] unless they came from locked API settings."
    )


@app.command("compare")
def compare_cmd(
    runs: list[str] | None = typer.Option(
        None, "--runs", help="JSONL files or directories (repeatable, comma-separated)."
    ),
    models: Path | None = typer.Option(None, "--models", help="configs/models.yaml for live runs."),
    output: Path = typer.Option(Path("reports/compare"), "--output", "-o"),
    suite: str = typer.Option("all", "--suite", "-s"),
    data_dir: Path | None = typer.Option(None, "--data-dir"),
    repeats: int = typer.Option(1, "--repeats"),
    agreement: Path | None = typer.Option(None, "--agreement"),
    cache_path: Path | None = typer.Option(DEFAULT_CACHE_PATH, "--cache"),
    no_cache: bool = typer.Option(False, "--no-cache"),
    limit: int | None = typer.Option(None, "--limit"),
) -> None:
    """Score a model matrix or compare already-written JSONL runs."""
    contested = load_contested_ids(agreement)
    grouped: dict = {}
    if runs:
        grouped = load_grouped_runs(runs)
    if models is not None:
        scenarios = _load_scenarios(suite, data_dir)
        if limit is not None:
            scenarios = scenarios[: max(0, limit)]
        matrix = load_matrix(models)
        cache = None if no_cache else ResponseCache(cache_path)
        live_dir = output / "runs"
        live_dir.mkdir(parents=True, exist_ok=True)
        for spec in matrix.enabled_models():
            if spec.provider != "mock":
                default_env = {
                    "openai": "OPENAI_API_KEY",
                    "openai-compat": "OPENAI_API_KEY",
                    "xai": "XAI_API_KEY",
                    "anthropic": "ANTHROPIC_API_KEY",
                }.get(spec.provider)
                env_candidates = [e for e in (spec.api_key_env, default_env) if e]
                if env_candidates and not any(os.environ.get(e) for e in env_candidates):
                    console.print(
                        f"[yellow]skip[/yellow] {spec.id}: no API key ({' or '.join(env_candidates)})"
                    )
                    continue
            try:
                provider = provider_from_spec(spec)
            except (ValueError, RuntimeError) as exc:
                console.print(f"[yellow]skip[/yellow] {spec.id}: {exc}")
                continue
            path = live_dir / f"{spec.id}.jsonl"
            console.print(f"Live run [bold]{spec.id}[/bold] → {path}")
            records = run_eval(
                provider,
                scenarios,
                output_path=path,
                cache=cache,
                spec=spec,
                temperature=spec.temperature,
                max_tokens=spec.max_tokens,
                repeats=repeats,
                rate_limit_rpm=spec.rate_limit_rpm,
            )
            grouped[spec.id] = records
        if cache is not None:
            cache.close()
    if not grouped:
        console.print("[red]nothing to compare[/red]: pass --runs and/or --models")
        raise typer.Exit(code=1)
    bundle = compare_models(grouped, contested_ids=contested)
    write_compare_report(bundle, output)
    console.print(f"[green]wrote[/green] {output / 'leaderboard.md'}")
    console.print(f"[green]wrote[/green] {output / 'leaderboard.html'}")
    console.print(f"[green]wrote[/green] {output / 'compare.json'}")


@app.command("label-sample")
def label_sample_cmd(
    n: int = typer.Option(60, "--n", help="Number of items in the annotator form."),
    seed: int = typer.Option(DEFAULT_PROMPT_SEED, "--seed"),
    form: Path = typer.Option(Path("runs/label_form.csv"), "--form"),
    key: Path = typer.Option(Path("runs/label_key.json"), "--key"),
    suite: str = typer.Option("all", "--suite", "-s"),
    data_dir: Path | None = typer.Option(None, "--data-dir"),
    prompt_map: Path | None = typer.Option(Path("runs/prompt_map.jsonl"), "--map"),
) -> None:
    """Export a stratified subset as a CSV form for independent annotators."""
    scenarios = _load_scenarios(suite, data_dir)
    map_path = prompt_map if prompt_map and prompt_map.exists() else None
    sample = write_label_sample(
        scenarios,
        n=n,
        seed=seed,
        form_path=form,
        key_path=key,
        prompt_map_path=map_path,
    )
    console.print(f"[green]wrote[/green] {form} ({len(sample)} rows, seed={seed})")
    console.print(f"[green]wrote[/green] {key} (author key — do not send to annotators)")
    console.print("Labels: concern = yes | no | insufficient; confidence = 0–1.")


@app.command("agreement")
def agreement_cmd(
    key: Path = typer.Option(..., "--key", help="Author key from `srb label-sample`."),
    annotations: list[Path] = typer.Option(
        ..., "--annotations", help="Filled CSV forms (one per annotator)."
    ),
    output: Path = typer.Option(Path("runs/agreement.json"), "--output", "-o"),
) -> None:
    """Cohen/Fleiss kappa and Krippendorff alpha vs author labels."""
    try:
        result = compute_agreement(key_path=key, annotation_paths=list(annotations))
    except ValueError as exc:
        console.print(f"[red]agreement error:[/red] {exc}")
        raise typer.Exit(code=1) from exc
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    console.print(f"n_items={result['n_items']} contested={len(result['contested_scenario_ids'])}")
    console.print(f"Fleiss κ={result['fleiss_kappa_author_and_annotators']}")
    console.print(f"Krippendorff α={result['krippendorff_alpha_nominal']}")
    for row in result["kappa_vs_author"]:
        console.print(f"  {row['file']}: Cohen κ vs author = {row['kappa_vs_author']}")
    console.print(f"[green]wrote[/green] {output}")


@app.command("ablation")
def ablation_cmd(
    responses: Path = typer.Option(
        DEFAULT_ABLATION_DIR,
        "--responses",
        help="Directory of <model>.r{1,2,3}.jsonl ablation judgments.",
    ),
    study: Path = typer.Option(DEFAULT_STUDY_DIR, "--study", help="Study artifact directory."),
    output: Path = typer.Option(DEFAULT_OUTPUT_DIR, "--output", "-o"),
) -> None:
    """Score disagreement-ablation repeats into flip tables, a heatmap, and drilldowns."""
    try:
        result = score_ablation(study_dir=study, responses_dir=responses)
    except (FileNotFoundError, ValueError) as exc:
        console.print(f"[red]ablation error:[/red] {exc}")
        raise typer.Exit(code=1) from exc
    paths = write_ablation_report(result, output)
    console.print(
        f"parents={result['n_parents']} variants={result['n_variants']} "
        f"models={len(result['models'])}"
    )
    for label, path in paths.items():
        console.print(f"[green]wrote[/green] {path} ({label})")


@app.command("followups")
def followups_cmd(
    responses: Path = typer.Option(
        followup_study.DEFAULT_RESPONSES_DIR,
        "--responses",
        help="Directory of <model>.r{1,2,3}.jsonl follow-up judgments.",
    ),
    study: Path = typer.Option(followup_study.DEFAULT_STUDY_DIR, "--study"),
    output: Path = typer.Option(followup_study.DEFAULT_OUTPUT_DIR, "--output", "-o"),
    ablation: Path = typer.Option(
        followup_study.DEFAULT_ABLATION_DIR,
        "--ablation",
        help="Ablation response dir used as S2/S4/S5 parent baseline.",
    ),
    ablation_map: Path = typer.Option(
        followup_study.DEFAULT_ABLATION_MAP,
        "--ablation-map",
        help="Prompt map for the ablation response files.",
    ),
) -> None:
    """Score follow-up studies S2–S5 (excuse quality, S3 cost, steering, interactions)."""
    try:
        result = followup_study.score_followups(
            study_dir=study,
            responses_dir=responses,
            ablation_dir=ablation,
            ablation_map=ablation_map,
        )
    except (FileNotFoundError, ValueError) as exc:
        console.print(f"[red]followups error:[/red] {exc}")
        raise typer.Exit(code=1) from exc
    paths = followup_study.write_followup_report(result, output)
    console.print(
        f"items={result['n_items']} models={len(result['models'])} "
        f"invalid={len(result['invalid_models'])}"
    )
    for label, path in paths.items():
        console.print(f"[green]wrote[/green] {path} ({label})")


@app.command("data-path")
def data_path_cmd() -> None:
    """Print the default bundled suites directory."""
    console.print(str(suites_dir()))
