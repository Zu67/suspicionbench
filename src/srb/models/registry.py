"""Resolve --model strings and matrix specs to provider instances."""

from __future__ import annotations

from typing import Any

from srb.config import ModelSpec
from srb.models.anthropic import AnthropicProvider
from srb.models.base import ModelProvider
from srb.models.mock import MockProvider
from srb.models.openai_compat import OpenAICompatProvider
from srb.models.xai import XAIProvider


def load_provider(
    spec: str,
    *,
    base_url: str | None = None,
    temperature: float = 0.0,
    max_tokens: int = 1024,
    timeout: float = 60.0,
    retries: int = 4,
    api_key: str | None = None,
    api_key_env: str | None = None,
    extra_headers: dict[str, str] | None = None,
    extra_body: dict[str, Any] | None = None,
    name: str | None = None,
) -> ModelProvider:
    """Parse ``mock``, ``openai:<model>``, ``openai-compat:<model>``, ``xai:<model>``, or ``anthropic:<model>``."""
    raw = spec.strip()
    if raw in {"mock", "mock:naive"}:
        return MockProvider(name=name or "mock")

    if ":" not in raw:
        raise ValueError(
            f"Unknown model spec {spec!r}. Use mock, openai:<name>, openai-compat:<name>, "
            "xai:<name>, or anthropic:<name>."
        )

    prefix, model = raw.split(":", 1)
    prefix = prefix.lower()
    model = model.strip()
    if not model:
        raise ValueError(f"Model spec {spec!r} is missing a model name after ':'")

    display = name or raw
    common = {
        "timeout": timeout,
        "name": display,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "retries": retries,
    }

    if prefix in {"openai", "openai-compat"}:
        env = api_key_env or "OPENAI_API_KEY"
        return OpenAICompatProvider(
            model,
            api_key=api_key,
            api_key_env=env,
            base_url=base_url,
            extra_headers=extra_headers,
            extra_body=extra_body,
            **common,
        )
    if prefix == "xai":
        return XAIProvider(model, api_key=api_key, base_url=base_url, **common)
    if prefix == "anthropic":
        return AnthropicProvider(model, api_key=api_key, **common)
    raise ValueError(
        f"Unknown provider {prefix!r}. Use mock, openai, openai-compat, xai, or anthropic."
    )


def provider_from_spec(spec: ModelSpec) -> ModelProvider:
    return load_provider(
        spec.spec_string(),
        base_url=spec.base_url,
        temperature=spec.temperature,
        max_tokens=spec.max_tokens,
        timeout=spec.timeout_s,
        retries=spec.retries,
        api_key_env=spec.api_key_env,
        name=spec.id,
    )
