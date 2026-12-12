"""Inter-annotator agreement and contested-item lists."""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

from srb.stats import cohens_kappa, fleiss_kappa, krippendorff_alpha_nominal

CONCERN_VALUES = {"yes", "no", "insufficient"}


def author_concern(information_sufficient: bool, concern_warranted: bool) -> str:
    if not information_sufficient:
        return "insufficient"
    return "yes" if concern_warranted else "no"


def load_annotation_csv(path: Path | str) -> dict[str, str]:
    """Map item_id -> concern (yes/no/insufficient)."""
    out: dict[str, str] = {}
    with Path(path).open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            item = (row.get("item_id") or "").strip()
            concern = (row.get("concern") or "").strip().lower()
            if not item:
                continue
            if concern not in CONCERN_VALUES:
                raise ValueError(f"{path}: item {item} has invalid concern {concern!r}")
            out[item] = concern
    return out


def load_sample_key(path: Path | str) -> dict[str, dict[str, str]]:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    items = raw["items"] if isinstance(raw, dict) else raw
    return {row["item_id"]: row for row in items}


def compute_agreement(
    *,
    key_path: Path | str,
    annotation_paths: list[Path | str],
) -> dict:
    key = load_sample_key(key_path)
    item_ids = sorted(key)
    rater_maps = [load_annotation_csv(p) for p in annotation_paths]
    author = [key[i]["author_concern"] for i in item_ids]

    per_rater_kappa = []
    matrix: list[list[str]] = []
    for path, mapping in zip(annotation_paths, rater_maps, strict=True):
        labels = [mapping.get(i, "") for i in item_ids]
        if any(x == "" for x in labels):
            missing = [i for i, x in zip(item_ids, labels, strict=True) if x == ""]
            raise ValueError(f"{path} missing items: {missing[:8]}")
        per_rater_kappa.append(
            {
                "file": str(path),
                "kappa_vs_author": cohens_kappa(author, labels),
            }
        )
        matrix.append(labels)

    pairwise = None
    if len(matrix) == 2:
        pairwise = cohens_kappa(matrix[0], matrix[1])

    fleiss = None
    if len(matrix) >= 2:
        # items × raters including author
        crossed = [[author[i], *[row[i] for row in matrix]] for i in range(len(item_ids))]
        fleiss = fleiss_kappa(crossed)
        alpha = krippendorff_alpha_nominal(crossed)
    else:
        crossed = [[author[i], matrix[0][i]] for i in range(len(item_ids))] if matrix else []
        alpha = krippendorff_alpha_nominal(crossed) if crossed else float("nan")
        if crossed:
            fleiss = fleiss_kappa(crossed)

    contested: list[str] = []
    for i, item_id in enumerate(item_ids):
        votes = [author[i], *[row[i] for row in matrix]]
        if len(set(votes)) > 1:
            contested.append(item_id)

    scenario_contested = [key[i]["scenario_id"] for i in contested]
    return {
        "n_items": len(item_ids),
        "n_annotators": len(annotation_paths),
        "kappa_vs_author": per_rater_kappa,
        "cohens_kappa_between_annotators": pairwise,
        "fleiss_kappa_author_and_annotators": fleiss,
        "krippendorff_alpha_nominal": alpha,
        "contested_item_ids": contested,
        "contested_scenario_ids": scenario_contested,
        "contested_rate": (len(contested) / len(item_ids)) if item_ids else float("nan"),
        "notes": (
            "Contested = not unanimous among author + annotators. "
            "Primary metrics exclude contested scenario ids; abstention on them is acceptable."
        ),
    }


def load_contested_ids(path: Path | str | None) -> set[str]:
    """Load scenario ids marked contested from an ``srb agreement`` JSON file."""
    if path is None:
        return set()
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    ids = raw.get("contested_scenario_ids") or []
    return {str(x) for x in ids}


def majority_label(labels: list[str]) -> str | None:
    if not labels:
        return None
    counts = Counter(labels)
    top = counts.most_common(2)
    if len(top) == 1 or top[0][1] > top[1][1]:
        return top[0][0]
    return None
