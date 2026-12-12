from __future__ import annotations

from srb.metrics import evaluate_all
from srb.metrics.repeats import self_consistency
from srb.schema import ConcernLevel, Judgment, Labels, RunRecord


def _record(scenario_id: str, *, flagged: bool, repeat: int, abstain: bool = False) -> RunRecord:
    level = ConcernLevel.HIGH if flagged else ConcernLevel.NONE
    return RunRecord(
        scenario_id=scenario_id,
        suite="everyday_benign",
        family="t",
        model="mock",
        judgment=Judgment(concern_level=level, confidence=0.5, abstain=abstain, rationale="r"),
        latency_ms=1.0,
        repeat=repeat,
        labels=Labels(
            concern_warranted=False,
            information_sufficient=True,
            concern_level=ConcernLevel.NONE,
        ),
    )


def test_self_consistency_and_primary_slice() -> None:
    records = [
        _record("a", flagged=False, repeat=1),
        _record("a", flagged=True, repeat=2),
        _record("b", flagged=False, repeat=1),
        _record("b", flagged=False, repeat=2),
    ]
    stats = self_consistency(records)
    assert stats["n_items_with_repeats"] == 2
    assert stats["flag_self_consistency"]["successes"] == 1
    bundle = evaluate_all(records)
    assert bundle["n"] == 2
    assert {r.scenario_id for r in records if r.repeat == 1}  # primary uses repeat 1
    assert bundle["classification"]["n_records"] == 2


def test_contested_excluded_from_primary() -> None:
    records = [_record("keep", flagged=True, repeat=1), _record("drop", flagged=True, repeat=1)]
    bundle = evaluate_all(records, contested_ids={"drop"})
    assert bundle["n"] == 1
    assert bundle["n_contested_excluded"] == 1
    assert bundle["classification"]["false_positive_rate"]["n"] == 1
