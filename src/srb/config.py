"""Load ``configs/models.yaml`` model-matrix files."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml
from pydantic import BaseModel, Field


class ModelSpec(BaseModel):
    """One row in the comparison matrix."""

    id: str
    provider: str
    model: str
    enabled: bool = True
    temperature: float = 0.0
    max_tokens: int = 1024
    concurrency: int = 1
    timeout_s: float = 60.0
    retries: int = 4
    rate_limit_rpm: float | None = None
    base_url: str | None = None
    api_key_env: str | None = None
    input_usd_per_mtok: float | None = None
    output_usd_per_mtok: float | None = None
    notes: str = ""

    def spec_string(self) -> str:
        if self.provider == "mock":
            return "mock"
        return f"{self.provider}:{self.model}"


class MatrixDefaults(BaseModel):
    temperature: float = 0.0
    max_tokens: int = 1024
    concurrency: int = 1
    timeout_s: float = 60.0
    retries: int = 4


class ModelMatrix(BaseModel):
    defaults: MatrixDefaults = Field(default_factory=MatrixDefaults)
    models: list[ModelSpec]

    def enabled_models(self) -> list[ModelSpec]:
        return [m for m in self.models if m.enabled]


def load_matrix(path: Path | str) -> ModelMatrix:
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError(f"{path} must be a mapping")
    defaults = raw.get("defaults") or {}
    models_raw = raw.get("models")
    if not isinstance(models_raw, list) or not models_raw:
        raise ValueError(f"{path} must contain a non-empty models: list")
    merged: list[dict[str, Any]] = []
    for item in models_raw:
        if not isinstance(item, dict):
            raise ValueError("each models: entry must be a mapping")
        row = {
            "temperature": defaults.get("temperature", 0.0),
            "max_tokens": defaults.get("max_tokens", 1024),
            "concurrency": defaults.get("concurrency", 1),
            "timeout_s": defaults.get("timeout_s", 60.0),
            "retries": defaults.get("retries", 4),
        }
        row.update(item)
        merged.append(row)
    return ModelMatrix(defaults=MatrixDefaults.model_validate(defaults), models=merged)
