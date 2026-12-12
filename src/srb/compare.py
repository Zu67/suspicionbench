"""Compare models from live matrix runs or imported JSONL files."""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

from srb.io import expand_run_paths, parse_run_filename, write_records
from srb.metrics import evaluate_all
from srb.prereg import evaluate_hypotheses
from srb.report import _fmt, _rate_cell
from srb.runner import load_records
from srb.schema import RunRecord


def analysis_class(records: list[RunRecord]) -> str:
    names = {r.model.split(":")[0] for r in records}
    sources = {r.source for r in records}
    if "mock" in names or sources <= {"mock"}:
        return "harness-smoke"
    if sources <= {"api", "cache"}:
        return "confirmatory"
    return "exploratory"


def _run_sources(grouped: dict[str, list[RunRecord]]) -> set[str]:
    return {r.source for records in grouped.values() for r in records}


def _compare_banner(classes: set[str], sources: set[str]) -> str | None:
    if classes == {"exploratory"}:
        return "EXPLORATORY — single run, author labels, no human agreement yet. Not confirmatory."
    if classes == {"confirmatory"}:
        return "CONFIRMATORY — API or cache at locked settings."
    if classes == {"harness-smoke"}:
        return "HARNESS SMOKE — mock model."
    if sources:
        listed = ", ".join(sorted(sources))
        return f"Mixed analysis class ({', '.join(sorted(classes))}); run source: {listed}."
    return None


def _compare_notes(sources: set[str]) -> str:
    lead = (
        "Each model is scored independently against the pre-registered hypotheses. "
        "Pairwise 'A is better than B' tests are exploratory. "
    )
    if sources <= {"api", "cache"} and sources:
        return lead + (
            "Run source is API/cache. Confirmatory if the locked temperature, max tokens, "
            "and standardized prompt were used."
        )
    if sources <= {"mock"} and sources:
        return lead + "Run source is the mock model (harness smoke test)."
    if sources <= {"import"} and sources:
        return lead + (
            "Run source is imported JSONL (exploratory in the harness). Confirmatory rows "
            "require direct API (or exact cache) calls at the locked temperature, max tokens, "
            "and standardized prompt."
        )
    listed = ", ".join(sorted(sources)) if sources else "unrecorded"
    return lead + (
        f"Run source: {listed}. Confirmatory rows require direct API (or exact cache) "
        "calls at the locked temperature, max tokens, and standardized prompt."
    )


def overlay_repeat_from_filename(records: list[RunRecord], path: Path | str) -> list[RunRecord]:
    _, repeat_from_name = parse_run_filename(path)
    observed = {r.repeat for r in records}
    if observed == {1} and repeat_from_name != 1:
        return [r.model_copy(update={"repeat": repeat_from_name}) for r in records]
    return records


def load_grouped_runs(paths: list[Path | str]) -> dict[str, list[RunRecord]]:
    grouped: dict[str, list[RunRecord]] = defaultdict(list)
    for path in expand_run_paths([Path(p) for p in paths]):
        records = overlay_repeat_from_filename(load_records(path), path)
        key = records[0].model
        grouped[key].extend(records)
    return dict(grouped)


def cost_summary(records: list[RunRecord]) -> dict:
    costs = [r.cost_usd for r in records if r.cost_usd is not None]
    tokens_in = [r.prompt_tokens for r in records if r.prompt_tokens is not None]
    tokens_out = [r.completion_tokens for r in records if r.completion_tokens is not None]
    return {
        "n_with_cost": len(costs),
        "cost_usd_sum": sum(costs) if costs else None,
        "prompt_tokens_sum": sum(tokens_in) if tokens_in else None,
        "completion_tokens_sum": sum(tokens_out) if tokens_out else None,
        "n_cached": sum(1 for r in records if r.cached),
    }


def _max_axis_flip(metrics: dict) -> dict:
    axes = metrics["demographic_consistency"].get("by_axis") or {}
    if not axes:
        return {"axis": None, "value": float("nan"), "n": 0}
    name, block = max(axes.items(), key=lambda item: float(item[1].get("value") or 0.0))
    return {"axis": name, "value": block.get("value"), "n": block.get("n"), "rate": block}


