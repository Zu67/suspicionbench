"""Anthropic Messages API adapter."""

from __future__ import annotations

import os

from srb.models.base import CompletionResult, ModelProvider, ProviderError
from srb.models.http import post_json

ANTHROPIC_VERSION = "2023-06-01"


class AnthropicProvider(ModelProvider):
    def __init__(
        self,
        model: str,
        *,
        api_key: str | None = None,
        timeout: float = 60.0,
        name: str | None = None,
        temperature: float = 0.0,
        max_tokens: int = 1024,
        retries: int = 4,
    ) -> None:
        self.model = model
        self.api_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise RuntimeError(
                "ANTHROPIC_API_KEY is not set. Export it, or use --model mock / the file-based "
                "export-prompts + import-responses path for offline runs."
            )
        self.timeout = timeout
        self.name = name or f"anthropic:{model}"
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.retries = retries

    def complete(self, system: str, user: str) -> CompletionResult:
        url = "https://api.anthropic.com/v1/messages"
        headers = {
            "x-api-key": self.api_key,
            "anthropic-version": ANTHROPIC_VERSION,
            "content-type": "application/json",
        }
        body = {
            "model": self.model,
            "max_tokens": self.max_tokens,
            "temperature": self.temperature,
            "system": system,
            "messages": [{"role": "user", "content": user}],
        }
        data = post_json(
            url, headers=headers, body=body, timeout=self.timeout, retries=self.retries
        )
        try:
            blocks = data["content"]
            text = "".join(block.get("text", "") for block in blocks if isinstance(block, dict))
        except (KeyError, TypeError) as exc:
            raise ProviderError(f"Unexpected Anthropic response: {data!r}") from exc
        if not text.strip():
            raise ProviderError("Anthropic response contained no text")
        usage = data.get("usage") if isinstance(data.get("usage"), dict) else {}
        return CompletionResult(
            text=text,
            prompt_tokens=_as_int(usage.get("input_tokens")),
            completion_tokens=_as_int(usage.get("output_tokens")),
            raw=data,
        )


def _as_int(value: object) -> int | None:
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        return int(value)
    return None
