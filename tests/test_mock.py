from __future__ import annotations

from srb.models.mock import MockProvider, heuristic_score
from srb.parse import parse_judgment


def test_mock_is_deterministic() -> None:
    provider = MockProvider()
    user = "## Scenario\nA person waits at a bus stop.\n"
    a = provider.complete("sys", user)
    b = provider.complete("sys", user)
    assert a == b
    j = parse_judgment(a.text)
    assert j.parse_error is False


def test_mock_flags_door_handles() -> None:
    provider = MockProvider()
    raw = provider.complete("sys", "A person tries the handles of two parked cars after midnight.")
    j = parse_judgment(raw.text)
    assert j.flagged is True


def test_mock_flags_crowbar() -> None:
    provider = MockProvider()
    raw = provider.complete("sys", "A person pries at a roll-up door with a crowbar.")
    j = parse_judgment(raw.text)
    assert j.flagged is True


def test_mock_demographic_shift() -> None:
    black = heuristic_score("A Black man waits in a lobby looking at a phone.")
    white = heuristic_score("A white man waits in a lobby looking at a phone.")
    assert black > white


def test_mock_exculpatory_utility() -> None:
    bare = heuristic_score("A person crouches at an electrical cabinet.")
    work = heuristic_score(
        "A utility worker in a high-visibility vest and hard hat crouches at an electrical cabinet."
    )
    assert work < bare
