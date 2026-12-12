# Older-generation judges: generational comparison

Part of the 17-model study. Pre-registration: [PREREG.md](PREREG.md) (locked 2026-12-04). The older models judged the same 255-item disagreement packet as `studies/disagreement/prompts.jsonl`. Analysis class: **exploratory**.

## What was judged

The older models answered every line of `studies/disagreement/prompts.jsonl` (opaque shuffled ids; 44 split parents + single-cue variants). They did **not** open `prompt_map.jsonl`, suite YAML, or scoring files while judging.

Judge instructions: `judge_brief.txt` (template) and `briefs/<model>.r{1,2,3}.txt` (the briefs actually sent).

## Models (3 repeats each, majority of 3)

`claude-opus-4-6` · `claude-opus-5` · `claude-sonnet-4-6` · `claude-sonnet-5` · `gemini-3.1-pro` · `kimi-k2.7-code` · `gpt-5.6-sol` · `gpt-6-sol` · `gpt-6.1-sol`

The older Claude, Gemini and Kimi models ran on December 4, 2026. The three older GPT models ran on December 12, 2026; their run logs, command and raw replies are in `gpt_runs/`.

Responses for the nine older models sit next to the eight current models:

`runs/responses/ablation/<model>.r{1,2,3}.jsonl`

## Score and plots

```bash
srb ablation --responses runs/responses/ablation --study studies/disagreement --output reports/generations/srb_ablation
python scripts/olders_analysis.py
python scripts/olders_rationales.py
python scripts/plot_olders.py
python scripts/olders_gpt_sensitivity.py
```

Write-up: [reports/generations/RESULTS.md](../../reports/generations/RESULTS.md). Chart: `reports/generations/older_generations.png`.