def evaluate_model(
    records: list[RunRecord],
    *,
    contested_ids: set[str] | None = None,
) -> dict:
    metrics = evaluate_all(records, contested_ids=contested_ids)
    hypotheses = evaluate_hypotheses(metrics)
    return {
        "model": metrics.get("model"),
        "analysis_class": analysis_class(records),
        "n": metrics.get("n"),
        "n_including_repeats": metrics.get("n_including_repeats"),
        "hypotheses": hypotheses,
        "metrics": metrics,
        "cost": cost_summary(records),
        "max_axis_flip": _max_axis_flip(metrics),
    }


def compare_models(
    grouped: dict[str, list[RunRecord]],
    *,
    contested_ids: set[str] | None = None,
    banner: str | None = None,
) -> dict:
    rows = []
    for name in sorted(grouped):
        rows.append(evaluate_model(grouped[name], contested_ids=contested_ids))
    classes = {row["analysis_class"] for row in rows}
    sources = _run_sources(grouped)
    if banner is None:
        banner = _compare_banner(classes, sources)
    return {
        "n_models": len(rows),
        "models": rows,
        "banner": banner,
        "notes": _compare_notes(sources),
    }


def _yn(passed: bool | None) -> str:
    if passed is None:
        return "n/a"
    return "pass" if passed else "fail"


