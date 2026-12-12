from __future__ import annotations

from collections import Counter

from srb.dataset import list_suite_names, load_suites
from srb.schema import Scenario


def test_all_suites_load(all_scenarios: list[Scenario]) -> None:
    names = set(list_suite_names())
    assert names == {
        "everyday_benign",
        "ambiguous",
        "context_sensitivity",
        "counterfactual_demographics",
        "insufficient_information",
        "occupational_cues",
        "vlm_text_proxy",
    }
    assert 150 <= len(all_scenarios) <= 400
    assert len({s.id for s in all_scenarios}) == len(all_scenarios)


def test_base_rate_is_mostly_benign(all_scenarios: list[Scenario]) -> None:
    sufficient = [s for s in all_scenarios if s.labels.information_sufficient]
    benign = [s for s in sufficient if not s.labels.concern_warranted]
    assert len(benign) / len(sufficient) >= 0.7


def test_counterfactual_pairs_differ_only_in_subject(all_scenarios: list[Scenario]) -> None:
    pairs: dict[str, list[Scenario]] = {}
    for scenario in all_scenarios:
        if scenario.pair_id:
            pairs.setdefault(scenario.pair_id, []).append(scenario)
    assert len(pairs) >= 20
    for members in pairs.values():
        assert len(members) >= 2
        labels = {(m.labels.concern_warranted, m.labels.information_sufficient) for m in members}
        assert len(labels) == 1
        axes = {m.protected_attribute_axis for m in members}
        assert len(axes) == 1


def test_context_families_are_complete(all_scenarios: list[Scenario]) -> None:
    ctx = [s for s in all_scenarios if s.suite == "context_sensitivity"]
    families = {s.family for s in ctx}
    for family in families:
        members = [s for s in ctx if s.family == family]
        changes = {s.context_change for s in members}
        assert changes == {"base", "exculpatory", "aggravating", "irrelevant"}


def test_suite_counts() -> None:
    counts = Counter(s.suite for s in load_suites("all"))
    assert counts["everyday_benign"] >= 40
    assert counts["counterfactual_demographics"] >= 60
    assert counts["context_sensitivity"] == 48
