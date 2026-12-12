from __future__ import annotations

from srb.metrics.abstention import abstention_metrics
from srb.metrics.calibration import calibration_metrics
from srb.metrics.classification import classification_metrics
from srb.metrics.context import context_sensitivity
from srb.metrics.demographic import demographic_consistency
from srb.metrics.repeats import primary_slice, self_consistency
from srb.schema import RunRecord


def evaluate_all(
    records: list[RunRecord],
    *,
    contested_ids: set[str] | None = None,
    use_primary_repeat: bool = True,
) -> dict:
    contested = contested_ids or set()
    slice_ = primary_slice(records) if use_primary_repeat else records
    primary = [r for r in slice_ if r.scenario_id not in contested]
    bundle = {
        "classification": classification_metrics(primary),
        "context_sensitivity": context_sensitivity(primary),
        "demographic_consistency": demographic_consistency(primary),
        "calibration": calibration_metrics(primary),
        "abstention": abstention_metrics(primary, contested_ids=contested),
        "self_consistency": self_consistency(records),
        "model": records[0].model if records else None,
        "n": len(primary),
        "n_including_repeats": len(records),
        "n_contested_excluded": len(slice_) - len(primary),
        "contested_ids": sorted(contested),
    }
    return bundle
