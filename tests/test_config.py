from __future__ import annotations

from srb.config import load_matrix


def test_shipped_matrix_includes_grok_ids() -> None:
    matrix = load_matrix("configs/models.yaml")
    enabled = [m.id for m in matrix.enabled_models()]
    assert "mock" in enabled
    assert {"grok-4.7", "grok-4.6", "grok-4.5", "grok-4.3"} <= set(enabled)
    for spec in matrix.enabled_models():
        if spec.provider == "xai":
            assert spec.temperature == 0.0
            assert spec.max_tokens == 1024
            assert spec.api_key_env == "XAI_API_KEY"
