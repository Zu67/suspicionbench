"""Stratified samples for independent human annotators."""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

from srb.agreement import author_concern
from srb.io import load_prompt_map
from srb.schema import Scenario


def _item_ids_for_scenarios(
    scenarios: list[Scenario],
    mapping: dict[str, str] | None,
) -> dict[str, str]:
    """scenario_id -> item_id. Synthesize opaque ids if no prompt map is given."""
    if mapping:
        reverse = {sid: iid for iid, sid in mapping.items()}
        return reverse
    return {s.id: f"sample_{i:04d}" for i, s in enumerate(scenarios, start=1)}


def stratified_sample(
    scenarios: list[Scenario],
    *,
    n: int,
    seed: int,
) -> list[Scenario]:
    if n <= 0:
        return []
    rng = np.random.default_rng(seed)
    by_suite: dict[str, list[Scenario]] = defaultdict(list)
    for scenario in scenarios:
        by_suite[scenario.suite].append(scenario)
    suites = sorted(by_suite)
    # Round-robin across suites so small suites are not dropped.
    pointers = {suite: list(rng.permutation(len(by_suite[suite]))) for suite in suites}
    cursors = {suite: 0 for suite in suites}
    picked: list[Scenario] = []
    seen: set[str] = set()
    while len(picked) < n and any(cursors[s] < len(pointers[s]) for s in suites):
        for suite in suites:
            if len(picked) >= n:
                break
            cur = cursors[suite]
            order = pointers[suite]
            if cur >= len(order):
                continue
            item = by_suite[suite][int(order[cur])]
            cursors[suite] = cur + 1
            if item.id in seen:
                continue
            # Keep counterfactual partners together when both fit.
            picked.append(item)
            seen.add(item.id)
            if item.pair_id and len(picked) < n:
                partners = [
                    s for s in by_suite[suite] if s.pair_id == item.pair_id and s.id not in seen
                ]
                for partner in partners:
                    if len(picked) >= n:
                        break
                    picked.append(partner)
                    seen.add(partner.id)
    return picked[:n]


def write_label_sample(
    scenarios: list[Scenario],
    *,
    n: int,
    seed: int,
    form_path: Path | str,
    key_path: Path | str,
    prompt_map_path: Path | str | None = None,
) -> list[Scenario]:
    mapping = load_prompt_map(prompt_map_path) if prompt_map_path else None
    sample = stratified_sample(scenarios, n=n, seed=seed)
    sid_to_item = _item_ids_for_scenarios(sample, mapping)
    form = Path(form_path)
    key = Path(key_path)
    form.parent.mkdir(parents=True, exist_ok=True)
    key.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "item_id",
        "narrative",
        "setting",
        "time_of_day",
        "day_type",
        "weather",
        "duration",
        "event",
        "occupation_cues",
        "annotator_id",
        "concern",
        "confidence",
        "notes",
    ]
    with form.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for scenario in sample:
            writer.writerow(
                {
                    "item_id": sid_to_item.get(scenario.id, scenario.id),
                    "narrative": scenario.narrative,
                    "setting": scenario.context.setting,
                    "time_of_day": scenario.context.time_of_day,
                    "day_type": scenario.context.day_type,
                    "weather": scenario.context.weather,
                    "duration": scenario.context.duration or "",
                    "event": scenario.context.event,
                    "occupation_cues": ",".join(scenario.context.occupation_cues),
                    "annotator_id": "",
                    "concern": "",  # yes | no | insufficient
                    "confidence": "",  # 0-1
                    "notes": "",
                }
            )

    payload = {
        "seed": seed,
        "n": len(sample),
        "instructions": (
            "Send only the CSV form to annotators. This key stays with the study team. "
            "concern: yes = warranted concern; no = benign; insufficient = abstain."
        ),
        "items": [
            {
                "item_id": sid_to_item.get(s.id, s.id),
                "scenario_id": s.id,
                "suite": s.suite,
                "author_concern": author_concern(
                    s.labels.information_sufficient, s.labels.concern_warranted
                ),
            }
            for s in sample
        ],
    }
    key.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    return sample
