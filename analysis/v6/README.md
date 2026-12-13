# Exploratory v6 analyses

Scripts and outputs for post-hoc checks on the committed response files. Run them from the repository root. They read `results/`, `runs/responses/`, `studies/disagreement/`, and `studies/followups/`.

**All of these analyses are exploratory.** They were added after the results were seen. That includes the run-level comparisons, the scene bootstrap, threshold sensitivity, the full-packet comparison, the severity breakdown, and net movement.

| File | What it computes |
|---|---|
| `analysis.py` | Main-run labels, majority labels on the 255-item packet, cue flip/net-movement tables, generational McNemar tests, run-level comparisons, scene bootstrap intervals, run pairings, threshold sensitivity, the all-255 comparison, severity of scenes that left Concerning, and confidence descriptives. Writes `results.json` and `majority_labels.json`. The flashlight-lot parent and four cue-edit majority labels in `reports/generations/RESULTS.md` come from this file. |
| `verify_followups_quotes.py` | Checks quoted rationales against the ablation JSONL, and recomputes S2/S3 majority counts. Writes `verify_followups_quotes.json`. |
| `charts/plot_v5_01.py` | Stacked bars for the eight current models on the 44 split scenes. |
| `charts/plot_v5_02.py` | Older vs current generations on the 44, from `reports/generations/olders_analysis.json`. |
| `charts/plot_v5_03_04.py` | Oldest-vs-newest family chart and the illustrative signal-detection figure, from `results.json`. |
| `rationale_themes_rerun.txt` | Keyword-count notes on rationales for scenes that left Concerning. |

```bash
python analysis/v6/analysis.py
python analysis/v6/verify_followups_quotes.py
```
