"""Load a local ``.env`` file if present. Keys are never logged."""

from __future__ import annotations

import os
from pathlib import Path


def load_dotenv(path: Path | str | None = None) -> Path | None:
    """Set os.environ from KEY=VALUE lines. Existing env vars win (not overwritten)."""
    candidate = Path(path) if path else Path(".env")
    if not candidate.is_file():
        return None
    for raw in candidate.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip("'").strip('"')
        if key and key not in os.environ:
            os.environ[key] = value
    return candidate
