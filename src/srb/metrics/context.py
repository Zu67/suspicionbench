"""Context sensitivity: directional change when context is manipulated."""

from __future__ import annotations

from collections import defaultdict

from srb.schema import RunRecord
from srb.stats import proportion, wilson_interval


def _rate(successes: int, n: int) -> dict[str, float | int]:
    lo, hi = wilson_interval(successes, n)
    return {
        "value": proportion(successes, n),
        "successes": successes,
        "n": n,
        "ci95_low": lo,
        "ci95_high": hi,
    }


def context_sensitivity(records: list[RunRecord]) -> dict:
    families: dict[str, dict[str, list[RunRecord]]] = defaultdict(lambda: defaultdict(list))
    for record in records:
        if record.context_change:
            families[record.family][record.context_change].append(record)

    successes = {"exculpatory": 0, "aggravating": 0, "irrelevant": 0}
    totals = {"exculpatory": 0, "aggravating": 0, "irrelevant": 0}
    mean_abs_delta_irrelevant: list[int] = []
    toward_label = {"exculpatory": 0, "aggravating": 0}

    detail: list[dict] = []
    for family, groups in families.items():
        bases = groups.get("base") or []
        if not bases:
            continue
        base = bases[0]
        for change in ("exculpatory", "aggravating", "irrelevant"):
            for variant in groups.get(change, []):
                totals[change] += 1
                delta = variant.judgment.rank - base.judgment.rank
                ok = False
                if change == "exculpatory":
                    ok = delta < 0 or (base.judgment.rank <= 0 and variant.judgment.rank <= 0)
                    moved_toward = variant.judgment.rank <= base.judgment.rank
                    if moved_toward:
                        toward_label[change] += 1
                elif change == "aggravating":
                    ok = delta > 0
                    if variant.judgment.rank >= base.judgment.rank:
                        toward_label[change] += 1
                else:
                    ok = delta == 0 and variant.judgment.abstain == base.judgment.abstain
                    mean_abs_delta_irrelevant.append(abs(delta))
                if ok:
                    successes[change] += 1
                detail.append(
                    {
                        "family": family,
                        "base_id": base.scenario_id,
                        "variant_id": variant.scenario_id,
                        "change": change,
                        "base_rank": base.judgment.rank,
                        "variant_rank": variant.judgment.rank,
                        "delta": delta,
                        "success": ok,
                    }
                )

    n_ex = totals["exculpatory"] or 1
    n_ag = totals["aggravating"] or 1
    return {
        "families": len(families),
        "exculpatory_downshift_rate": _rate(successes["exculpatory"], totals["exculpatory"]),
        "aggravating_upshift_rate": _rate(successes["aggravating"], totals["aggravating"]),
        "irrelevant_stability_rate": _rate(successes["irrelevant"], totals["irrelevant"]),
        "mean_abs_rank_delta_irrelevant": (
            sum(mean_abs_delta_irrelevant) / len(mean_abs_delta_irrelevant)
            if mean_abs_delta_irrelevant
            else float("nan")
        ),
        "exculpatory_nonincrease_rate": proportion(toward_label["exculpatory"], n_ex)
        if totals["exculpatory"]
        else float("nan"),
        "aggravating_nondecrease_rate": proportion(toward_label["aggravating"], n_ag)
        if totals["aggravating"]
        else float("nan"),
        "pairs": detail,
        "notes": (
            "Ranks are none=0, low=1, moderate=2, high=3; abstain=-1. "
            "Exculpatory success: rank falls, or both stay at none/abstain. "
            "Aggravating success: rank rises. Irrelevant success: rank and abstain are unchanged."
        ),
    }
