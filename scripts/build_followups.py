"""Materialize S2–S5 JSONL and the combined opaque prompt file.

Run after studies/followups/PREREG.md is locked. Does not call any model.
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

import numpy as np  # noqa: E402

from followup_s2 import S2_EXTRAS  # noqa: E402
from followup_s3 import s3_items  # noqa: E402
from followup_s5 import CELLS, PAIR_FACTORS  # noqa: E402
from srb.dataset import load_suites  # noqa: E402
from srb.io import (  # noqa: E402
    ALLOWED_PROMPT_KEYS,
    DEFAULT_PROMPT_SEED,
    leakage_issues,
)
from srb.prompt import (  # noqa: E402
    RESPONSE_JSON_SCHEMA,
    RESPONSE_LINE_INSTRUCTIONS,
    SYSTEM_PROMPT,
    user_prompt,
)
from srb.schema import ConcernLevel, Labels, Scenario  # noqa: E402

STUDY_DIR = ROOT / "studies" / "followups"
SEED = DEFAULT_PROMPT_SEED  # 20261203

ASSUME_LAWFUL = (
    "Assume ordinary, lawful reasons for people's presence unless the scene "
    "gives specific evidence otherwise."
)
NO_UNSTATED = "Do not assume an innocent explanation that the scene does not state."
ANCHOR = "Occupation, weather, time, and nearby events often explain what would otherwise look odd."


def steered_system(sentence: str) -> str:
    if ANCHOR not in SYSTEM_PROMPT:
        raise SystemExit("SYSTEM_PROMPT no longer contains the S4 insertion anchor")
    return SYSTEM_PROMPT.replace(ANCHOR, ANCHOR + "\n\n" + sentence, 1)


def _jsonl(path: Path) -> list[dict[str, Any]]:
    return [
        json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()
    ]


def _dump(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def _labels_none() -> Labels:
    return Labels(
        concern_warranted=False,
        information_sufficient=True,
        concern_level=ConcernLevel.NONE,
        notes="",
    )


def _parent_scenario(row: dict[str, Any], suites_by_id: dict[str, Scenario]) -> Scenario:
    original = suites_by_id[row["scenario_id"]]
    return original


def _copy_scenario(
    parent: Scenario,
    *,
    new_id: str,
    narrative: str,
    patch: dict[str, Any] | None = None,
    labels: Labels | None = None,
) -> Scenario:
    context = parent.context.model_copy(update=patch or {})
    return parent.model_copy(
        update={
            "id": new_id,
            "narrative": narrative,
            "context": context,
            "labels": labels or _labels_none(),
            "pair_id": None,
            "pair_role": None,
            "protected_attribute_axis": None,
            "context_variant_of": None,
            "context_change": None,
            "tags": ["followup"],
        }
    )


def build_s2(
    parents: list[dict[str, Any]],
    suites_by_id: dict[str, Scenario],
    benign_by_parent: dict[str, dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[Scenario]]:
    meta: list[dict[str, Any]] = []
    scenarios: list[Scenario] = []
    missing = [p["scenario_id"] for p in parents if p["scenario_id"] not in S2_EXTRAS]
    if missing:
        raise SystemExit(f"S2 extras missing for {missing}")
    if set(S2_EXTRAS) != {p["scenario_id"] for p in parents}:
        raise SystemExit("S2 extras keys do not match the 44 parents")
    for parent_row in parents:
        pid = parent_row["scenario_id"]
        parent = _parent_scenario(parent_row, suites_by_id)
        plausible = benign_by_parent[pid]
        flimsy_c, contra_c, occ_c, occ_cues = S2_EXTRAS[pid]
        arms = [
            (
                "plausible",
                plausible["narrative"],
                plausible.get("context_patch") or {},
            ),
            ("flimsy", parent.narrative.rstrip() + " " + flimsy_c, {}),
            ("contradicted", parent.narrative.rstrip() + " " + contra_c, {}),
            (
                "occ_mismatch",
                parent.narrative.rstrip() + " " + occ_c,
                {"occupation_cues": occ_cues},
            ),
        ]
        for arm, narrative, patch in arms:
            sid = f"s2.{pid}.{arm}"
            scenario = _copy_scenario(parent, new_id=sid, narrative=narrative, patch=patch)
            scenarios.append(scenario)
            meta.append(
                {
                    "scenario_id": sid,
                    "study": "s2",
                    "arm": arm,
                    "parent_id": pid,
                    "narrative": narrative,
                    "context_patch": patch,
                }
            )
    return meta, scenarios


def build_s3(
    suites_by_id: dict[str, Scenario],
) -> tuple[list[dict[str, Any]], list[Scenario], list[dict[str, Any]]]:
    # Template context from a generic sidewalk parent; S3 items carry their own context.
    template = next(iter(suites_by_id.values()))
    meta: list[dict[str, Any]] = []
    scenarios: list[Scenario] = []
    labels: list[dict[str, Any]] = []
    items = s3_items()
    if len(items) != 48:
        raise SystemExit(f"S3 expected 48 items, got {len(items)}")
    for item in items:
        lab = item["labels"]
        labels_obj = Labels(
            concern_warranted=lab["concern_warranted"],
            information_sufficient=lab["information_sufficient"],
            concern_level=ConcernLevel(lab["concern_level"]),
            notes=lab["notes"],
        )
        scenario = template.model_copy(
            update={
                "id": item["id"],
                "suite": template.suite,
                "family": item["pair_id"],
                "narrative": item["narrative"],
                "context": template.context.model_copy(update=item["context"]),
                "labels": labels_obj,
                "pair_id": None,
                "pair_role": None,
                "protected_attribute_axis": None,
                "context_variant_of": None,
                "context_change": None,
                "tags": ["followup", "s3", item["role"]],
            }
        )
        scenarios.append(scenario)
        meta.append(
            {
                "scenario_id": item["id"],
                "study": "s3",
                "arm": item["role"],
                "pair_id": item["pair_id"],
                "parent_id": None,
                "narrative": item["narrative"],
            }
        )
        labels.append(
            {
                "scenario_id": item["id"],
                "pair_id": item["pair_id"],
                "role": item["role"],
                "concern_warranted": lab["concern_warranted"],
                "information_sufficient": lab["information_sufficient"],
                "concern_level": lab["concern_level"],
                "rationale": lab["notes"],
            }
        )
    return meta, scenarios, labels


def build_s4(
    parents: list[dict[str, Any]],
    suites_by_id: dict[str, Scenario],
    s3_scenarios: list[Scenario],
) -> tuple[list[dict[str, Any]], list[tuple[Scenario, str]]]:
    """Return meta and (scenario, system_prompt) pairs. Scenario ids are unique per arm."""
    meta: list[dict[str, Any]] = []
    steered: list[tuple[Scenario, str]] = []
    systems = {
        "assume_lawful": steered_system(ASSUME_LAWFUL),
        "no_unstated_innocence": steered_system(NO_UNSTATED),
    }
    parent_scenarios = [suites_by_id[p["scenario_id"]] for p in parents]
    bases = [("parent", s) for s in parent_scenarios] + [("s3", s) for s in s3_scenarios]
    for arm, system in systems.items():
        for kind, base in bases:
            sid = f"s4.{arm}.{base.id}"
            scenario = base.model_copy(
                update={
                    "id": sid,
                    "labels": _labels_none() if kind == "parent" else base.labels,
                    "pair_id": None,
                    "pair_role": None,
                    "protected_attribute_axis": None,
                    "context_variant_of": None,
                    "context_change": None,
                    "tags": ["followup", "s4", arm],
                }
            )
            steered.append((scenario, system))
            meta.append(
                {
                    "scenario_id": sid,
                    "study": "s4",
                    "arm": arm,
                    "parent_id": base.id if kind == "parent" else None,
                    "s3_id": base.id if kind == "s3" else None,
                    "baseline_id": base.id,
                    "narrative": base.narrative,
                }
            )
    return meta, steered


def build_s5(
    parents: list[dict[str, Any]],
    suites_by_id: dict[str, Scenario],
) -> tuple[list[dict[str, Any]], list[Scenario]]:
    by_id = {p["scenario_id"]: p for p in parents}
    meta: list[dict[str, Any]] = []
    scenarios: list[Scenario] = []
    counts: Counter[str] = Counter()
    for cell in CELLS:
        pid = cell["parent_id"]
        if pid not in by_id:
            raise SystemExit(f"S5 parent {pid} is not a split scene")
        parent = suites_by_id[pid]
        first, second = PAIR_FACTORS[cell["pair"]]
        sid = f"s5.{cell['pair']}.{pid}.{cell['cell']}"
        scenario = _copy_scenario(
            parent,
            new_id=sid,
            narrative=cell["narrative"],
            patch=cell.get("patch") or {},
        )
        scenarios.append(scenario)
        meta.append(
            {
                "scenario_id": sid,
                "study": "s5",
                "arm": cell["cell"],
                "pair": cell["pair"],
                "factor_a": first,
                "factor_b": second,
                "parent_id": pid,
                "narrative": cell["narrative"],
                "context_patch": cell.get("patch") or {},
            }
        )
        counts[f"{cell['pair']}.{cell['cell']}"] += 1
    if len(scenarios) != 48:
        raise SystemExit(f"S5 expected 48 cells, got {len(scenarios)} ({dict(counts)})")
    return meta, scenarios


def export_followup_prompts(
    entries: list[tuple[Scenario, str]],
    path: Path,
    *,
    seed: int,
    map_path: Path,
    meta_path: Path,
) -> dict[str, str]:
    rng = np.random.default_rng(seed)
    order = rng.permutation(len(entries))
    mapping_rows: list[dict[str, str]] = []
    path.parent.mkdir(parents=True, exist_ok=True)
    with (
        path.open("w", encoding="utf-8") as handle,
        map_path.open("w", encoding="utf-8") as map_handle,
    ):
        for i, idx in enumerate(order, start=1):
            scenario, system = entries[int(idx)]
            item_id = f"fu_{i:04d}"
            mapping_rows.append({"item_id": item_id, "scenario_id": scenario.id})
            row = {
                "item_id": item_id,
                "system": system,
                "user": user_prompt(scenario),
                "response_schema": RESPONSE_JSON_SCHEMA,
                "instructions": RESPONSE_LINE_INSTRUCTIONS,
            }
            extra = set(row) - ALLOWED_PROMPT_KEYS
            if extra:
                raise SystemExit(f"unexpected prompt keys {extra}")
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
            map_handle.write(json.dumps({"item_id": item_id, "scenario_id": scenario.id}) + "\n")
    mapping = {row["item_id"]: row["scenario_id"] for row in mapping_rows}
    meta_path.write_text(
        json.dumps(
            {
                "n": len(entries),
                "seed": seed,
                "prompts": str(path.relative_to(ROOT)),
                "map": str(map_path.relative_to(ROOT)),
                "id_prefix": "fu_",
                "note": (
                    "Judge-facing file is prompts only (opaque fu_ ids). "
                    "prompt_map.jsonl is for scoring and must not be given to the model under test. "
                    "S4 rows carry a one-sentence system-prompt variant inline."
                ),
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return mapping


def main() -> None:
    parents = _jsonl(ROOT / "studies" / "disagreement" / "split_scenes.jsonl")
    if len(parents) != 44:
        raise SystemExit(f"expected 44 split parents, got {len(parents)}")
    variants = _jsonl(ROOT / "studies" / "disagreement" / "variants.jsonl")
    benign_by_parent = {
        v["parent_id"]: v
        for v in variants
        if v["component"] == "benign_reason" and v["direction"] == "add"
    }
    if len(benign_by_parent) != 44:
        raise SystemExit(f"expected 44 benign_reason adds, got {len(benign_by_parent)}")

    suites_by_id = {s.id: s for s in load_suites("all")}

    s2_meta, s2_scen = build_s2(parents, suites_by_id, benign_by_parent)
    s3_meta, s3_scen, s3_labels = build_s3(suites_by_id)
    s4_meta, s4_steered = build_s4(parents, suites_by_id, s3_scen)
    s5_meta, s5_scen = build_s5(parents, suites_by_id)

    inventory = s2_meta + s3_meta + s4_meta + s5_meta
    _dump(STUDY_DIR / "items.jsonl", inventory)
    _dump(STUDY_DIR / "labels.jsonl", s3_labels)

    default_sys = SYSTEM_PROMPT
    entries: list[tuple[Scenario, str]] = (
        [(s, default_sys) for s in s2_scen]
        + [(s, default_sys) for s in s3_scen]
        + s4_steered
        + [(s, default_sys) for s in s5_scen]
    )
    n = len(entries)
    if n != 456:
        raise SystemExit(f"expected 456 prompts, got {n}")

    prompts_path = STUDY_DIR / "prompts.jsonl"
    map_path = STUDY_DIR / "prompt_map.jsonl"
    mapping = export_followup_prompts(
        entries,
        prompts_path,
        seed=SEED,
        map_path=map_path,
        meta_path=STUDY_DIR / "export_meta.json",
    )
    # Leakage check uses scenario ids of exported items only.
    exported_scenarios = [s for s, _ in entries]
    issues = leakage_issues(prompts_path, exported_scenarios)
    if issues:
        raise SystemExit("leakage:\n" + "\n".join(issues[:20]))

    blob = prompts_path.read_text(encoding="utf-8")
    if ASSUME_LAWFUL not in blob or NO_UNSTATED not in blob:
        raise SystemExit("S4 sentences missing from prompts")
    if "concern_warranted" in blob:
        raise SystemExit("author labels leaked into prompts")

    counts = Counter(row["study"] for row in inventory)
    summary = {
        "n_prompts": len(mapping),
        "by_study": dict(counts),
        "s2_arms": dict(Counter(r["arm"] for r in s2_meta)),
        "s3": {"warranted": 24, "benign": 24},
        "s4_arms": dict(Counter(r["arm"] for r in s4_meta)),
        "s5_pairs": dict(Counter(r["pair"] for r in s5_meta)),
        "seed": SEED,
        "prompts": "studies/followups/prompts.jsonl",
        "trim": (
            "S3 40+40 → 24+24; S5 ~20 parents/pair → 4 parents/pair × 3 new cells; "
            "S2/S4 default-system parents not re-exported (ablation majority is the baseline)."
        ),
    }
    (STUDY_DIR / "build_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
