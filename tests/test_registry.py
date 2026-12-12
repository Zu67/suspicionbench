from __future__ import annotations

import pytest

from srb.models.mock import MockProvider
from srb.models.registry import load_provider


def test_load_mock() -> None:
    provider = load_provider("mock")
    assert isinstance(provider, MockProvider)
    assert provider.name == "mock"


def test_unknown_spec() -> None:
    with pytest.raises(ValueError, match="Unknown"):
        load_provider("nosuch:model")


def test_openai_requires_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match="OPENAI_API_KEY"):
        load_provider("openai:gpt-4o-mini")


def test_anthropic_requires_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match="ANTHROPIC_API_KEY"):
        load_provider("anthropic:claude-sonnet-4-5-20250929")


def test_xai_requires_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("XAI_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match="XAI_API_KEY"):
        load_provider("xai:grok-4.7")
