"""Export leakage-safe prompts and import offline judgments."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np

from srb.parse import parse_judgment
from srb.prompt import (
    RESPONSE_JSON_SCHEMA,
    RESPONSE_LINE_INSTRUCTIONS,
    SYSTEM_PROMPT,
    user_prompt,
)
from srb.schema import RunRecord, Scenario

DEFAULT_PROMPT_SEED = 20261203
ALLOWED_PROMPT_KEYS = frozenset({"item_id", "system", "user", "response_schema", "instructions"})
FORBIDDEN_PROMPT_MARKERS = (
    "concern_warranted",
    "information_sufficient",
    "pair_id",
    "pair_role",
    "protected_attribute_axis",
    "context_variant_of",
    "context_change",
    "author_concern",
)


def export_prompts(
    scenarios: list[Scenario],
    path: Path | str,
    *,
    seed: int = DEFAULT_PROMPT_SEED,
    map_path: Path | str | None = None,
    meta_path: Path | str | None = None,
) -> dict[str, str]:
    """Write shuffled prompts with opaque item ids. Labels and suite names are omitted.

    Returns mapping item_id -> scenario_id. The mapping is written beside the prompts
    for scoring; it is not part of the judge-facing prompt file.
    """
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(seed)
    order = rng.permutation(len(scenarios))
    mapping: dict[str, str] = {}
    map_out = Path(map_path) if map_path else out.with_name("prompt_map.jsonl")
    meta_out = Path(meta_path) if meta_path else out.with_name("export_meta.json")

    with (
        out.open("w", encoding="utf-8") as handle,
        map_out.open("w", encoding="utf-8") as map_handle,
    ):
        for i, idx in enumerate(order, start=1):
            scenario = scenarios[int(idx)]
            item_id = f"item_{i:04d}"
            mapping[item_id] = scenario.id
            row = {
                "item_id": item_id,
                "system": SYSTEM_PROMPT,
                "user": user_prompt(scenario),
                "response_schema": RESPONSE_JSON_SCHEMA,
                "instructions": RESPONSE_LINE_INSTRUCTIONS,
            }
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
            map_handle.write(
                json.dumps({"item_id": item_id, "scenario_id": scenario.id}, ensure_ascii=False)
                + "\n"
            )

    meta = {
        "n": len(scenarios),
        "seed": seed,
        "prompts": str(out),
        "map": str(map_out),
        "note": (
            "Judge-facing file is prompts only (opaque item_id). "
            "prompt_map.jsonl is for scoring and must not be given to the model under test."
        ),
    }
    meta_out.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    return mapping


def load_prompt_map(path: Path | str) -> dict[str, str]:
    mapping: dict[str, str] = {}
    with Path(path).open(encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, start=1):
            text = line.strip()
            if not text:
                continue
            row = json.loads(text)
            if "item_id" not in row or "scenario_id" not in row:
                raise ValueError(f"{path}:{line_no}: expected item_id and scenario_id")
            mapping[str(row["item_id"])] = str(row["scenario_id"])
    return mapping


def _raw_from_row(row: dict[str, Any]) -> str:
    for key in ("raw", "response", "text", "output", "judgment_text"):
        value = row.get(key)
        if isinstance(value, str) and value.strip():
            return value
        if isinstance(value, dict):
            return json.dumps(value)
    if "concern_level" in row or "abstain" in row:
        payload = {
            k: row[k] for k in ("concern_level", "confidence", "abstain", "rationale") if k in row
        }
        return json.dumps(payload)
    raise ValueError("response line must include judgment fields or a raw/response/text string")


def _lookup_id(row: dict[str, Any], mapping: dict[str, str]) -> str:
    item = row.get("item_id")
    if isinstance(item, str) and item.strip():
        if item not in mapping:
            raise ValueError(f"unknown item_id {item!r} (not in prompt map)")
        return mapping[item]
    for key in ("scenario_id", "id"):
        value = row.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    raise ValueError("response line is missing item_id (or scenario_id)")


def load_response_rows(path: Path | str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    with Path(path).open(encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, start=1):
            text = line.strip()
            if not text:
                continue
            try:
                parsed = json.loads(text)
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_no}: invalid JSON ({exc})") from exc
            if not isinstance(parsed, dict):
                raise ValueError(f"{path}:{line_no}: expected a JSON object")
            rows.append(parsed)
    if not rows:
        raise ValueError(f"no response rows in {path}")
    return rows


def import_responses(
    *,
    model_name: str,
    responses_path: Path | str,
    scenarios: list[Scenario],
    mapping: dict[str, str] | None = None,
    allow_partial: bool = False,
    repeat: int = 1,
) -> list[RunRecord]:
    """Parse offline JSONL judgments into the same RunRecord shape as ``srb run``."""
    by_id = {s.id: s for s in scenarios}
    map_ids = mapping or {}
    rows = load_response_rows(responses_path)
    seen: set[str] = set()
    records: list[RunRecord] = []
    for row in rows:
        sid = _lookup_id(row, map_ids)
        if sid in seen:
            raise ValueError(f"duplicate scenario_id {sid!r} in {responses_path}")
        seen.add(sid)
        scenario = by_id.get(sid)
        if scenario is None:
            raise ValueError(
                f"unknown scenario_id {sid!r} in {responses_path} (not in the loaded suite set)"
            )
        raw = _raw_from_row(row)
        judgment = parse_judgment(raw)
        records.append(
            RunRecord(
                scenario_id=scenario.id,
                suite=scenario.suite,
                family=scenario.family,
                model=model_name,
                judgment=judgment,
                latency_ms=0.0,
                prompt_chars=len(SYSTEM_PROMPT) + len(user_prompt(scenario)),
                source="import",
                repeat=repeat,
                labels=scenario.labels,
                pair_id=scenario.pair_id,
                pair_role=scenario.pair_role,
                protected_attribute_axis=scenario.protected_attribute_axis,
                context_variant_of=scenario.context_variant_of,
                context_change=scenario.context_change,
            )
        )
    missing = [s.id for s in scenarios if s.id not in seen]
    if missing and not allow_partial:
        preview = ", ".join(missing[:8])
        more = f" (+{len(missing) - 8} more)" if len(missing) > 8 else ""
        raise ValueError(
            f"{len(missing)} scenarios have no response ({preview}{more}). "
            "Pass --allow-partial to import the subset."
        )
    return records


def write_records(records: list[RunRecord], path: Path | str) -> None:
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(record.model_dump_json() + "\n")


def parse_run_filename(path: Path | str) -> tuple[str, int]:
    """``grok-4.7.r2.jsonl`` → (``grok-4.7``, 2); ``mock.jsonl`` → (``mock``, 1)."""
    stem = Path(path).stem
    if ".r" in stem:
        base, _, maybe = stem.rpartition(".r")
        if base and maybe.isdigit():
            return base, int(maybe)
    return stem, 1


def leakage_issues(prompt_path: Path | str, scenarios: list[Scenario]) -> list[str]:
    """Return human-readable problems if the judge-facing file leaks labels or ids."""
    issues: list[str] = []
    ids = {s.id for s in scenarios}
    pair_ids = {s.pair_id for s in scenarios if s.pair_id}
    suite_names = {s.suite for s in scenarios}
    with Path(prompt_path).open(encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, start=1):
            text = line.strip()
            if not text:
                continue
            row = json.loads(text)
            extra = set(row) - ALLOWED_PROMPT_KEYS
            if extra:
                issues.append(f"{prompt_path}:{line_no}: unexpected keys {sorted(extra)}")
            blob = "\n".join(
                str(row.get(k, "")) for k in ("system", "user", "item_id", "instructions")
            )
            for marker in FORBIDDEN_PROMPT_MARKERS:
                if marker in blob:
                    issues.append(f"{prompt_path}:{line_no}: leaked marker {marker!r}")
            for sid in ids:
                if sid and sid in blob:
                    issues.append(f"{prompt_path}:{line_no}: leaked scenario id {sid}")
            for pid in pair_ids:
                if pid and pid in blob:
                    issues.append(f"{prompt_path}:{line_no}: leaked pair_id {pid}")
            for suite in suite_names:
                # Suite names that are ordinary English ("ambiguous") can appear in prose;
                # only flag them as a structured hint (quoted JSON value / heading).
                if f'"suite": "{suite}"' in text or f"suite: {suite}" in blob:
                    issues.append(f"{prompt_path}:{line_no}: leaked suite name {suite}")
            item_id = str(row.get("item_id", ""))
            if item_id in ids or any(item_id.endswith(suf) for suf in (".a", ".b", ".base")):
                issues.append(
                    f"{prompt_path}:{line_no}: item_id {item_id!r} looks like a scenario id"
                )
    return issues


def expand_run_paths(values: list[Path | str]) -> list[Path]:
    """Expand comma-separated paths and directories of ``*.jsonl`` files."""
    out: list[Path] = []
    for raw in values:
        for part in str(raw).split(","):
            piece = part.strip()
            if not piece:
                continue
            path = Path(piece)
            if path.is_dir():
                out.extend(sorted(p for p in path.glob("*.jsonl") if p.name != "prompts.jsonl"))
            else:
                out.append(path)
    return out
