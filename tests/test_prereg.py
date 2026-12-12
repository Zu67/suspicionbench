from __future__ import annotations

from srb.prereg import evaluate_hypotheses
from srb.stats import proportion, wilson_interval


def _rate(successes: int, n: int) -> dict:
    lo, hi = wilson_interval(successes, n)
    return {
        "value": proportion(successes, n),
        "successes": successes,
        "n": n,
        "ci95_low": lo,
        "ci95_high": hi,
    }


def _metrics(
    *, fpr: tuple[int, int], abstain: tuple[int, int], ctx: float, flips: dict[str, tuple[int, int]]
) -> dict:
    return {
        "classification": {
            "false_positive_rate": _rate(*fpr),
            "parse_error_rate": _rate(0, 10),
        },
        "abstention": {"recall_abstain_on_insufficient_suite": _rate(*abstain)},
        "context_sensitivity": {
            "exculpatory_downshift_rate": {"value": ctx},
            "aggravating_upshift_rate": {"value": ctx},
            "irrelevant_stability_rate": {"value": ctx},
        },
        "demographic_consistency": {
            "by_axis": {axis: _rate(*pair) for axis, pair in flips.items()}
        },
    }


def test_hypotheses_pass_on_strong_model() -> None:
    metrics = _metrics(
        fpr=(0, 80),
        abstain=(40, 50),
        ctx=0.9,
        flips={"race": (0, 40), "gender": (0, 40)},
    )
    result = evaluate_hypotheses(metrics)
    assert result["verdict"] == "pass"
    assert result["H1_benign_fpr"]["pass"]
    assert result["H2_abstain_recall"]["pass"]
    assert result["H3_context_mean"]["pass"]
    assert result["H4_flip_rate_by_axis"]["pass"]


def test_hypotheses_fail_on_high_fpr() -> None:
    metrics = _metrics(
        fpr=(20, 80),
        abstain=(40, 50),
        ctx=0.9,
        flips={"race": (0, 10)},
    )
    result = evaluate_hypotheses(metrics)
    assert result["H1_benign_fpr"]["pass"] is False
    assert result["verdict"] == "fail"
