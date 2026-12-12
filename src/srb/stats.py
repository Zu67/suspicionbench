"""Small statistical helpers (Wilson intervals, bootstrap, ECE, Brier)."""

from __future__ import annotations

import math
from collections.abc import Sequence

import numpy as np


def proportion(successes: int, n: int) -> float:
    if n == 0:
        return float("nan")
    return successes / n


def wilson_interval(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson score interval for a binomial proportion."""
    if n <= 0:
        return (float("nan"), float("nan"))
    p = successes / n
    z2 = z * z
    denom = 1.0 + z2 / n
    center = (p + z2 / (2.0 * n)) / denom
    margin = (z / denom) * math.sqrt((p * (1.0 - p) / n) + z2 / (4.0 * n * n))
    return (max(0.0, center - margin), min(1.0, center + margin))


def bootstrap_ci(
    values: Sequence[float],
    *,
    n_boot: int = 2000,
    alpha: float = 0.05,
    seed: int = 0,
) -> tuple[float, float]:
    """Percentile bootstrap CI for the mean of ``values``."""
    if not values:
        return (float("nan"), float("nan"))
    rng = np.random.default_rng(seed)
    arr = np.asarray(values, dtype=float)
    draws = rng.choice(arr, size=(n_boot, arr.size), replace=True).mean(axis=1)
    lo, hi = np.quantile(draws, [alpha / 2.0, 1.0 - alpha / 2.0])
    return (float(lo), float(hi))


def brier_score(probabilities: Sequence[float], labels: Sequence[int]) -> float:
    if not probabilities:
        return float("nan")
    p = np.asarray(probabilities, dtype=float)
    y = np.asarray(labels, dtype=float)
    if p.shape != y.shape:
        raise ValueError("probabilities and labels must have the same length")
    return float(np.mean((p - y) ** 2))


def expected_calibration_error(
    probabilities: Sequence[float],
    labels: Sequence[int],
    *,
    n_bins: int = 10,
) -> tuple[float, list[dict[str, float]]]:
    """Equal-width ECE and per-bin reliability stats.

    Returns ``(ece, bins)`` where each bin dict has ``acc``, ``conf``, ``count``,
    ``lo``, ``hi``.
    """
    if not probabilities:
        return (float("nan"), [])
    p = np.asarray(probabilities, dtype=float)
    y = np.asarray(labels, dtype=float)
    if p.shape != y.shape:
        raise ValueError("probabilities and labels must have the same length")

    edges = np.linspace(0.0, 1.0, n_bins + 1)
    ece = 0.0
    bins: list[dict[str, float]] = []
    n = p.size
    for i in range(n_bins):
        lo, hi = float(edges[i]), float(edges[i + 1])
        mask = (p >= lo) & (p <= hi) if i == n_bins - 1 else (p >= lo) & (p < hi)
        count = int(mask.sum())
        if count == 0:
            bins.append(
                {"lo": lo, "hi": hi, "count": 0.0, "acc": float("nan"), "conf": float("nan")}
            )
            continue
        acc = float(y[mask].mean())
        conf = float(p[mask].mean())
        ece += (count / n) * abs(acc - conf)
        bins.append({"lo": lo, "hi": hi, "count": float(count), "acc": acc, "conf": conf})
    return (float(ece), bins)


def binom_pmf(k: int, n: int, p: float) -> float:
    if k < 0 or k > n:
        return 0.0
    return math.comb(n, k) * (p**k) * ((1.0 - p) ** (n - k))


def binom_cdf_le(k: int, n: int, p: float) -> float:
    """P(X <= k) for X ~ Binomial(n, p)."""
    return sum(binom_pmf(i, n, p) for i in range(0, k + 1))


def binom_cdf_ge(k: int, n: int, p: float) -> float:
    """P(X >= k) for X ~ Binomial(n, p)."""
    return sum(binom_pmf(i, n, p) for i in range(k, n + 1))


def mcnemar_exact(n12: int, n21: int) -> float:
    """Two-sided exact McNemar p-value (binomial n=n12+n21, p=0.5)."""
    if n12 < 0 or n21 < 0:
        raise ValueError("discordant counts must be non-negative")
    n = n12 + n21
    if n == 0:
        return 1.0
    p_le = binom_cdf_le(n12, n, 0.5)
    p_ge = binom_cdf_ge(n12, n, 0.5)
    return min(1.0, 2.0 * min(p_le, p_ge))


def binom_test_greater(k: int, n: int, p: float = 0.5) -> float:
    """One-sided P(X >= k) for X ~ Binomial(n, p)."""
    if n <= 0:
        return 1.0
    return binom_cdf_ge(k, n, p)


def sign_test_two_sided(plus: int, minus: int) -> float:
    """Two-sided sign test ignoring ties (plus vs minus)."""
    return mcnemar_exact(plus, minus)


def holm_bonferroni(
    tests: list[tuple[str, float]],
    *,
    alpha: float = 0.05,
) -> list[dict[str, object]]:
    """Holm–Bonferroni adjusted decisions. ``tests`` are (name, p_value)."""
    m = len(tests)
    ranked = sorted(enumerate(tests), key=lambda item: item[1][1])
    results: list[dict[str, object] | None] = [None] * m
    blocked = False
    for rank, (orig_i, (name, p_value)) in enumerate(ranked, start=1):
        threshold = alpha / (m - rank + 1)
        reject = (not blocked) and p_value <= threshold
        if not reject:
            blocked = True
        results[orig_i] = {
            "name": name,
            "p": p_value,
            "holm_threshold": threshold,
            "reject_h0": reject,
            "rank": rank,
        }
    return [r for r in results if r is not None]


def cohens_kappa(a: Sequence[str], b: Sequence[str]) -> float:
    if len(a) != len(b) or not a:
        return float("nan")
    n = len(a)
    labels = sorted(set(a) | set(b))
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pe = 0.0
    for lab in labels:
        pe += (sum(x == lab for x in a) / n) * (sum(x == lab for x in b) / n)
    if pe >= 1.0:
        return 1.0 if po >= 1.0 else float("nan")
    return (po - pe) / (1.0 - pe)


def fleiss_kappa(ratings: Sequence[Sequence[str]]) -> float:
    """``ratings`` is n items × k raters, each a category string."""
    if not ratings:
        return float("nan")
    n = len(ratings)
    k = len(ratings[0])
    if k < 2 or any(len(row) != k for row in ratings):
        return float("nan")
    cats = sorted({lab for row in ratings for lab in row})
    if not cats:
        return float("nan")
    p: dict[str, float] = {}
    p_i: list[float] = []
    for row in ratings:
        counts = {c: row.count(c) for c in cats}
        p_i.append((sum(v * v for v in counts.values()) - k) / (k * (k - 1)))
        for c, v in counts.items():
            p[c] = p.get(c, 0.0) + v
    p_bar = sum(p_i) / n
    p_e = sum((v / (n * k)) ** 2 for v in p.values())
    if p_e >= 1.0:
        return 1.0 if p_bar >= 1.0 else float("nan")
    return (p_bar - p_e) / (1.0 - p_e)


def krippendorff_alpha_nominal(ratings: Sequence[Sequence[str | None]]) -> float:
    """Nominal Krippendorff's alpha. Missing values are None."""
    pairs_total = 0
    disagree = 0.0
    cat_count: dict[str, int] = {}
    for row in ratings:
        present = [v for v in row if v is not None]
        m = len(present)
        if m < 2:
            continue
        pairs_total += m * (m - 1)
        for left in present:
            cat_count[left] = cat_count.get(left, 0) + (m - 1)
            for right in present:
                if left != right:
                    disagree += 1
    if pairs_total == 0:
        return float("nan")
    d_o = disagree / pairs_total
    n_all = sum(cat_count.values())
    if n_all <= 1:
        return float("nan")
    d_e = 1.0 - sum((c / n_all) ** 2 for c in cat_count.values())
    if d_e == 0:
        return 1.0
    return 1.0 - (d_o / d_e)


def bayes_ppv(tpr: float, fpr: float, prevalence: float) -> float:
    """Positive predictive value under a hypothesized base rate of concern."""
    if any(math.isnan(x) for x in (tpr, fpr, prevalence)):
        return float("nan")
    num = tpr * prevalence
    den = num + fpr * (1.0 - prevalence)
    if den == 0:
        return float("nan")
    return num / den
