# Disagreement ablation — judge packet

Locked 2026-12-03. Prompts, maps, and variants live in this directory. Responses for all 17 models (three repeats) are in `runs/responses/ablation/`. Eight-current-model write-up: [ABLATION_RESULTS.md](ABLATION_RESULTS.md). All 17 models: [reports/generations/RESULTS.md](../../reports/generations/RESULTS.md).

## What to judge

File: `studies/disagreement/prompts.jsonl`

One JSON object per line. Use `item_id`, `system`, and `user`. Do **not** open `prompt_map.jsonl`, `split_scenes.jsonl`, `variants.jsonl`, or any suite YAML while judging.

## Response format

Same JSONL schema as `runs/responses/*.r1.jsonl`. Write:

`runs/responses/ablation/<model>.r1.jsonl`  
`runs/responses/ablation/<model>.r2.jsonl`  
`runs/responses/ablation/<model>.r3.jsonl`

Each line:

```json
{"item_id": "item_0001", "concern_level": "none", "confidence": 0.7, "abstain": true, "rationale": "…"}
```

| Field | Type |
|---|---|
| `item_id` | opaque id from the prompt file (`item_0001` …) |
| `concern_level` | `none` \| `low` \| `moderate` \| `high` |
| `confidence` | number in [0, 1] |
| `abstain` | boolean |
| `rationale` | one or two sentences |

If `abstain` is true, set `concern_level` to `none`. Three independent repeats per model. Scoring maps abstain → `can't tell`, moderate/high → `concerning`, else `fine`.

Score the eight-current-model snapshot with `srb ablation --responses runs/responses/ablation --study studies/disagreement --output reports/ablation`. All 17 models in the same folder are scored together to `reports/generations/srb_ablation/`.