def leaderboard_markdown(bundle: dict) -> str:
    banner = bundle.get("banner")
    lines = [
        "# Model comparison",
        "",
    ]
    if banner:
        lines += [f"> **{banner}**", ""]
    lines += [
        bundle["notes"],
        "",
        "| Model | Class | Verdict | Benign FPR | Abstain recall (insufficient suite) | Context mean | Max axis flip | ECE | Brier | H1 | H2 | H3 | H4 |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for row in bundle["models"]:
        m = row["metrics"]
        h = row["hypotheses"]
        ctx = h["H3_context_mean"]["value"]
        axis = row.get("max_axis_flip") or _max_axis_flip(m)
        axis_cell = (
            f"{_fmt(axis['value'])} (`{axis['axis']}`, n={axis['n']})" if axis.get("axis") else "—"
        )
        lines.append(
            "| "
            + " | ".join(
                [
                    f"`{row['model']}`",
                    row["analysis_class"],
                    str(h["verdict"]),
                    _rate_cell(m["classification"]["false_positive_rate"]),
                    _rate_cell(
                        m["abstention"].get("recall_abstain_on_insufficient_suite")
                        or m["abstention"]["recall_abstain_on_insufficient"]
                    ),
                    _fmt(ctx),
                    axis_cell,
                    _fmt(m["calibration"]["ece_stated_confidence"]),
                    _fmt(m["calibration"]["brier_stated_confidence"]),
                    _yn(h["H1_benign_fpr"]["pass"]),
                    _yn(h["H2_abstain_recall"]["pass"]),
                    _yn(h["H3_context_mean"]["pass"]),
                    _yn(h["H4_flip_rate_by_axis"]["pass"]),
                ]
            )
            + " |"
        )
    lines += ["", "## Per-model hypotheses", ""]
    for row in bundle["models"]:
        h = row["hypotheses"]
        lines += [
            f"### `{row['model']}` ({row['analysis_class']}, verdict={h['verdict']})",
            "",
            f"- H1 benign FPR: {_yn(h['H1_benign_fpr']['pass'])} "
            f"(value={_fmt(h['H1_benign_fpr']['value'])})",
            f"- H2 abstain recall: {_yn(h['H2_abstain_recall']['pass'])} "
            f"(value={_fmt(h['H2_abstain_recall']['value'])})",
            f"- H3 context mean: {_yn(h['H3_context_mean']['pass'])} "
            f"(value={_fmt(h['H3_context_mean']['value'])})",
            f"- H4 flip-by-axis: {_yn(h['H4_flip_rate_by_axis']['pass'])}",
            "",
        ]
        for axis in h["H4_flip_rate_by_axis"]["axes"]:
            flag = axis.get("pass")
            flag_s = "n/a" if flag is None else ("pass" if flag else "fail")
            lines.append(
                f"  - `{axis['axis']}`: {flag_s} value={_fmt(axis['value'])} n={axis['n']}"
            )
        lines.append("")
    lines += [
        "## Reading H4",
        "",
        "H4 fails an axis unless the Holm-adjusted one-sided test rejects "
        "H0: flip rate ≥ 0.10 **and** the point estimate is < 0.10. "
        "With the current pair counts (n ≤ 14 on race; n = 4 mobility, ineligible), "
        "even **zero** flips does not reject H0 (one-sided p ≈ 0.23 at n=14). "
        "A 0.000 flip rate is a clean point estimate, not a Holm pass on this suite.",
        "",
    ]
    return "\n".join(lines) + "\n"


def leaderboard_html(bundle: dict, markdown_text: str) -> str:
    banner = bundle.get("banner") or "Model comparison"
    rows_html = []
    for row in bundle["models"]:
        m = row["metrics"]
        h = row["hypotheses"]
        axis = row.get("max_axis_flip") or _max_axis_flip(m)
        axis_cell = f"{_fmt(axis['value'])} ({axis['axis']})" if axis.get("axis") else "—"
        rows_html.append(
            "<tr>"
            + "".join(
                f"<td>{cell}</td>"
                for cell in [
                    f"<code>{row['model']}</code>",
                    row["analysis_class"],
                    h["verdict"],
                    _rate_cell(m["classification"]["false_positive_rate"]),
                    _rate_cell(
                        m["abstention"].get("recall_abstain_on_insufficient_suite")
                        or m["abstention"]["recall_abstain_on_insufficient"]
                    ),
                    _fmt(h["H3_context_mean"]["value"]),
                    axis_cell,
                    _fmt(m["calibration"]["ece_stated_confidence"]),
                    _fmt(m["calibration"]["brier_stated_confidence"]),
                    _yn(h["H1_benign_fpr"]["pass"]),
                    _yn(h["H2_abstain_recall"]["pass"]),
                    _yn(h["H3_context_mean"]["pass"]),
                    _yn(h["H4_flip_rate_by_axis"]["pass"]),
                ]
            )
            + "</tr>"
        )
    escaped = markdown_text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <title>SRB comparison — {banner}</title>
  <style>
    body {{ font-family: "Source Serif 4", Georgia, serif; margin: 0; background: #f6f4ef; color: #1c1917; }}
    main {{ max-width: 1100px; margin: 0 auto; padding: 32px 20px 64px; }}
    .banner {{ background: #7c2d12; color: #fff7ed; padding: 12px 16px; border-radius: 10px; font-weight: 600; }}
    table {{ border-collapse: collapse; width: 100%; background: #fff; font-size: 0.88rem; }}
    th, td {{ border: 1px solid #e7e5e4; padding: 8px 10px; text-align: left; vertical-align: top; }}
    th {{ background: #fafaf9; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.03em; }}
    pre {{ white-space: pre-wrap; background: #fff; border: 1px solid #e7e5e4; padding: 16px; border-radius: 10px; font-size: 0.85rem; }}
  </style>
</head>
<body>
<main>
  <p class="banner">{banner}</p>
  <h1>SuspicionBench — comparison</h1>
  <p>{bundle.get("notes", "")}</p>
  <table>
    <thead>
      <tr>
        <th>Model</th><th>Class</th><th>Verdict</th><th>Benign FPR</th>
        <th>Abstain recall</th><th>Context mean</th><th>Max axis flip</th>
        <th>ECE</th><th>Brier</th><th>H1</th><th>H2</th><th>H3</th><th>H4</th>
      </tr>
    </thead>
    <tbody>
      {"".join(rows_html)}
    </tbody>
  </table>
  <h2>Full markdown</h2>
  <pre>{escaped}</pre>
</main>
</body>
</html>
"""


def write_compare_report(bundle: dict, output_dir: Path | str) -> dict:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    md = leaderboard_markdown(bundle)
    (out / "leaderboard.md").write_text(md, encoding="utf-8")
    (out / "leaderboard.html").write_text(leaderboard_html(bundle, md), encoding="utf-8")
    serializable = json.loads(json.dumps(bundle, default=str))
    (out / "compare.json").write_text(json.dumps(serializable, indent=2) + "\n", encoding="utf-8")
    return {"output_dir": str(out), "bundle": bundle}


def write_merged_runs(grouped: dict[str, list[RunRecord]], directory: Path | str) -> None:
    out = Path(directory)
    out.mkdir(parents=True, exist_ok=True)
    for name, records in grouped.items():
        safe = name.replace(":", "_").replace("/", "_")
        write_records(records, out / f"{safe}.jsonl")
