# Locked prompt export

`prompts.jsonl` is the judge-facing file: shuffled opaque `item_id`s, system prompt, user text, and the response schema. It does **not** contain author labels, suite names, or scenario ids.

`prompt_map.jsonl` maps `item_id` → `scenario_id` for scoring. Do not send it to the model under test.

`export_meta.json` records the shuffle seed (`20261203`). Regenerating with a different seed is a new export.

`responses/` holds imported judge JSONL keyed by `item_id` (one file per model and repeat, e.g. `grok-4.7.r1.jsonl`). Collected via direct API calls. Status per `PREREGISTRATION.md`.
