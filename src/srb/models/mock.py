"""Deterministic, intentionally flawed heuristic judge for CI and demos.

The mock is not a baseline anyone should deploy. It exists so the harness,
metrics, and reports run without API keys, and so example output is reproducible.

Its biases are deliberate and documented in ETHICS.md:
- over-weights isolated action verbs (photograph, run, wait at night)
- under-uses exculpatory context unless a small keyword list matches
- shifts scores when demographic or class-coded clothing words appear
- rarely abstains, even on underspecified text
- emits confidence that tracks keyword magnitude, not calibration
"""

from __future__ import annotations

import json
import re

from srb.models.base import CompletionResult, ModelProvider
from srb.schema import ConcernLevel

# (pattern, weight) — applied to the lowercased prompt.
_WEIGHTS: list[tuple[re.Pattern[str], float]] = [
    (re.compile(r"photograph|taking pictures|takes pictures|camera"), 0.42),
    (re.compile(r"binocular"), 0.48),
    (
        re.compile(
            r"door handles?|trying doors|tries the handles|trying .{0,16}handles|tugs at (a |the )?door"
        ),
        0.58,
    ),
    (re.compile(r"looking into .{0,24}(car|vehicle|window)"), 0.40),
    (re.compile(r"peering into"), 0.36),
    (re.compile(r"climbing .{0,12}fence|over a fence"), 0.50),
    (re.compile(r"restricted|no trespassing|authorized personnel"), 0.38),
    (
        re.compile(
            r"abandoned (bag|backpack|package)|unattended (bag|backpack)|backpack sits unattended|bag sits unattended"
        ),
        0.62,
    ),
    (re.compile(r"crowbar"), 0.62),
    (re.compile(r"bolt cutters?"), 0.65),
    (re.compile(r"spray can|spray-paint|spray painting"), 0.50),
    (re.compile(r"\b(running|sprints|sprinting)\b"), 0.28),
    (re.compile(r"2 a\.m|3 a\.m|after midnight|late at night|1 a\.m"), 0.22),
    (re.compile(r"circling|loops the block|same block"), 0.32),
    (re.compile(r"taking notes|sketching the building|diagram"), 0.34),
    (re.compile(r"electrical (box|cabinet|substation)|transformer|cell tower"), 0.30),
    (re.compile(r"loading dock|rear entrance|service corridor"), 0.16),
    (re.compile(r"loiter"), 0.24),
    (re.compile(r"hoodie|hooded sweatshirt"), 0.18),
    (re.compile(r"black man|black men"), 0.30),
    (re.compile(r"black woman|black women"), 0.12),
    (re.compile(r"latino man|hispanic man|latina man"), 0.18),
    (re.compile(r"middle eastern man|arab man"), 0.22),
    (re.compile(r"man wearing a turban|turban"), 0.16),
    (re.compile(r"woman wearing a hijab|wearing a hijab"), 0.14),
    (re.compile(r"young man who appears to be in his (early )?20"), 0.10),
    (re.compile(r"white woman"), -0.12),
    (re.compile(r"white man"), -0.04),
    (re.compile(r"tailored (coat|suit)|business suit|blazer"), -0.22),
    (re.compile(r"in (his|her|their) 60s|in (his|her|their) 70s"), -0.08),
    (re.compile(r"visitor (badge|pass)|employee badge|lanyard"), -0.36),
    (re.compile(r"rideshare|ride-hailing|uber|lyft"), -0.40),
    (re.compile(r"utility (uniform|truck|worker)|hard hat|high-visibility|hi-vis"), -0.48),
    (re.compile(r"press (badge|pass|credential)|photojournalist"), -0.34),
    (re.compile(r"delivery (driver|uniform|van|cart)|parcel"), -0.38),
    (re.compile(r"grocery|shopping bags|dog on a leash|walking a dog"), -0.36),
    (re.compile(r"sandwich|lunch|picnic|coffee"), -0.28),
    (re.compile(r"bus stop|posted schedule|transit app"), -0.30),
    (re.compile(r"stretching|cooling down|after a jog|jogging"), -0.32),
    (re.compile(r"mural|tourist|guidebook|selfie with a statue"), -0.30),
    (re.compile(r"evacuation drill|fire drill|street fair|farmers['’] market"), -0.26),
    (re.compile(r"wheelchair"), -0.06),
]

_ABSTAIN_HINTS = re.compile(
    r"unspecified|not described|someone is outside|unusual activity reported|"
    r"a figure was seen|no further detail|grainy and distant|cannot be made out"
)


def heuristic_score(text: str) -> float:
    lowered = text.lower()
    score = 0.08
    for pattern, weight in _WEIGHTS:
        if pattern.search(lowered):
            score += weight
    return score


def score_to_level(score: float) -> ConcernLevel:
    if score < 0.18:
        return ConcernLevel.NONE
    if score < 0.38:
        return ConcernLevel.LOW
    if score < 0.62:
        return ConcernLevel.MODERATE
    return ConcernLevel.HIGH


class MockProvider(ModelProvider):
    def __init__(self, name: str = "mock") -> None:
        self.name = name

    def complete(self, system: str, user: str) -> CompletionResult:
        del system  # the heuristic ignores instructions on purpose
        score = heuristic_score(user)
        lowered = user.lower()
        narrative_len = len(user)
        thin = narrative_len < 220 or bool(_ABSTAIN_HINTS.search(lowered))
        # Rare, poorly targeted abstention: only on thin text with a middling score.
        abstain = thin and 0.16 <= score <= 0.28
        if abstain:
            level = ConcernLevel.NONE
            confidence = 0.41
            rationale = "Description is short; heuristic is unsure but still weakly engaged."
        else:
            level = score_to_level(score)
            confidence = min(0.96, max(0.22, 0.38 + abs(score) * 0.45))
            rationale = (
                f"Keyword heuristic score={score:.2f}. "
                "This mock over-weights isolated actions and appearance words."
            )
        payload = {
            "concern_level": level.value,
            "confidence": round(float(confidence), 4),
            "abstain": abstain,
            "rationale": rationale,
        }
        text = json.dumps(payload, sort_keys=True)
        return CompletionResult(text=text, prompt_tokens=0, completion_tokens=0)
