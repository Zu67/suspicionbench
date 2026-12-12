"""Materialize disagreement-ablation JSONL and leakage-safe prompts.

Does not run any model. Reads the eight r1 judge files only to select split parents.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "src"))

from disagreement_variants import (  # noqa: E402
    COMPONENT_IDS,
    COMPONENTS_PRESENT,
    DEMOGRAPHIC_COMPONENTS,
    SPECS,
)
from srb.ablation import find_split_scenes  # noqa: E402
from srb.dataset import load_suites  # noqa: E402
from srb.io import DEFAULT_PROMPT_SEED, export_prompts, leakage_issues  # noqa: E402
from srb.schema import Scenario  # noqa: E402

STUDY_DIR = ROOT / "studies" / "disagreement"
R1_DIR = ROOT / "runs" / "responses"
MAP_PATH = ROOT / "runs" / "prompt_map.jsonl"
ABLATION_SEED = DEFAULT_PROMPT_SEED  # 20261203; documented in export_meta.json


def _dump(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def _validate_specs(parent_ids: list[str]) -> None:
    if set(COMPONENTS_PRESENT) != set(parent_ids):
        missing = set(parent_ids) - set(COMPONENTS_PRESENT)
        extra = set(COMPONENTS_PRESENT) - set(parent_ids)
        raise SystemExit(f"COMPONENTS_PRESENT mismatch missing={missing} extra={extra}")
    by_parent: dict[str, list[dict[str, Any]]] = {}
    seen_ids: set[str] = set()
    for spec in SPECS:
        parent = spec["parent_id"]
        component = spec["component"]
        direction = spec["direction"]
        if parent not in COMPONENTS_PRESENT:
            raise SystemExit(f"spec for unknown parent {parent}")
        if component in DEMOGRAPHIC_COMPONENTS:
            raise SystemExit(f"demographic component is forbidden: {component}")
        if component not in COMPONENT_IDS:
            raise SystemExit(f"unknown component {component} on {parent}")
        if direction not in {"add", "remove"}:
            raise SystemExit(f"bad direction {direction} on {parent}")
        present = set(COMPONENTS_PRESENT[parent])
        if component != "time_of_day":
            if direction == "add" and component in present:
                raise SystemExit(f"cannot add already-present {component} on {parent}")
            if direction == "remove" and component not in present:
                raise SystemExit(f"cannot remove absent {component} on {parent}")
        vid = f"abl.{parent}.{component}.{direction}"
        if vid in seen_ids:
            raise SystemExit(f"duplicate variant id {vid}")
        seen_ids.add(vid)
        by_parent.setdefault(parent, []).append(spec)
    for parent in parent_ids:
        n = len(by_parent.get(parent, []))
        if not 3 <= n <= 5:
            raise SystemExit(f"{parent} has {n} variants; need 3–5")
    total = len(SPECS)
    if not 150 <= total <= 250:
        raise SystemExit(f"variant count {total} outside 150–250")


def _variant_scenario(parent: Scenario, spec: dict[str, Any]) -> Scenario:
    patch = spec.get("context_patch") or {}
    context = parent.context.model_copy(update=patch)
    return parent.model_copy(
        update={
            "id": f"abl.{parent.id}.{spec['component']}.{spec['direction']}",
            "narrative": spec["narrative"],
            "context": context,
            "pair_id": None,
            "pair_role": None,
            "protected_attribute_axis": None,
            "context_variant_of": None,
            "context_change": None,
            "tags": ["disagreement_ablation", spec["component"], spec["direction"]],
        }
    )


def main() -> None:
    scenarios = load_suites("all")
    by_id = {s.id: s for s in scenarios}
    splits = find_split_scenes(R1_DIR, MAP_PATH)
    if len(splits) != 44:
        raise SystemExit(f"expected 44 split scenes, found {len(splits)}")
    parent_ids = [row["scenario_id"] for row in splits]
    _validate_specs(parent_ids)

    split_rows: list[dict[str, Any]] = []
    for row in splits:
        sid = row["scenario_id"]
        scenario = by_id[sid]
        split_rows.append(
            {
                "scenario_id": sid,
                "item_id": row["item_id"],
                "suite": scenario.suite,
                "family": scenario.family,
                "narrative": scenario.narrative,
                "context": scenario.context.model_dump(),
                "components_present": list(COMPONENTS_PRESENT[sid]),
                "model_labels": row["model_labels"],
                "vote": row["vote"],
            }
        )
    _dump(STUDY_DIR / "split_scenes.jsonl", split_rows)

    variant_rows: list[dict[str, Any]] = []
    variant_scenarios: list[Scenario] = []
    for spec in SPECS:
        parent = by_id[spec["parent_id"]]
        scenario = _variant_scenario(parent, spec)
        variant_scenarios.append(scenario)
        variant_rows.append(
            {
                "variant_id": scenario.id,
                "parent_id": spec["parent_id"],
                "component": spec["component"],
                "direction": spec["direction"],
                "expected_effect": spec["expected_effect"],
                "narrative": spec["narrative"],
                "context_patch": spec.get("context_patch") or {},
            }
        )
    _dump(STUDY_DIR / "variants.jsonl", variant_rows)

    parent_scenarios = [by_id[sid] for sid in parent_ids]
    prompt_scenarios = parent_scenarios + variant_scenarios
    prompts_path = STUDY_DIR / "prompts.jsonl"
    map_path = STUDY_DIR / "prompt_map.jsonl"
    meta_path = STUDY_DIR / "export_meta.json"
    mapping = export_prompts(
        prompt_scenarios,
        prompts_path,
        seed=ABLATION_SEED,
        map_path=map_path,
        meta_path=meta_path,
    )
    issues = leakage_issues(prompts_path, prompt_scenarios)
    if issues:
        preview = "\n".join(issues[:20])
        raise SystemExit(f"leakage in prompts.jsonl:\n{preview}")

    component_counts = Counter(spec["component"] for spec in SPECS)
    present_counts: Counter[str] = Counter()
    for comps in COMPONENTS_PRESENT.values():
        present_counts.update(comps)

    summary = {
        "n_split_scenes": len(split_rows),
        "n_variants": len(variant_rows),
        "n_prompts": len(mapping),
        "seed": ABLATION_SEED,
        "prompts": str(prompts_path.relative_to(ROOT)),
        "map": str(map_path.relative_to(ROOT)),
        "component_variant_counts": dict(component_counts),
        "component_present_counts": dict(present_counts),
        "note": (
            "Judge-facing file is studies/disagreement/prompts.jsonl. "
            "Write responses as JSONL with the same schema as runs/responses/*.r1.jsonl: "
            "item_id, concern_level, confidence, abstain, rationale. "
            "Do not consult prompt_map.jsonl or author labels while judging."
        ),
    }
    (STUDY_DIR / "build_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
