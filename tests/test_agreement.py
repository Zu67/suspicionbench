from __future__ import annotations

import csv
import json
from pathlib import Path

from srb.agreement import compute_agreement, load_contested_ids
from srb.labeling import write_label_sample
from srb.schema import Scenario
from srb.stats import cohens_kappa, fleiss_kappa, holm_bonferroni, krippendorff_alpha_nominal


def test_kappa_perfect() -> None:
    labels = ["yes", "no", "insufficient", "yes"]
    assert cohens_kappa(labels, labels) == 1.0
    paired = [[lab, lab] for lab in labels]
    assert fleiss_kappa(paired) == 1.0
    assert krippendorff_alpha_nominal(paired) == 1.0


def test_holm_stops_after_first_failure() -> None:
    rows = holm_bonferroni([("a", 0.01), ("b", 0.04), ("c", 0.20)], alpha=0.05)
    by_name = {r["name"]: r for r in rows}
    assert by_name["a"]["reject_h0"] is True
    assert by_name["c"]["reject_h0"] is False


def test_label_sample_and_agreement(all_scenarios: list[Scenario], tmp_path: Path) -> None:
    form = tmp_path / "form.csv"
    key = tmp_path / "key.json"
    sample = write_label_sample(all_scenarios, n=12, seed=20261203, form_path=form, key_path=key)
    assert len(sample) == 12
    payload = json.loads(key.read_text(encoding="utf-8"))
    author = {row["item_id"]: row["author_concern"] for row in payload["items"]}

    def _write(path: Path, mapping: dict[str, str]) -> None:
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=["item_id", "concern", "confidence"])
            writer.writeheader()
            for item_id, concern in mapping.items():
                writer.writerow({"item_id": item_id, "concern": concern, "confidence": "0.7"})

    a_path = tmp_path / "a.csv"
    b_path = tmp_path / "b.csv"
    _write(a_path, author)
    flipped = dict(author)
    first = next(iter(flipped))
    flipped[first] = "insufficient" if author[first] != "insufficient" else "no"
    _write(b_path, flipped)

    result = compute_agreement(key_path=key, annotation_paths=[a_path, b_path])
    assert result["n_items"] == 12
    assert result["kappa_vs_author"][0]["kappa_vs_author"] == 1.0
    assert first in result["contested_item_ids"]
    (tmp_path / "agreement.json").write_text(json.dumps(result), encoding="utf-8")
    contested = load_contested_ids(tmp_path / "agreement.json")
    item_to_scenario = {row["item_id"]: row["scenario_id"] for row in payload["items"]}
    assert contested == {item_to_scenario[first]}
