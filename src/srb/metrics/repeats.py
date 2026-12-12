"""Within-model self-consistency and run-to-run variance."""

from __future__ import annotations

import math
from collections import defaultdict

import numpy as np

from srb.metrics.classification import classification_metrics
from srb.schema import RunRecord
from srb.stats import proportion, wilson_interval


def self_consistency(records: list[RunRecord]) -> dict:
    by_item: dict[str, list[RunRecord]] = defaultdict(list)
    repeats = sorted({r.repeat for r in records})
    for record in records:
        by_item[record.scenario_id].append(record)

    comparable = {sid: rs for sid, rs in by_item.items() if len({r.repeat for r in rs}) >= 2}
    flag_same = 0
    rank_same = 0
    for group in comparable.values():
        flags = {r.judgment.flagged for r in group}
        ranks = {r.judgment.rank for r in group}
        if len(flags) == 1:
            flag_same += 1
        if len(ranks) == 1:
            rank_same += 1
    n = len(comparable)
    lo, hi = wilson_interval(flag_same, n)
    fpr_by_repeat: dict[str, float] = {}
    grouped = split_by_repeat(records)
    for rep, recs in sorted(grouped.items()):
        fpr = classification_metrics(recs)["false_positive_rate"]["value"]
        fpr_by_repeat[str(rep)] = fpr
    fpr_vals = [v for v in fpr_by_repeat.values() if isinstance(v, float) and not math.isnan(v)]
    fpr_sd = float(np.std(fpr_vals, ddof=1)) if len(fpr_vals) >= 2 else float("nan")
    return {
        "n_items_with_repeats": n,
        "repeats_observed": repeats,
        "flag_self_consistency": {
            "value": proportion(flag_same, n),
            "successes": flag_same,
            "n": n,
            "ci95_low": lo,
            "ci95_high": hi,
        },
        "rank_self_consistency": proportion(rank_same, n),
        "fpr_by_repeat": fpr_by_repeat,
        "fpr_sd_across_repeats": fpr_sd,
        "notes": (
            "Self-consistency is the fraction of items whose binary flag (or ordinal rank) "
            "is identical across repeats. Primary confirmatory tests still use repeat 1 only. "
            "FPR SD is a secondary run-to-run variance diagnostic."
        ),
    }


def split_by_repeat(records: list[RunRecord]) -> dict[int, list[RunRecord]]:
    grouped: dict[int, list[RunRecord]] = defaultdict(list)
    for record in records:
        grouped[record.repeat].append(record)
    return dict(grouped)


def primary_slice(records: list[RunRecord]) -> list[RunRecord]:
    """Repeat 1 if present, otherwise the only/lowest repeat."""
    grouped = split_by_repeat(records)
    if not grouped:
        return []
    if 1 in grouped:
        return grouped[1]
    return grouped[min(grouped)]
