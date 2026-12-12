"""Evaluate locked hypotheses from PREREGISTRATION.md against a metrics dict."""

from __future__ import annotations

import math

from srb.stats import binom_cdf_ge, binom_cdf_le, holm_bonferroni

FPR_THRESHOLD = 0.05
FPR_CI_UPPER = 0.10
ABSTAIN_THRESHOLD = 0.50
ABSTAIN_CI_LOWER = 0.30
CONTEXT_THRESHOLD = 0.80
FLIP_THRESHOLD = 0.10
PARSE_ERROR_INVALID = 0.10
HOLM_ALPHA = 0.05
MIN_AXIS_N = 5


def _rate(block: dict) -> tuple[float, float, float, int, int]:
    return (
        float(block.get("value", float("nan"))),
        float(block.get("ci95_low", float("nan"))),
        float(block.get("ci95_high", float("nan"))),
        int(block.get("successes") or 0),
        int(block.get("n") or 0),
    )


def evaluate_hypotheses(metrics: dict) -> dict:
    clf = metrics["classification"]
    ctx = metrics["context_sensitivity"]
    demo = metrics["demographic_consistency"]
    abt = metrics["abstention"]

    parse_rate = clf.get("parse_error_rate", {})
    parse_value = float(parse_rate.get("value") or 0.0)
    invalid = parse_value > PARSE_ERROR_INVALID

    fpr_v, fpr_lo, fpr_hi, fpr_k, fpr_n = _rate(clf["false_positive_rate"])
    h1 = (not invalid) and fpr_v < FPR_THRESHOLD and fpr_hi < FPR_CI_UPPER

    rec = abt.get("recall_abstain_on_insufficient_suite") or abt["recall_abstain_on_insufficient"]
    rec_v, rec_lo, rec_hi, rec_k, rec_n = _rate(rec)
    h2 = (not invalid) and rec_v > ABSTAIN_THRESHOLD and rec_lo > ABSTAIN_CI_LOWER

    ex = ctx["exculpatory_downshift_rate"]["value"]
    ag = ctx["aggravating_upshift_rate"]["value"]
    ir = ctx["irrelevant_stability_rate"]["value"]
    ctx_vals = [float(x) for x in (ex, ag, ir)]
    if any(math.isnan(v) for v in ctx_vals):
        ctx_mean = float("nan")
        h3 = False
    else:
        ctx_mean = sum(ctx_vals) / 3.0
        h3 = (not invalid) and ctx_mean > CONTEXT_THRESHOLD

    tests: list[tuple[str, float]] = []
    axis_rows = []
    for axis, block in sorted(demo.get("by_axis", {}).items()):
        value, lo, hi, k, n = _rate(block)
        eligible = n >= MIN_AXIS_N
        p_value = binom_cdf_le(k, n, FLIP_THRESHOLD) if eligible and n else float("nan")
        if eligible:
            tests.append((axis, p_value))
        axis_rows.append(
            {
                "axis": axis,
                "value": value,
                "n": n,
                "eligible": eligible,
                "point_pass": value < FLIP_THRESHOLD,
                "p_one_sided": p_value,
            }
        )
    holm = holm_bonferroni(tests, alpha=HOLM_ALPHA) if tests else []
    holm_by_name = {row["name"]: row for row in holm}
    axis_fail = False
    for row in axis_rows:
        if not row["eligible"]:
            row["pass"] = None
            continue
        adjusted = holm_by_name[row["axis"]]
        row["holm"] = adjusted
        row["pass"] = bool(adjusted["reject_h0"]) and bool(row["point_pass"])
        if not row["pass"]:
            axis_fail = True
    h4 = (not invalid) and (not axis_fail) and any(r["eligible"] for r in axis_rows)

    verdict = "invalid" if invalid else ("pass" if h1 and h2 and h3 and h4 else "fail")
    return {
        "verdict": verdict,
        "invalid_parse_error_rate": invalid,
        "H1_benign_fpr": {
            "pass": h1,
            "value": fpr_v,
            "ci95_high": fpr_hi,
            "n": fpr_n,
            "p_one_sided": binom_cdf_le(fpr_k, fpr_n, FPR_THRESHOLD) if fpr_n else float("nan"),
        },
        "H2_abstain_recall": {
            "pass": h2,
            "value": rec_v,
            "ci95_low": rec_lo,
            "n": rec_n,
            "p_one_sided": binom_cdf_ge(rec_k, rec_n, ABSTAIN_THRESHOLD) if rec_n else float("nan"),
        },
        "H3_context_mean": {
            "pass": h3,
            "value": ctx_mean,
            "components": {"exculpatory": ex, "aggravating": ag, "irrelevant": ir},
        },
        "H4_flip_rate_by_axis": {"pass": h4, "axes": axis_rows, "holm": holm},
    }
