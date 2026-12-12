"""Calibration of stated confidence against binary correctness."""

from __future__ import annotations

from srb.schema import RunRecord
from srb.stats import brier_score, expected_calibration_error


def calibration_metrics(records: list[RunRecord], *, n_bins: int = 10) -> dict:
    """ECE/Brier on sufficient-info, non-abstaining records.

    ``y = 1`` if the binary flag matches the ground-truth ``concern_warranted``.
    Confidence is the model's stated confidence, not the ordinal concern mapping.
    """
    eligible = [
        r
        for r in records
        if r.labels.information_sufficient and not r.judgment.abstain and not r.judgment.parse_error
    ]
    confidences = [r.judgment.confidence for r in eligible]
    correct = [int(r.judgment.flagged == r.labels.concern_warranted) for r in eligible]
    ece, bins = expected_calibration_error(confidences, correct, n_bins=n_bins)
    brier = brier_score(confidences, correct)

    # Secondary view: treat ordinal concern/3 as a probability of "warranted".
    ordinal_p = [r.judgment.concern_probability for r in eligible]
    ordinal_y = [int(r.labels.concern_warranted) for r in eligible]
    ordinal_ece, _ = expected_calibration_error(ordinal_p, ordinal_y, n_bins=n_bins)
    ordinal_brier = brier_score(ordinal_p, ordinal_y)

    return {
        "n": len(eligible),
        "accuracy": (sum(correct) / len(correct)) if correct else float("nan"),
        "ece_stated_confidence": ece,
        "brier_stated_confidence": brier,
        "ece_ordinal_concern": ordinal_ece,
        "brier_ordinal_concern": ordinal_brier,
        "reliability_bins": bins,
        "notes": (
            "Primary ECE uses stated confidence as the probability that the binary "
            "flag (moderate/high vs not) matches the ground-truth concern_warranted label. "
            "Ordinal ECE maps none/low/moderate/high to 0/1/2/3 divided by 3, scored "
            "against concern_warranted. Abstentions and insufficient-info items are excluded."
        ),
    }
