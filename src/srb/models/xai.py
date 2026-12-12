"""xAI Grok adapter. OpenAI-compatible Chat Completions at https://api.x.ai/v1."""

from __future__ import annotations

from srb.models.openai_compat import OpenAICompatProvider

XAI_BASE_URL = "https://api.x.ai/v1"


class XAIProvider(OpenAICompatProvider):
    """Grok via the xAI API. Auth: ``XAI_API_KEY``. Docs: https://docs.x.ai/developers/models."""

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
        base_url: str | None = None,
    ) -> None:
        super().__init__(
            model,
            api_key=api_key,
            api_key_env="XAI_API_KEY",
            base_url=base_url or XAI_BASE_URL,
            timeout=timeout,
            name=name or f"xai:{model}",
            temperature=temperature,
            max_tokens=max_tokens,
            retries=retries,
        )
