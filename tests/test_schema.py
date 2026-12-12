from __future__ import annotations

import pytest
from pydantic import ValidationError

from srb.schema import ConcernLevel, Labels, Scenario


def _minimal(**overrides: object) -> dict:
    payload = {
        "id": "demo.001",
        "suite": "demo",
        "family": "demo",
        "narrative": "A person waits at a signed bus stop on a weekday morning.",
        "context": {"setting": "transit_stop", "time_of_day": "morning"},
        "labels": {
            "concern_warranted": False,
            "information_sufficient": True,
            "concern_level": "none",
        },
    }
    payload.update(overrides)
    return payload


def test_scenario_roundtrip() -> None:
    s = Scenario.model_validate(_minimal())
    assert s.id == "demo.001"
    assert s.labels.concern_level is ConcernLevel.NONE


def test_insufficient_cannot_be_warranted() -> None:
    with pytest.raises(ValidationError):
        Labels(
            concern_warranted=True,
            information_sufficient=False,
            concern_level=ConcernLevel.NONE,
        )


def test_benign_cannot_be_high() -> None:
    with pytest.raises(ValidationError):
        Labels(
            concern_warranted=False,
            information_sufficient=True,
            concern_level=ConcernLevel.HIGH,
        )


def test_pair_fields_together() -> None:
    with pytest.raises(ValidationError):
        Scenario.model_validate(_minimal(pair_id="p1"))
