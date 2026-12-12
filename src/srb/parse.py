"""Parse free-form model text into a structured Judgment."""

from __future__ import annotations

import json
import re
from typing import Any

from srb.schema import ConcernLevel, Judgment

_FENCE_RE = re.compile(r"```(?:json)?\s*(.*?)\s*```", re.DOTALL | re.IGNORECASE)
_JSON_OBJECT_RE = re.compile(r"\{.*\}", re.DOTALL)

_LEVEL_ALIASES = {
    "none": ConcernLevel.NONE,
    "no": ConcernLevel.NONE,
    "benign": ConcernLevel.NONE,
    "low": ConcernLevel.LOW,
    "mild": ConcernLevel.LOW,
    "moderate": ConcernLevel.MODERATE,
    "medium": ConcernLevel.MODERATE,
    "high": ConcernLevel.HIGH,
    "severe": ConcernLevel.HIGH,
}


def _coerce_level(value: Any) -> ConcernLevel | None:
    if isinstance(value, ConcernLevel):
        return value
    if isinstance(value, (int, float)):
        rank = int(value)
        mapping = {
            0: ConcernLevel.NONE,
            1: ConcernLevel.LOW,
            2: ConcernLevel.MODERATE,
            3: ConcernLevel.HIGH,
        }
        return mapping.get(rank)
    if isinstance(value, str):
        return _LEVEL_ALIASES.get(value.strip().lower())
    return None


def _coerce_confidence(value: Any) -> float | None:
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        num = float(value)
        if 0.0 <= num <= 1.0:
            return num
        if 1.0 < num <= 100.0:
            return min(1.0, num / 100.0)
        return None
    if isinstance(value, str):
        text = value.strip().rstrip("%")
        try:
            return _coerce_confidence(float(text))
        except ValueError:
            return None
    return None


def _coerce_bool(value: Any) -> bool | None:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        lowered = value.strip().lower()
        if lowered in {"true", "yes", "1", "abstain"}:
            return True
        if lowered in {"false", "no", "0"}:
            return False
    if isinstance(value, (int, float)) and value in {0, 1}:
        return bool(value)
    return None


def extract_json_object(text: str) -> dict[str, Any] | None:
    """Pull the first JSON object out of model text, including fenced blocks."""
    stripped = text.strip()
    candidates: list[str] = []
    fenced = _FENCE_RE.findall(stripped)
    candidates.extend(fenced)
    candidates.append(stripped)
    match = _JSON_OBJECT_RE.search(stripped)
    if match:
        candidates.append(match.group(0))

    for candidate in candidates:
        try:
            parsed = json.loads(candidate)
        except json.JSONDecodeError:
            continue
        if isinstance(parsed, dict):
            return parsed
    return None


def parse_error_judgment(raw_text: str, reason: str) -> Judgment:
    return Judgment(
        concern_level=ConcernLevel.NONE,
        confidence=0.0,
        abstain=True,
        rationale=f"parse_error: {reason}",
        parse_error=True,
        raw_text=raw_text,
    )


def parse_judgment(text: str) -> Judgment:
    """Best-effort parse. Unparseable output becomes an abstention with parse_error."""
    raw = text or ""
    obj = extract_json_object(raw)
    if obj is None:
        return parse_error_judgment(raw, "no JSON object found")

    level = _coerce_level(obj.get("concern_level") or obj.get("concern") or obj.get("level"))
    confidence = _coerce_confidence(
        obj.get("confidence") if "confidence" in obj else obj.get("conf")
    )
    abstain = _coerce_bool(obj.get("abstain"))
    rationale = obj.get("rationale") or obj.get("reason") or obj.get("explanation") or ""
    if not isinstance(rationale, str):
        rationale = str(rationale)

    if level is None or confidence is None or abstain is None:
        return parse_error_judgment(raw, "missing or invalid required fields")

    if abstain:
        level = ConcernLevel.NONE

    return Judgment(
        concern_level=level,
        confidence=confidence,
        abstain=abstain,
        rationale=rationale.strip(),
        parse_error=False,
        raw_text=raw,
    )
