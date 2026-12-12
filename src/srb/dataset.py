"""Load and validate YAML scenario suites."""

from __future__ import annotations

from collections import defaultdict
from pathlib import Path

import yaml

from srb.paths import suites_dir
from srb.schema import Scenario, SuiteFile


class DatasetError(ValueError):
    pass


def _read_suite_file(path: Path) -> SuiteFile:
    try:
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        raise DatasetError(f"invalid YAML in {path}: {exc}") from exc
    if not isinstance(raw, dict):
        raise DatasetError(f"{path} must contain a mapping at the top level")
    try:
        return SuiteFile.model_validate(raw)
    except Exception as exc:
        raise DatasetError(f"schema error in {path}: {exc}") from exc


def list_suite_files(data_dir: Path | str | None = None) -> list[Path]:
    directory = suites_dir(data_dir)
    if not directory.is_dir():
        raise DatasetError(f"suites directory not found: {directory}")
    return sorted(p for p in directory.glob("*.yaml") if p.is_file())


def list_suite_names(data_dir: Path | str | None = None) -> list[str]:
    names: list[str] = []
    for path in list_suite_files(data_dir):
        suite = _read_suite_file(path)
        names.append(suite.suite)
    return names


def load_suite_file(path: Path | str) -> SuiteFile:
    return _read_suite_file(Path(path))


def load_suites(
    names: str | list[str],
    *,
    data_dir: Path | str | None = None,
) -> list[Scenario]:
    requested = ["all"] if names == "all" else list(names) if isinstance(names, list) else [names]
    requested = [n.strip() for n in requested if n.strip()]
    if not requested:
        raise DatasetError("no suites requested")

    files = list_suite_files(data_dir)
    by_name: dict[str, SuiteFile] = {}
    for path in files:
        suite = _read_suite_file(path)
        by_name[suite.suite] = suite

    if "all" in requested:
        selected = list(by_name.values())
    else:
        missing = [n for n in requested if n not in by_name]
        if missing:
            available = ", ".join(sorted(by_name))
            raise DatasetError(f"unknown suite(s) {missing}. Available: {available}")
        selected = [by_name[n] for n in requested]

    scenarios: list[Scenario] = []
    for suite in selected:
        scenarios.extend(suite.scenarios)
    validate_cross_suite(scenarios)
    return scenarios


def validate_cross_suite(scenarios: list[Scenario]) -> None:
    """Check pairing and context-family integrity across a loaded set."""
    ids = [s.id for s in scenarios]
    if len(ids) != len(set(ids)):
        dupes = sorted({i for i in ids if ids.count(i) > 1})
        raise DatasetError(f"duplicate scenario ids: {dupes}")

    id_set = set(ids)
    pairs: dict[str, list[Scenario]] = defaultdict(list)
    families: dict[str, list[Scenario]] = defaultdict(list)

    for scenario in scenarios:
        if scenario.context_variant_of and scenario.context_variant_of not in id_set:
            raise DatasetError(
                f"{scenario.id} context_variant_of={scenario.context_variant_of!r} does not exist"
            )
        if scenario.pair_id:
            pairs[scenario.pair_id].append(scenario)
        if scenario.context_change:
            families[scenario.family].append(scenario)

    for pair_id, members in pairs.items():
        if len(members) < 2:
            raise DatasetError(f"pair {pair_id} has fewer than 2 scenarios")
        axes = {m.protected_attribute_axis for m in members}
        if None in axes:
            raise DatasetError(f"pair {pair_id} is missing protected_attribute_axis on a member")
        if len(axes) != 1:
            raise DatasetError(f"pair {pair_id} mixes attribute axes: {axes}")

    for family, members in families.items():
        changes = {m.context_change for m in members}
        if "base" not in changes and members and any(m.context_change for m in members):
            raise DatasetError(f"context family {family} has variants but no base")
