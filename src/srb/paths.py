"""Resolve bundled data and default output locations."""

from __future__ import annotations

import os
from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent
BUNDLED_DATA_DIR = PACKAGE_DIR / "data"
BUNDLED_SUITES_DIR = BUNDLED_DATA_DIR / "suites"


def suites_dir(override: Path | str | None = None) -> Path:
    if override is not None:
        return Path(override)
    env = os.environ.get("SRB_DATA_DIR")
    if env:
        return Path(env)
    return BUNDLED_SUITES_DIR
