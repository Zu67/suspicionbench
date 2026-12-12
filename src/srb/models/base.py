"""Provider interface for text-in, text-out judges."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class CompletionResult:
    """Assistant text plus optional usage, used for cost tracking and caching."""

    text: str
    prompt_tokens: int | None = None
    completion_tokens: int | None = None
    raw: dict = field(default_factory=dict)


class ProviderError(RuntimeError):
    """Raised by adapters. ``retryable`` marks rate limits and transient HTTP failures."""

    def __init__(self, message: str, *, retryable: bool = False, status: int | None = None) -> None:
        super().__init__(message)
        self.retryable = retryable
        self.status = status


class ModelProvider(ABC):
    """Minimal chat completion interface used by the runner."""

    name: str

    @abstractmethod
    def complete(self, system: str, user: str) -> CompletionResult:
        """Return the assistant completion for a system+user prompt pair."""

    def close(self) -> None:
        return None
