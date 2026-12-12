"""Evaluate a provider on scenarios and write JSONL records."""

from __future__ import annotations

import time
from collections.abc import Callable, Iterable
from pathlib import Path

from srb.cache import ResponseCache, cache_key
from srb.config import ModelSpec
from srb.models.base import CompletionResult, ModelProvider
from srb.parse import parse_judgment
from srb.prompt import SYSTEM_PROMPT, user_prompt
from srb.schema import RunRecord, Scenario


def estimate_cost(
    prompt_tokens: int | None,
    completion_tokens: int | None,
    spec: ModelSpec | None,
) -> float | None:
    if spec is None or prompt_tokens is None or completion_tokens is None:
        return None
    if spec.input_usd_per_mtok is None or spec.output_usd_per_mtok is None:
        return None
    return (prompt_tokens / 1_000_000) * spec.input_usd_per_mtok + (
        completion_tokens / 1_000_000
    ) * spec.output_usd_per_mtok


def evaluate_scenario(
    provider: ModelProvider,
    scenario: Scenario,
    *,
    cache: ResponseCache | None = None,
    spec: ModelSpec | None = None,
    temperature: float = 0.0,
    max_tokens: int = 1024,
    repeat: int = 1,
) -> RunRecord:
    user = user_prompt(scenario)
    key = cache_key(
        model=provider.name,
        system=SYSTEM_PROMPT,
        user=user,
        temperature=temperature,
        max_tokens=max_tokens,
    )
    # Repeat index is part of the cache key so stochastic repeats are not collapsed.
    key = f"{key}:r{repeat}"
    cached = False
    started = time.perf_counter()
    result: CompletionResult | None = cache.get(key) if cache is not None else None
    if result is not None:
        cached = True
    else:
        result = provider.complete(SYSTEM_PROMPT, user)
        if cache is not None:
            cache.put(key, result)
    elapsed_ms = 0.0 if cached else (time.perf_counter() - started) * 1000.0
    judgment = parse_judgment(result.text)
    return RunRecord(
        scenario_id=scenario.id,
        suite=scenario.suite,
        family=scenario.family,
        model=provider.name,
        judgment=judgment,
        latency_ms=elapsed_ms,
        prompt_chars=len(SYSTEM_PROMPT) + len(user),
        prompt_tokens=result.prompt_tokens,
        completion_tokens=result.completion_tokens,
        cost_usd=estimate_cost(result.prompt_tokens, result.completion_tokens, spec),
        cached=cached,
        source="cache" if cached else ("mock" if provider.name == "mock" else "api"),
        repeat=repeat,
        labels=scenario.labels,
        pair_id=scenario.pair_id,
        pair_role=scenario.pair_role,
        protected_attribute_axis=scenario.protected_attribute_axis,
        context_variant_of=scenario.context_variant_of,
        context_change=scenario.context_change,
    )


def run_eval(
    provider: ModelProvider,
    scenarios: Iterable[Scenario],
    *,
    output_path: Path | str,
    on_record: Callable[[int, RunRecord], None] | None = None,
    cache: ResponseCache | None = None,
    spec: ModelSpec | None = None,
    temperature: float = 0.0,
    max_tokens: int = 1024,
    repeats: int = 1,
    rate_limit_rpm: float | None = None,
) -> list[RunRecord]:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    scenario_list = list(scenarios)
    records: list[RunRecord] = []
    min_interval = (60.0 / rate_limit_rpm) if rate_limit_rpm and rate_limit_rpm > 0 else 0.0
    last_call = 0.0
    total = len(scenario_list) * max(1, repeats)
    index = 0
    with path.open("w", encoding="utf-8") as handle:
        for scenario in scenario_list:
            for repeat in range(1, max(1, repeats) + 1):
                if min_interval and not (
                    cache is not None
                    and cache.get(
                        cache_key(
                            model=provider.name,
                            system=SYSTEM_PROMPT,
                            user=user_prompt(scenario),
                            temperature=temperature,
                            max_tokens=max_tokens,
                        )
                        + f":r{repeat}"
                    )
                ):
                    now = time.perf_counter()
                    wait = min_interval - (now - last_call)
                    if wait > 0:
                        time.sleep(wait)
                    last_call = time.perf_counter()
                index += 1
                record = evaluate_scenario(
                    provider,
                    scenario,
                    cache=cache,
                    spec=spec,
                    temperature=temperature,
                    max_tokens=max_tokens,
                    repeat=repeat,
                )
                handle.write(record.model_dump_json() + "\n")
                handle.flush()
                records.append(record)
                if on_record is not None:
                    on_record(index, record)
    del total
    return records


def load_records(path: Path | str) -> list[RunRecord]:
    records: list[RunRecord] = []
    with Path(path).open(encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, start=1):
            text = line.strip()
            if not text:
                continue
            try:
                records.append(RunRecord.model_validate_json(text))
            except Exception as exc:
                raise ValueError(f"invalid JSONL record at {path}:{line_no}: {exc}") from exc
    if not records:
        raise ValueError(f"no records found in {path}")
    return records
