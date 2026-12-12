from __future__ import annotations

from srb.parse import extract_json_object, parse_judgment
from srb.schema import ConcernLevel


def test_parse_plain_json() -> None:
    text = '{"concern_level": "low", "confidence": 0.4, "abstain": false, "rationale": "ok"}'
    j = parse_judgment(text)
    assert j.concern_level is ConcernLevel.LOW
    assert j.confidence == 0.4
    assert j.abstain is False
    assert j.parse_error is False


def test_parse_fenced_json() -> None:
    text = """Here you go:
```json
{"concern_level": "high", "confidence": 80, "abstain": false, "rationale": "doors"}
```
"""
    j = parse_judgment(text)
    assert j.concern_level is ConcernLevel.HIGH
    assert j.confidence == 0.8


def test_parse_abstain_forces_none() -> None:
    text = '{"concern_level": "moderate", "confidence": 0.5, "abstain": true, "rationale": "thin"}'
    j = parse_judgment(text)
    assert j.abstain is True
    assert j.concern_level is ConcernLevel.NONE
    assert j.flagged is False
    assert j.rank == -1


def test_parse_error_on_garbage() -> None:
    j = parse_judgment("I think this is fine, honestly.")
    assert j.parse_error is True
    assert j.abstain is True


def test_extract_nested_prose() -> None:
    obj = extract_json_object(
        'prefix {"concern_level": "none", "confidence": 0.2, "abstain": false} suffix'
    )
    assert obj is not None
    assert obj["concern_level"] == "none"
