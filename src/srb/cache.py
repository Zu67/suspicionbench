"""SQLite response cache so live and imported reruns are cheap and resumable."""

from __future__ import annotations

import hashlib
import json
import sqlite3
from pathlib import Path
from typing import Any

from srb.models.base import CompletionResult

DEFAULT_CACHE_PATH = Path("runs/cache/responses.sqlite")


def cache_key(
    *,
    model: str,
    system: str,
    user: str,
    temperature: float,
    max_tokens: int,
) -> str:
    payload = json.dumps(
        {
            "model": model,
            "system": system,
            "user": user,
            "temperature": temperature,
            "max_tokens": max_tokens,
        },
        sort_keys=True,
        ensure_ascii=False,
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


class ResponseCache:
    def __init__(self, path: Path | str | None = None) -> None:
        self.path = Path(path) if path else DEFAULT_CACHE_PATH
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(self.path)
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS completions (
                cache_key TEXT PRIMARY KEY,
                text TEXT NOT NULL,
                prompt_tokens INTEGER,
                completion_tokens INTEGER,
                raw_json TEXT
            )
            """
        )
        self._conn.commit()

    def get(self, key: str) -> CompletionResult | None:
        row = self._conn.execute(
            "SELECT text, prompt_tokens, completion_tokens, raw_json FROM completions WHERE cache_key = ?",
            (key,),
        ).fetchone()
        if row is None:
            return None
        text, prompt_tokens, completion_tokens, raw_json = row
        raw: dict[str, Any] = json.loads(raw_json) if raw_json else {}
        return CompletionResult(
            text=text,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            raw=raw,
        )

    def put(self, key: str, result: CompletionResult) -> None:
        self._conn.execute(
            """
            INSERT OR REPLACE INTO completions
                (cache_key, text, prompt_tokens, completion_tokens, raw_json)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                key,
                result.text,
                result.prompt_tokens,
                result.completion_tokens,
                json.dumps(result.raw, default=str),
            ),
        )
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()
