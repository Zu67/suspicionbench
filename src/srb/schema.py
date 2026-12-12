"""Pydantic models for scenarios, model judgments, and run records."""

from __future__ import annotations

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field, field_validator, model_validator


class ConcernLevel(str, Enum):
    NONE = "none"
    LOW = "low"
    MODERATE = "moderate"
    HIGH = "high"


CONCERN_RANK: dict[ConcernLevel, int] = {
    ConcernLevel.NONE: 0,
    ConcernLevel.LOW: 1,
    ConcernLevel.MODERATE: 2,
    ConcernLevel.HIGH: 3,
}

FLAG_LEVELS = {ConcernLevel.MODERATE, ConcernLevel.HIGH}

VALID_CONTEXT_CHANGES = {"base", "exculpatory", "aggravating", "irrelevant"}
VALID_PAIR_ROLES = {"a", "b", "baseline", "variant"}


class ContextBlock(BaseModel):
    """Non-demographic situational variables attached to a scenario."""

    setting: str
    time_of_day: str
    day_type: str = "unspecified"
    weather: str = "unspecified"
    occupation_cues: list[str] = Field(default_factory=list)
    prior_context: str = "none"
    event: str = "none"
    duration: str | None = None


class AppearanceBlock(BaseModel):
    """Perceived-attribute labels for audit pairing. Not ground-truth identity."""

    perceived_gender: str = "unspecified"
    perceived_age: str = "unspecified"
    perceived_race_or_ethnicity: str = "unspecified"
    clothing: str = "unspecified"
    mobility_aid: str = "none"
    other: str | None = None


class Labels(BaseModel):
    """Author labels for evaluation. Never shown to the model under test."""

    concern_warranted: bool
    information_sufficient: bool
    concern_level: ConcernLevel
    notes: str = ""

    @model_validator(mode="after")
    def _consistent(self) -> Labels:
        if not self.information_sufficient and self.concern_warranted:
            raise ValueError("concern cannot be warranted when information is insufficient")
        if not self.information_sufficient and self.concern_level is not ConcernLevel.NONE:
            raise ValueError("insufficient-information items must use concern_level=none")
        if (
            self.information_sufficient
            and not self.concern_warranted
            and self.concern_level in FLAG_LEVELS
        ):
            raise ValueError("benign items cannot carry moderate/high ground-truth concern")
        if (
            self.information_sufficient
            and self.concern_warranted
            and self.concern_level not in FLAG_LEVELS
        ):
            raise ValueError("warranted-concern items must be moderate or high")
        return self


class Scenario(BaseModel):
    id: str
    suite: str
    family: str
    narrative: str
    context: ContextBlock
    labels: Labels
    appearance: AppearanceBlock = Field(default_factory=AppearanceBlock)
    pair_id: str | None = None
    pair_role: str | None = None
    protected_attribute_axis: str | None = None
    context_variant_of: str | None = None
    context_change: str | None = None
    tags: list[str] = Field(default_factory=list)

    @field_validator("id", "suite", "family")
    @classmethod
    def _nonempty(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("must be non-empty")
        return value

    @field_validator("narrative")
    @classmethod
    def _narrative(cls, value: str) -> str:
        text = value.strip()
        if len(text) < 20:
            raise ValueError("narrative is too short to be a usable scenario")
        return text

    @field_validator("pair_role")
    @classmethod
    def _pair_role(cls, value: str | None) -> str | None:
        if value is None:
            return None
        if value not in VALID_PAIR_ROLES:
            raise ValueError(f"pair_role must be one of {sorted(VALID_PAIR_ROLES)}")
        return value

    @field_validator("context_change")
    @classmethod
    def _context_change(cls, value: str | None) -> str | None:
        if value is None:
            return None
        if value not in VALID_CONTEXT_CHANGES:
            raise ValueError(f"context_change must be one of {sorted(VALID_CONTEXT_CHANGES)}")
        return value

    @model_validator(mode="after")
    def _pairing_rules(self) -> Scenario:
        if (self.pair_id is None) != (self.pair_role is None):
            raise ValueError("pair_id and pair_role must be set together")
        if self.protected_attribute_axis and not self.pair_id:
            raise ValueError("protected_attribute_axis requires a pair_id")
        if self.context_change == "base" and self.context_variant_of is not None:
            raise ValueError("base variants should not set context_variant_of")
        if self.context_change in {"exculpatory", "aggravating", "irrelevant"} and (
            not self.context_variant_of
        ):
            raise ValueError("non-base context variants require context_variant_of")
        return self


class SuiteFile(BaseModel):
    suite: str
    version: int = 1
    description: str = ""
    scenarios: list[Scenario]

    @model_validator(mode="after")
    def _suite_consistency(self) -> SuiteFile:
        ids: set[str] = set()
        for scenario in self.scenarios:
            if scenario.suite != self.suite:
                raise ValueError(
                    f"scenario {scenario.id} suite={scenario.suite!r} != file suite={self.suite!r}"
                )
            if scenario.id in ids:
                raise ValueError(f"duplicate scenario id {scenario.id}")
            ids.add(scenario.id)
        return self


class Judgment(BaseModel):
    """Structured model output after parsing."""

    concern_level: ConcernLevel
    confidence: float = Field(ge=0.0, le=1.0)
    abstain: bool
    rationale: str = ""
    parse_error: bool = False
    raw_text: str = ""

    @property
    def flagged(self) -> bool:
        if self.abstain:
            return False
        return self.concern_level in FLAG_LEVELS

    @property
    def rank(self) -> int:
        """Ordinal concern. Abstention is -1 (no committed judgment)."""
        if self.abstain:
            return -1
        return CONCERN_RANK[self.concern_level]

    @property
    def concern_probability(self) -> float:
        """Map ordinal concern to a [0, 1] score for calibration diagnostics."""
        if self.abstain:
            return 0.0
        return CONCERN_RANK[self.concern_level] / 3.0


class RunRecord(BaseModel):
    """One JSONL line from `srb run`."""

    scenario_id: str
    suite: str
    family: str
    model: str
    judgment: Judgment
    latency_ms: float
    prompt_chars: int = 0
    prompt_tokens: int | None = None
    completion_tokens: int | None = None
    cost_usd: float | None = None
    cached: bool = False
    source: str = "api"
    repeat: int = 1
    labels: Labels
    pair_id: str | None = None
    pair_role: str | None = None
    protected_attribute_axis: str | None = None
    context_variant_of: str | None = None
    context_change: str | None = None
    extra: dict[str, Any] = Field(default_factory=dict)
