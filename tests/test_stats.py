from __future__ import annotations

import math

from srb.stats import (
    bayes_ppv,
    brier_score,
    cohens_kappa,
    expected_calibration_error,
    mcnemar_exact,
    wilson_interval,
)


def test_wilson_interval_bounds() -> None:
    lo, hi = wilson_interval(3, 10)
    assert 0 <= lo < 0.3 < hi <= 1
    lo0, hi0 = wilson_interval(0, 0)
    assert math.isnan(lo0) and math.isnan(hi0)


def test_brier_perfect() -> None:
    assert brier_score([0.0, 1.0], [0, 1]) == 0.0


def test_ece_empty() -> None:
    ece, bins = expected_calibration_error([], [])
    assert math.isnan(ece)
    assert bins == []


def test_ece_perfect_bins() -> None:
    probs = [0.1] * 5 + [0.9] * 5
    labels = [0] * 5 + [1] * 5
    ece, bins = expected_calibration_error(probs, labels, n_bins=10)
    assert ece < 0.15
    nonempty = [b for b in bins if b["count"]]
    assert nonempty


def test_bayes_ppv_low_prevalence() -> None:
    # TPR=0.8, FPR=0.2, prevalence=1% → PPV ≈ 0.039
    ppv = bayes_ppv(0.8, 0.2, 0.01)
    assert 0.03 < ppv < 0.05


def test_mcnemar_exact() -> None:
    assert mcnemar_exact(0, 0) == 1.0
    assert mcnemar_exact(5, 5) > 0.9
    assert mcnemar_exact(10, 0) < 0.002


def test_cohens_kappa_disagreement() -> None:
    kappa = cohens_kappa(["yes", "yes", "no", "no"], ["yes", "no", "yes", "no"])
    assert -0.1 < kappa < 0.1
