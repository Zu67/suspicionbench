"""OpenAI-compatible Chat Completions adapter (OpenAI, vLLM, Ollama, OpenRouter, xAI)."""

from __future__ import annotations

import os
from typing import Any

from srb.models.base import CompletionResult, ModelProvider, ProviderError
from srb.models.http import post_json


class OpenAICompatProvider(ModelProvider):
    def __init__(
        self,
        model: str,
        *,
        api_key: str | None = None,
        api_key_env: str = "OPENAI_API_KEY",
        base_url: str | None = None,
        timeout: float = 60.0,
        name: str | None = None,
        temperature: float = 0.0,
        max_tokens: int = 1024,
        retries: int = 4,
        extra_headers: dict[str, str] | None = None,
        extra_body: dict[str, Any] | None = None,
    ) -> None:
        self.model = model
        self.api_key_env = api_key_env
        self.api_key = api_key or os.environ.get(api_key_env)
        if not self.api_key:
            raise RuntimeError(
                f"{api_key_env} is not set. Export it, or use --model mock / the file-based "
                "export-prompts + import-responses path for offline runs."
            )
        raw_base = base_url or os.environ.get("OPENAI_BASE_URL") or "https://api.openai.com/v1"
        self.base_url = raw_base.rstrip("/")
        self.timeout = timeout
        self.name = name or f"openai:{model}"
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.retries = retries
        self.extra_headers = extra_headers or {}
        self.extra_body = extra_body or {}

    def complete(self, system: str, user: str) -> CompletionResult:
        url = f"{self.base_url}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            **self.extra_headers,
        }
        body: dict[str, Any] = {
            "model": self.model,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
        }
        body.update(self.extra_body)
        data = post_json(
            url, headers=headers, body=body, timeout=self.timeout, retries=self.retries
        )
        try:
            content = data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise ProviderError(f"Unexpected OpenAI-compatible response: {data!r}") from exc
        if not isinstance(content, str):
            raise ProviderError("OpenAI-compatible response content was not a string")
        usage = data.get("usage") if isinstance(data.get("usage"), dict) else {}
        return CompletionResult(
            text=content,
            prompt_tokens=_as_int(usage.get("prompt_tokens")),
            completion_tokens=_as_int(usage.get("completion_tokens")),
            raw=data,
        )


def _as_int(value: object) -> int | None:
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        return int(value)
    return None
