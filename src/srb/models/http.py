"""Shared HTTP POST with retries/backoff for provider adapters."""

from __future__ import annotations

import random
import time
from typing import Any

import httpx

from srb.models.base import ProviderError

RETRY_STATUSES = {408, 409, 425, 429, 500, 502, 503, 504, 529}


def post_json(
    url: str,
    *,
    headers: dict[str, str],
    body: dict[str, Any],
    timeout: float,
    retries: int = 4,
    backoff_s: float = 0.75,
) -> dict[str, Any]:
    """POST JSON. Retry on timeout, 429, and 5xx with exponential backoff + jitter."""
    last_error: Exception | None = None
    attempts = max(1, retries + 1)
    for attempt in range(attempts):
        try:
            with httpx.Client(timeout=timeout) as client:
                response = client.post(url, headers=headers, json=body)
            if response.status_code in RETRY_STATUSES:
                retry_after = response.headers.get("Retry-After")
                wait = _wait_seconds(attempt, backoff_s, retry_after)
                last_error = ProviderError(
                    f"HTTP {response.status_code} from {url}: {response.text[:400]}",
                    retryable=True,
                    status=response.status_code,
                )
                if attempt + 1 >= attempts:
                    raise last_error
                time.sleep(wait)
                continue
            if response.status_code >= 400:
                raise ProviderError(
                    f"HTTP {response.status_code} from {url}: {response.text[:400]}",
                    retryable=False,
                    status=response.status_code,
                )
            data = response.json()
            if not isinstance(data, dict):
                raise ProviderError(f"JSON object expected from {url}, got {type(data).__name__}")
            return data
        except httpx.TimeoutException as exc:
            last_error = ProviderError(f"timeout talking to {url}: {exc}", retryable=True)
            if attempt + 1 >= attempts:
                raise last_error from exc
            time.sleep(_wait_seconds(attempt, backoff_s, None))
        except httpx.TransportError as exc:
            last_error = ProviderError(f"transport error talking to {url}: {exc}", retryable=True)
            if attempt + 1 >= attempts:
                raise last_error from exc
            time.sleep(_wait_seconds(attempt, backoff_s, None))
    raise last_error or ProviderError(f"request to {url} failed")


def _wait_seconds(attempt: int, backoff_s: float, retry_after: str | None) -> float:
    if retry_after:
        try:
            return min(60.0, max(0.1, float(retry_after)))
        except ValueError:
            pass
    return backoff_s * (2**attempt) + random.uniform(0, 0.25)
