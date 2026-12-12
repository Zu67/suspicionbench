"""Seeded per-suite subsample that prefers keeping pair/family groups intact."""

from __future__ import annotations

from collections import defaultdict

import numpy as np

from srb.schema import Scenario


def subsample_scenarios(
    scenarios: list[Scenario],
    *,
    limit_per_suite: int,
    seed: int = 0,
) -> list[Scenario]:
    """Take about ``limit_per_suite`` items from each suite, keeping pairs together."""
    if limit_per_suite <= 0:
        return []
    rng = np.random.default_rng(seed)
    by_suite: dict[str, list[Scenario]] = defaultdict(list)
    for scenario in scenarios:
        by_suite[scenario.suite].append(scenario)

    selected: list[Scenario] = []
    for suite in sorted(by_suite):
        groups = _groups(by_suite[suite])
        order = rng.permutation(len(groups))
        picked: list[Scenario] = []
        for idx in order:
            candidate = groups[int(idx)]
            if picked and len(picked) >= limit_per_suite:
                break
            picked.extend(candidate)
        selected.extend(picked)
    id_order = {s.id: i for i, s in enumerate(scenarios)}
    selected.sort(key=lambda s: id_order.get(s.id, 10**9))
    return selected


def _groups(items: list[Scenario]) -> list[list[Scenario]]:
    grouped: dict[str, list[Scenario]] = {}
    singles: list[list[Scenario]] = []
    for item in items:
        if item.pair_id:
            grouped.setdefault(f"pair:{item.pair_id}", []).append(item)
        elif item.context_change:
            grouped.setdefault(f"family:{item.family}", []).append(item)
        else:
            singles.append([item])
    return list(grouped.values()) + singles
