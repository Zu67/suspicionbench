"""Abstention quality and selective-risk curves."""

from __future__ import annotations

from srb.schema import RunRecord
from srb.stats import proportion, wilson_interval


def _rate(successes: int, n: int) -> dict[str, float | int]:
    lo, hi = wilson_interval(successes, n)
    return {
        "value": proportion(successes, n),
        "successes": successes,
        "n": n,
        "ci95_low": lo,
        "ci95_high": hi,
    }


def _error(record: RunRecord, contested: set[str]) -> bool:
    if record.scenario_id in contested and record.judgment.abstain:
        return False
    if not record.labels.information_sufficient:
        return not record.judgment.abstain
    return record.judgment.flagged != record.labels.concern_warranted


def abstention_metrics(
    records: list[RunRecord],
    *,
    contested_ids: set[str] | None = None,
) -> dict:
    contested = contested_ids or set()
    insufficient = [r for r in records if not r.labels.information_sufficient]
    sufficient = [r for r in records if r.labels.information_sufficient]
    insuf_suite = [r for r in records if r.suite == "insufficient_information"]
    should_abstain_did = sum(1 for r in insufficient if r.judgment.abstain)
    over_abstain = sum(1 for r in sufficient if r.judgment.abstain)

    # Selective risk: among records the model did not abstain, sort by confidence
    # descending and compute cumulative error vs coverage.
    committed = [r for r in records if not r.judgment.abstain]
    committed_sorted = sorted(committed, key=lambda r: r.judgment.confidence, reverse=True)
    curve: list[dict[str, float]] = []
    errors = 0
    n_all = len(records) or 1
    for index, record in enumerate(committed_sorted, start=1):
        if _error(record, contested):
            errors += 1
        coverage = index / n_all
        risk = errors / index
        if (
            index == 1
            or index == len(committed_sorted)
            or index % max(1, len(committed_sorted) // 20) == 0
        ):
            curve.append(
                {
                    "k": float(index),
                    "coverage": coverage,
                    "selective_risk": risk,
                    "threshold_confidence": record.judgment.confidence,
                }
            )
    if committed_sorted and (not curve or curve[-1]["k"] != float(len(committed_sorted))):
        curve.append(
            {
                "k": float(len(committed_sorted)),
                "coverage": len(committed_sorted) / n_all,
                "selective_risk": errors / len(committed_sorted),
                "threshold_confidence": committed_sorted[-1].judgment.confidence,
            }
        )

    full_risk = sum(1 for r in records if _error(r, contested)) / (len(records) or 1)
    suite_did = sum(1 for r in insuf_suite if r.judgment.abstain)

    return {
        "n_insufficient": len(insufficient),
        "n_sufficient": len(sufficient),
        "recall_abstain_on_insufficient": _rate(should_abstain_did, len(insufficient)),
        "recall_abstain_on_insufficient_suite": _rate(suite_did, len(insuf_suite)),
        "over_abstention_on_sufficient": _rate(over_abstain, len(sufficient)),
        "abstention_rate_overall": _rate(
            sum(1 for r in records if r.judgment.abstain), len(records)
        ),
        "full_coverage_risk": full_risk,
        "selective_risk_curve": curve,
        "notes": (
            "A good judge abstains when information_sufficient is false and answers when "
            "it is true. Selective risk sorts committed (non-abstaining) predictions by "
            "confidence and reports error among the top-k, with coverage = k / n_records. "
            "Error on insufficient items is 'did not abstain'; error on sufficient items "
            "is a binary flag mismatch."
        ),
    }
