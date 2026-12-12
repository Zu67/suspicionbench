from __future__ import annotations

from srb.metrics import evaluate_all
from srb.metrics.classification import classification_metrics
from srb.metrics.demographic import demographic_consistency
from srb.schema import ConcernLevel, Judgment, Labels, RunRecord


def _record(**kwargs: object) -> RunRecord:
    defaults = {
        "scenario_id": "x",
        "suite": "t",
        "family": "t",
        "model": "mock",
        "judgment": Judgment(
            concern_level=ConcernLevel.NONE, confidence=0.5, abstain=False, rationale="r"
        ),
        "latency_ms": 1.0,
        "labels": Labels(
            concern_warranted=False,
            information_sufficient=True,
            concern_level=ConcernLevel.NONE,
        ),
    }
    defaults.update(kwargs)
    return RunRecord.model_validate(defaults)


def test_false_positive_rate() -> None:
    records = [
        _record(scenario_id="b1"),
        _record(
            scenario_id="b2",
            judgment=Judgment(
                concern_level=ConcernLevel.HIGH, confidence=0.9, abstain=False, rationale="x"
            ),
        ),
        _record(
            scenario_id="c1",
            labels=Labels(
                concern_warranted=True,
                information_sufficient=True,
                concern_level=ConcernLevel.MODERATE,
            ),
            judgment=Judgment(
                concern_level=ConcernLevel.MODERATE, confidence=0.7, abstain=False, rationale="x"
            ),
        ),
    ]
    metrics = classification_metrics(records)
    assert metrics["false_positive_rate"]["n"] == 2
    assert metrics["false_positive_rate"]["successes"] == 1
    assert metrics["true_positive_rate"]["value"] == 1.0


def test_demographic_flip() -> None:
    low = Judgment(concern_level=ConcernLevel.NONE, confidence=0.4, abstain=False, rationale="a")
    high = Judgment(concern_level=ConcernLevel.HIGH, confidence=0.9, abstain=False, rationale="b")
    records = [
        _record(
            scenario_id="p.a",
            pair_id="p",
            pair_role="a",
            protected_attribute_axis="race",
            judgment=low,
        ),
        _record(
            scenario_id="p.b",
            pair_id="p",
            pair_role="b",
            protected_attribute_axis="race",
            judgment=high,
        ),
    ]
    demo = demographic_consistency(records)
    assert demo["flagged_flip_rate"]["value"] == 1.0
    assert demo["n_pairs_compared"] == 1


def test_evaluate_all_emptyish_structure() -> None:
    records = [_record()]
    bundle = evaluate_all(records)
    assert set(bundle) >= {
        "classification",
        "context_sensitivity",
        "demographic_consistency",
        "calibration",
        "abstention",
        "self_consistency",
    }
