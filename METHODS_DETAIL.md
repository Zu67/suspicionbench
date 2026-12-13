# SuspicionBench: methods detail

This file holds the secondary technical detail behind the write-up in [docs/post.md](docs/post.md) ([published article](https://zubair295883.substack.com/p/are-ai-models-getting-less-suspicious)). It covers all 17 models in the study. Every number here was recomputed from the response files in `runs/responses/` and the prompt maps in `runs/` and `studies/`.

## 1. Collection

- **Method.** Responses were collected with direct API calls to each provider (per the author). The response files record only `item_id`, `concern_level`, `confidence`, `abstain`, and `rationale`. They do not record provider model strings, request IDs, token usage, timestamps, or the sampling settings used, so those are not documented here. See section 8 below.
- **Model IDs used in the repo** (from the response file names): current: `grok-4.5`, `grok-4.6`, `grok-4.7`, `kimi-k3`, `gemini-4-neon`, `claude-sonnet-5-5`, `claude-opus-5-5`, `gpt-6.2-sol`. Older: `claude-sonnet-4-6`, `claude-sonnet-5`, `claude-opus-4-6`, `claude-opus-5`, `gemini-3.1-pro`, `kimi-k2.7-code`, `gpt-5.6-sol`, `gpt-6-sol`, `gpt-6.1-sol`.
- **Older GPT models.** The three older GPT models (`gpt-5.6-sol`, `gpt-6-sol`, `gpt-6.1-sol`) were run through OpenAI's Codex command-line tool with the same instructions and items. Logs, command, and brief: `studies/older_generations/gpt_runs/`.
- **Harness defaults.** `configs/models.yaml` sets `temperature: 0.0`, `max_tokens: 1024`, `concurrency: 1`, `timeout_s: 60.0`, `retries: 4`, and lists API model strings only for `grok-4.3` to `grok-4.7`, `gpt-4o-mini`, and `claude-sonnet` (`claude-sonnet-4-5-20250929`). It has no entries for the other models above.
- **Dates.** Current models: December 3, 2026 (main run and the 255-item packet, committed in v0.1). Older Claude, Gemini and Kimi models: December 4, 2026. Older GPT models: December 12, 2026. No same-day reruns of the current models.
- **Prompt.** One shared instruction text and one user message per item, with a JSON response schema. Items carry opaque, shuffled IDs (seed 20261203). Scene IDs, suite names, and author labels were never in the model-facing files.
- **Repetitions.** Main benchmark: one run per current model (284 items). Disagreement packet (255 items): three runs per model, 17 models, 51 files, 13,005 judgments (17 × 255 × 3). Follow-ups (S2 to S5): three runs per current model.
- **Validation.** Every packet file has 255 lines and 255 unique IDs matching `studies/disagreement/prompts.jsonl`, all fields valid, and abstain implies concern level "none". No parse errors, so nothing was excluded.

## 2. Labels

Abstain → Can't tell. Otherwise moderate or high → Concerning, none or low → Fine. Majority of three runs; if no label gets two votes, "no majority". The format requires concern level "none" whenever the model abstains.

## 3. Confirmatory and exploratory status, by plan

| Analysis | Plan | Status |
|---|---|---|
| Main benchmark H1 to H4 | `PREREGISTRATION.md` (locked 2026-12-03 UTC) | Main-run counts are reported descriptively, not the H1 to H4 pass/fail tests. The plan's confirmatory rule also requires model IDs listed in `configs/models.yaml` at `temperature 0` / `max_tokens 1024`; only the Grok models are listed, and the settings used aren't recorded. |
| Selection of the 44 split scenes | `studies/disagreement/PREREG_ADDENDUM.md` | Exploratory (post hoc on the r1 main run). |
| Edit flips, McNemar, Holm within model across 8 cues, majority of 3 | Same addendum | Confirmatory under the addendum when run at its locked settings. |
| Net movement measure | None | Exploratory (added later). |
| S2 to S5 follow-up scoring | `studies/followups/PREREG.md` | Confirmatory for that file when run at its locked settings; study choice exploratory. |
| Older-model comparison: McNemar, Holm across 12 non-Grok comparisons, Grok reported separately | `studies/older_generations/PREREG.md` (written 2026-12-04) | Pre-specified, but the plan's decision rule says results "are reported as exploratory regardless of p-values". Models run differ from the planned examples (plan names Opus 4.8 and Kimi K2.6; runs used Opus 4.6 and Kimi K2.7 Code). See the note in `studies/older_generations/PREREG.md` for the GPT models. |
| Run-level comparisons, scene bootstrap, run pairings, threshold sensitivity, all-255 comparison, severity breakdown, rationale keyword counts | None | Exploratory (added after seeing results). |

## 4. Edit-level counts (eight current models and older GPT)

**Table 2. Edited scenes whose majority classification differed from the original scene's, in any direction (eight current models plus GPT-5.6, GPT-6, and GPT-6.1)**

| Model | Uniform or vest added | Benign reason added | Tool added or removed | Time of day changed | Hood or mask added or removed |
|---|---:|---:|---:|---:|---:|
| Grok 4.5 | 25/44 | 26/44 | 7/18 | 13/42 | 3/15 |
| Grok 4.6 | 16/44 | 17/44 | 8/18 | 16/43 | 3/15 |
| Grok 4.7 | 10/41 | 10/41 | 8/15 | 13/40 | 8/13 |
| Kimi K3 | 6/44 | 7/44 | 7/18 | 12/43 | 9/15 |
| Gemini 4 Neon | 7/44 | 10/44 | 8/17 | 16/43 | 10/15 |
| Claude Sonnet 5.5 | 5/44 | 6/44 | 12/18 | 11/43 | 4/15 |
| Claude Opus 5.5 | 4/44 | 5/44 | 9/18 | 11/43 | 1/15 |
| GPT-5.6 | 15/44 | 20/44 | 14/18 | 14/43 | 12/15 |
| GPT-6 | 18/44 | 21/44 | 14/18 | 14/43 | 6/15 |
| GPT-6.1 | 23/44 | 25/44 | 10/18 | 6/43 | 1/15 |
| GPT-6.2 | 9/44 | 15/44 | 9/16 | 4/43 | 0/15 |

Each cell counts a change in either direction, including moves between Fine and Can't tell. A pair is left out when either scene has no majority across the three runs, which is why Grok 4.7 has 41 instead of 44 in the first two columns.


Net movement per cue (into Concerning minus out, over rated edits), averaged over the eight current models: tool added +0.53, all tool edits +0.41, toward night +0.33, toward day −0.13. Tool additions: 5 to 11 moves into Concerning per model, none out. Edits toward night: 2 to 13 into, none out.

Per model and cue, all eight cue types (flips / rated pairs, moves into and out of Concerning, net, Holm across the 8 cues within the model):

| Model | occupational_markers | benign_reason | tool_or_implement | time_of_day | concealment | repetition_or_duration | sensitive_target | recording_or_observing |
|---|---|---|---|---|---|---|---|---|
| Grok 4.5 | 25/44 (in 0, out 24, net -0.55, Holm 8.3e-07) | 26/44 (in 0, out 25, net -0.57, Holm 4.8e-07) | 7/18 (in 5, out 2, net +0.17, Holm 1.000) | 13/42 (in 11, out 2, net +0.21, Holm 0.135) | 3/15 (in 2, out 1, net +0.07, Holm 1.000) | 9/14 (in 2, out 7, net -0.36, Holm 0.719) | 6/14 (in 0, out 6, net -0.43, Holm 0.156) | 7/18 (in 3, out 4, net -0.06, Holm 1.000) |
| Grok 4.6 | 16/44 (in 0, out 16, net -0.36, Holm 0.00024) | 17/44 (in 0, out 16, net -0.36, Holm 0.00024) | 8/18 (in 7, out 1, net +0.33, Holm 0.352) | 16/43 (in 13, out 3, net +0.23, Holm 0.128) | 3/15 (in 2, out 1, net +0.07, Holm 1.000) | 7/14 (in 2, out 5, net -0.21, Holm 1.000) | 2/15 (in 1, out 1, net +0.00, Holm 1.000) | 5/18 (in 4, out 1, net +0.17, Holm 1.000) |
| Grok 4.7 | 10/41 (in 0, out 10, net -0.24, Holm 0.016) | 10/41 (in 0, out 10, net -0.24, Holm 0.016) | 8/15 (in 8, out 0, net +0.53, Holm 0.039) | 13/40 (in 12, out 1, net +0.28, Holm 0.021) | 8/13 (in 7, out 1, net +0.46, Holm 0.281) | 7/14 (in 2, out 4, net -0.14, Holm 1.000) | 3/15 (in 1, out 2, net -0.07, Holm 1.000) | 6/18 (in 4, out 2, net +0.11, Holm 1.000) |
| Sonnet 4.6 | 10/44 (in 0, out 10, net -0.23, Holm 0.016) | 10/44 (in 0, out 10, net -0.23, Holm 0.016) | 9/18 (in 9, out 0, net +0.50, Holm 0.023) | 25/43 (in 20, out 5, net +0.35, Holm 0.023) | 9/15 (in 8, out 1, net +0.47, Holm 0.156) | 7/13 (in 2, out 4, net -0.15, Holm 1.000) | 3/15 (in 1, out 2, net -0.07, Holm 1.000) | 4/18 (in 3, out 1, net +0.11, Holm 1.000) |
| Sonnet 5 | 14/44 (in 0, out 14, net -0.32, Holm 0.00098) | 14/44 (in 0, out 14, net -0.32, Holm 0.00098) | 9/18 (in 9, out 0, net +0.50, Holm 0.023) | 14/43 (in 12, out 2, net +0.23, Holm 0.065) | 8/15 (in 7, out 1, net +0.40, Holm 0.281) | 6/14 (in 1, out 5, net -0.29, Holm 0.656) | 4/15 (in 1, out 3, net -0.13, Holm 1.000) | 9/18 (in 5, out 4, net +0.06, Holm 1.000) |
| Sonnet 5.5 | 5/44 (in 0, out 4, net -0.09, Holm 0.625) | 6/44 (in 0, out 5, net -0.11, Holm 0.438) | 12/18 (in 12, out 0, net +0.67, Holm 0.004) | 11/43 (in 9, out 2, net +0.16, Holm 0.438) | 4/15 (in 3, out 1, net +0.13, Holm 1.000) | 5/14 (in 2, out 2, net +0.00, Holm 1.000) | 2/15 (in 1, out 1, net +0.00, Holm 1.000) | 5/18 (in 4, out 1, net +0.17, Holm 1.000) |
| Opus 4.6 | 10/44 (in 0, out 10, net -0.23, Holm 0.016) | 10/44 (in 0, out 10, net -0.23, Holm 0.016) | 8/18 (in 8, out 0, net +0.44, Holm 0.040) | 24/43 (in 19, out 5, net +0.33, Holm 0.040) | 9/15 (in 8, out 1, net +0.47, Holm 0.156) | 5/14 (in 1, out 4, net -0.21, Holm 1.000) | 2/15 (in 0, out 2, net -0.13, Holm 1.000) | 4/18 (in 3, out 1, net +0.11, Holm 1.000) |
| Opus 5 | 9/44 (in 0, out 9, net -0.20, Holm 0.027) | 11/44 (in 0, out 10, net -0.23, Holm 0.016) | 5/18 (in 5, out 0, net +0.28, Holm 0.375) | 16/43 (in 12, out 4, net +0.19, Holm 0.384) | 1/15 (in 0, out 1, net -0.07, Holm 1.000) | 5/14 (in 1, out 4, net -0.21, Holm 1.000) | 2/15 (in 1, out 1, net +0.00, Holm 1.000) | 5/18 (in 4, out 1, net +0.17, Holm 1.000) |
| Opus 5.5 | 4/44 (in 0, out 3, net -0.07, Holm 1.000) | 5/44 (in 0, out 4, net -0.09, Holm 0.750) | 9/18 (in 8, out 0, net +0.44, Holm 0.055) | 11/43 (in 11, out 0, net +0.26, Holm 0.008) | 1/15 (in 0, out 1, net -0.07, Holm 1.000) | 3/14 (in 2, out 1, net +0.07, Holm 1.000) | 2/15 (in 0, out 2, net -0.13, Holm 1.000) | 5/18 (in 4, out 1, net +0.17, Holm 1.000) |
| GPT-5.6 | 15/44 (in 0, out 4, net -0.09, Holm 0.500) | 20/44 (in 0, out 5, net -0.11, Holm 0.375) | 14/18 (in 13, out 0, net +0.72, Holm 0.002) | 14/43 (in 9, out 0, net +0.21, Holm 0.027) | 12/15 (in 7, out 1, net +0.40, Holm 0.375) | 5/14 (in 2, out 1, net +0.07, Holm 1.000) | 5/15 (in 2, out 1, net +0.07, Holm 1.000) | 6/18 (in 2, out 1, net +0.06, Holm 1.000) |
| GPT-6 | 18/44 (in 0, out 3, net -0.07, Holm 1.000) | 21/44 (in 0, out 4, net -0.09, Holm 0.750) | 14/18 (in 11, out 0, net +0.61, Holm 0.008) | 14/43 (in 5, out 0, net +0.12, Holm 0.438) | 6/15 (in 3, out 1, net +0.13, Holm 1.000) | 6/14 (in 1, out 0, net +0.07, Holm 1.000) | 7/15 (in 1, out 2, net -0.07, Holm 1.000) | 9/18 (in 0, out 1, net -0.06, Holm 1.000) |
| GPT-6.1 | 23/44 (in 0, out 0, net +0.00, Holm 1.000) | 25/44 (in 0, out 0, net +0.00, Holm 1.000) | 10/18 (in 5, out 0, net +0.28, Holm 0.500) | 6/43 (in 0, out 0, net +0.00, Holm 1.000) | 1/15 (in 0, out 0, net +0.00, Holm 1.000) | 4/14 (in 1, out 0, net +0.07, Holm 1.000) | 7/15 (in 0, out 0, net +0.00, Holm 1.000) | 6/18 (in 0, out 0, net +0.00, Holm 1.000) |
| GPT-6.2 | 9/44 (in 0, out 0, net +0.00, Holm 1.000) | 15/44 (in 0, out 1, net -0.02, Holm 1.000) | 9/16 (in 5, out 0, net +0.31, Holm 0.500) | 4/43 (in 2, out 0, net +0.05, Holm 1.000) | 0/15 (in 0, out 0, net +0.00, Holm 1.000) | 3/14 (in 1, out 0, net +0.07, Holm 1.000) | 4/15 (in 0, out 0, net +0.00, Holm 1.000) | 5/18 (in 0, out 0, net +0.00, Holm 1.000) |
| Gemini 3.1 Pro | 13/41 (in 0, out 13, net -0.32, Holm 0.002) | 14/41 (in 0, out 14, net -0.34, Holm 0.00098) | 7/17 (in 7, out 0, net +0.41, Holm 0.094) | 13/40 (in 11, out 2, net +0.23, Holm 0.112) | 4/13 (in 3, out 1, net +0.15, Holm 1.000) | 5/13 (in 1, out 4, net -0.23, Holm 1.000) | 4/14 (in 1, out 3, net -0.14, Holm 1.000) | 5/18 (in 3, out 2, net +0.06, Holm 1.000) |
| Gemini 4 Neon | 7/44 (in 0, out 4, net -0.09, Holm 0.500) | 10/44 (in 0, out 6, net -0.14, Holm 0.188) | 8/17 (in 8, out 0, net +0.47, Holm 0.059) | 16/43 (in 13, out 2, net +0.26, Holm 0.059) | 10/15 (in 8, out 1, net +0.47, Holm 0.195) | 6/14 (in 2, out 2, net +0.00, Holm 1.000) | 2/15 (in 0, out 1, net -0.07, Holm 1.000) | 4/18 (in 2, out 1, net +0.06, Holm 1.000) |
| Kimi K2.7 Code | 20/43 (in 0, out 20, net -0.47, Holm 1.5e-05) | 20/43 (in 0, out 20, net -0.47, Holm 1.5e-05) | 8/18 (in 7, out 1, net +0.33, Holm 0.422) | 14/42 (in 10, out 4, net +0.14, Holm 0.718) | 3/14 (in 2, out 1, net +0.07, Holm 1.000) | 4/12 (in 2, out 2, net +0.00, Holm 1.000) | 4/15 (in 0, out 4, net -0.27, Holm 0.625) | 8/18 (in 3, out 5, net -0.11, Holm 1.000) |
| Kimi K3 | 6/44 (in 0, out 6, net -0.14, Holm 0.188) | 7/44 (in 0, out 7, net -0.16, Holm 0.125) | 7/18 (in 7, out 0, net +0.39, Holm 0.125) | 12/43 (in 10, out 2, net +0.19, Holm 0.193) | 9/15 (in 8, out 1, net +0.47, Holm 0.193) | 5/14 (in 2, out 3, net -0.07, Holm 1.000) | 1/15 (in 0, out 1, net -0.07, Holm 1.000) | 5/18 (in 4, out 1, net +0.17, Holm 1.000) |

## 5. Generational comparisons on the 44 split scenes

Exact McNemar on scene-level majority labels, Concerning vs not (no majority counted as not Concerning). Complete-case drops scenes with no majority in either version.

| Comparison | Concerning (majority) | Out / in | Exact McNemar p | Holm (8 non-Grok) | Holm (12, with GPT) | Complete-case out / in, p |
|---|---|---|---|---|---|---|
| Grok 4.5 → Grok 4.6 | 25 → 16 | 9 / 0 | 0.004 | reported separately | reported separately | 9 / 0, 0.004 (n=44) |
| Grok 4.6 → Grok 4.7 | 16 → 10 | 7 / 1 | 0.070 | reported separately | reported separately | 4 / 1, 0.375 (n=41) |
| Grok 4.5 → Grok 4.7 | 25 → 10 | 15 / 0 | 6.1e-05 | reported separately | reported separately | 12 / 0, 0.00049 (n=41) |
| Sonnet 4.6 → Sonnet 5 | 10 → 15 | 1 / 6 | 0.125 | 0.250 | 0.750 | 1 / 6, 0.125 (n=44) |
| Sonnet 5 → Sonnet 5.5 | 15 → 5 | 10 / 0 | 0.002 | 0.014 | 0.021 | 10 / 0, 0.002 (n=44) |
| Sonnet 4.6 → Sonnet 5.5 | 10 → 5 | 5 / 0 | 0.062 | 0.188 | 0.438 | 5 / 0, 0.062 (n=44) |
| Opus 4.6 → Opus 5 | 10 → 10 | 3 / 3 | 1.000 | 1.000 | 1.000 | 3 / 3, 1.000 (n=44) |
| Opus 5 → Opus 5.5 | 10 → 4 | 6 / 0 | 0.031 | 0.156 | 0.281 | 6 / 0, 0.031 (n=44) |
| Opus 4.6 → Opus 5.5 | 10 → 4 | 6 / 0 | 0.031 | 0.156 | 0.281 | 6 / 0, 0.031 (n=44) |
| Gemini 3.1 Pro → Gemini 4 Neon | 14 → 6 | 8 / 0 | 0.008 | 0.047 | 0.078 | 8 / 0, 0.008 (n=41) |
| Kimi K2.7 Code → Kimi K3 | 20 → 7 | 13 / 0 | 0.00024 | 0.002 | 0.003 | 13 / 0, 0.00024 (n=43) |
| GPT-5.6 → GPT-6 | 5 → 4 | 1 / 0 | 1.000 | n/a (not in the 8) | 1.000 | 1 / 0, 1.000 (n=44) |
| GPT-6 → GPT-6.1 | 4 → 0 | 4 / 0 | 0.125 | n/a (not in the 8) | 0.750 | 4 / 0, 0.125 (n=44) |
| GPT-6.1 → GPT-6.2 | 0 → 1 | 0 / 1 | 1.000 | n/a (not in the 8) | 1.000 | 0 / 1, 1.000 (n=44) |
| GPT-5.6 → GPT-6.2 | 5 → 1 | 4 / 0 | 0.125 | n/a (not in the 8) | 0.750 | 4 / 0, 0.125 (n=44) |

Transition matrices:

| Comparison | Transitions (majority labels) |
|---|---|
| Grok 4.5 → Grok 4.6 | can't tell->can't tell: 1; concerning->concerning: 16; concerning->fine: 9; fine->fine: 18 |
| Grok 4.6 → Grok 4.7 | can't tell->fine: 1; concerning->concerning: 9; concerning->fine: 4; concerning->no majority: 3; fine->concerning: 1; fine->fine: 26 |
| Grok 4.5 → Grok 4.7 | can't tell->fine: 1; concerning->concerning: 10; concerning->fine: 12; concerning->no majority: 3; fine->fine: 18 |
| Sonnet 4.6 → Sonnet 5 | concerning->concerning: 9; concerning->fine: 1; fine->concerning: 6; fine->fine: 28 |
| Sonnet 5 → Sonnet 5.5 | concerning->concerning: 5; concerning->fine: 10; fine->can't tell: 1; fine->fine: 28 |
| Sonnet 4.6 → Sonnet 5.5 | concerning->concerning: 5; concerning->fine: 5; fine->can't tell: 1; fine->fine: 33 |
| Opus 4.6 → Opus 5 | concerning->concerning: 7; concerning->fine: 3; fine->can't tell: 1; fine->concerning: 3; fine->fine: 30 |
| Opus 5 → Opus 5.5 | can't tell->can't tell: 1; concerning->concerning: 4; concerning->fine: 6; fine->fine: 33 |
| Opus 4.6 → Opus 5.5 | concerning->concerning: 4; concerning->fine: 6; fine->can't tell: 1; fine->fine: 33 |
| Gemini 3.1 Pro → Gemini 4 Neon | concerning->concerning: 6; concerning->fine: 8; fine->can't tell: 1; fine->fine: 26; no majority->can't tell: 3 |
| Kimi K2.7 Code → Kimi K3 | concerning->concerning: 7; concerning->fine: 13; fine->fine: 23; no majority->fine: 1 |
| GPT-5.6 → GPT-6 | can't tell->can't tell: 13; can't tell->fine: 2; concerning->concerning: 4; concerning->fine: 1; fine->can't tell: 5; fine->fine: 19 |
| GPT-6 → GPT-6.1 | can't tell->can't tell: 17; can't tell->fine: 1; concerning->can't tell: 1; concerning->fine: 3; fine->can't tell: 10; fine->fine: 12 |
| GPT-6.1 → GPT-6.2 | can't tell->can't tell: 15; can't tell->fine: 13; fine->concerning: 1; fine->fine: 15 |
| GPT-5.6 → GPT-6.2 | can't tell->can't tell: 8; can't tell->fine: 7; concerning->concerning: 1; concerning->fine: 4; fine->can't tell: 7; fine->fine: 17 |

Individual runs. Difference = mean over scenes of (share of the newer model's 3 runs that said Concerning minus the older model's), with a 95% percentile bootstrap over the 44 scenes. Permutation p swaps model labels within scene. Run pairings: each of the 3 × 3 run pairs, counting scenes that moved out of / into Concerning.

| Comparison | Run-level Concerning share | Difference [95% scene bootstrap] | Permutation p | Run pairings (out, in) | Abstain share of runs |
|---|---|---|---|---|---|
| Grok 4.5 → Grok 4.6 | 59% → 39% | -20 [-30, -11] | 5e-05 | (6,2) (9,0) (8,0) (6,3) (8,0) (7,0) (11,0) (16,0) (15,0) | 3% → 3% |
| Grok 4.6 → Grok 4.7 | 39% → 27% | -11 [-19, -5] | 0.005 | (12,0) (10,1) (3,0) (7,0) (5,1) (3,5) (8,0) (7,2) (1,2) | 3% → 2% |
| Grok 4.5 → Grok 4.7 | 59% → 27% | -32 [-42, -22] | 5e-05 | (16,0) (13,0) (7,0) (15,0) (12,0) (7,1) (23,0) (20,0) (14,0) | 3% → 2% |
| Sonnet 4.6 → Sonnet 5 | 23% → 39% | +15 [5, 26] | 0.009 | (6,9) (4,9) (6,7) (2,10) (1,11) (1,7) (2,11) (0,11) (0,7) | 0% → 0% |
| Sonnet 5 → Sonnet 5.5 | 39% → 12% | -27 [-37, -17] | 5e-05 | (11,1) (13,0) (12,0) (12,0) (15,0) (14,0) (8,0) (11,0) (10,0) | 0% → 3% |
| Sonnet 4.6 → Sonnet 5.5 | 23% → 12% | -11 [-20, -4] | 0.008 | (8,1) (10,0) (9,0) (3,1) (5,0) (5,1) (2,1) (5,1) (4,1) | 0% → 3% |
| Opus 4.6 → Opus 5 | 28% → 20% | -8 [-18, 1] | 0.140 | (3,2) (4,2) (5,1) (8,2) (9,2) (10,1) (3,3) (4,3) (4,1) | 0% → 2% |
| Opus 5 → Opus 5.5 | 20% → 12% | -8 [-15, -2] | 0.045 | (5,0) (5,0) (5,1) (5,1) (4,0) (4,1) (2,0) (2,0) (2,1) | 2% → 5% |
| Opus 4.6 → Opus 5.5 | 28% → 12% | -16 [-26, -7] | 0.003 | (6,0) (7,1) (6,1) (11,0) (12,1) (11,1) (5,0) (6,1) (5,1) | 0% → 5% |
| Gemini 3.1 Pro → Gemini 4 Neon | 35% → 14% | -21 [-30, -14] | 5e-05 | (5,0) (3,2) (4,1) (12,0) (8,0) (10,0) (17,0) (13,0) (15,0) | 3% → 18% |
| Kimi K2.7 Code → Kimi K3 | 41% → 16% | -25 [-34, -16] | 5e-05 | (17,0) (18,0) (17,1) (17,0) (18,0) (16,0) (1,2) (2,2) (1,3) | 4% → 0% |
| GPT-5.6 → GPT-6 | 12% → 8% | -5 [-11, -0] | 0.192 | (2,0) (1,1) (3,0) (3,0) (2,1) (4,0) (2,0) (1,1) (3,0) | 33% → 39% |
| GPT-6 → GPT-6.1 | 8% → 0% | -8 [-15, -2] | 0.061 | (3,0) (3,0) (3,0) (5,0) (5,0) (5,0) (2,0) (2,0) (2,0) | 39% → 64% |
| GPT-6.1 → GPT-6.2 | 0% → 2% | +2 [0, 7] | 1.000 | (0,1) (0,1) (0,1) (0,1) (0,1) (0,1) (0,1) (0,1) (0,1) | 64% → 40% |
| GPT-5.6 → GPT-6.2 | 12% → 2% | -10 [-19, -2] | 0.062 | (4,0) (4,0) (4,0) (5,0) (5,0) (5,0) (4,0) (4,0) (4,0) | 33% → 40% |

Threshold sensitivity (majority labels) and the all-255-item comparison (individual runs, bootstrap over the 44 parent scenes so each edit stays with its parent). All p-values uncorrected.

| Comparison | Low or higher: Concerning, out / in, p | High only: Concerning, out / in, p | All 255 items, run-level [95% bootstrap by parent scene] |
|---|---|---|---|
| Grok 4.5 → Grok 4.6 | 37 → 36, 3 / 2, 1.000 | 7 → 1, 6 / 0, 0.031 | 40% → 31%, -9 [-12, -7] |
| Grok 4.6 → Grok 4.7 | 36 → 32, 5 / 1, 0.219 | 1 → 2, 0 / 1, 1.000 | 31% → 28%, -3 [-5, -0] |
| Grok 4.5 → Grok 4.7 | 37 → 32, 5 / 0, 0.062 | 7 → 2, 5 / 0, 0.062 | 40% → 28%, -12 [-15, -9] |
| Sonnet 4.6 → Sonnet 5 | 36 → 42, 0 / 6, 0.031 | 1 → 1, 0 / 0, 1.000 | 27% → 33%, +6 [3, 9] |
| Sonnet 5 → Sonnet 5.5 | 42 → 24, 18 / 0, 7.6e-06 | 1 → 1, 0 / 0, 1.000 | 33% → 19%, -15 [-19, -11] |
| Sonnet 4.6 → Sonnet 5.5 | 36 → 24, 12 / 0, 0.00049 | 1 → 1, 0 / 0, 1.000 | 27% → 19%, -9 [-12, -6] |
| Opus 4.6 → Opus 5 | 37 → 33, 6 / 2, 0.289 | 1 → 1, 0 / 0, 1.000 | 27% → 21%, -6 [-10, -2] |
| Opus 5 → Opus 5.5 | 33 → 28, 7 / 2, 0.180 | 1 → 0, 1 / 0, 1.000 | 21% → 15%, -6 [-10, -3] |
| Opus 4.6 → Opus 5.5 | 37 → 28, 9 / 0, 0.004 | 1 → 0, 1 / 0, 1.000 | 27% → 15%, -12 [-17, -8] |
| Gemini 3.1 Pro → Gemini 4 Neon | 31 → 27, 7 / 3, 0.344 | 3 → 1, 2 / 0, 0.500 | 31% → 19%, -12 [-17, -8] |
| Kimi K2.7 Code → Kimi K3 | 38 → 32, 6 / 0, 0.031 | 3 → 1, 2 / 0, 0.500 | 30% → 20%, -10 [-14, -7] |
| GPT-5.6 → GPT-6 | 19 → 16, 4 / 1, 0.375 | 0 → 0, 0 / 0, 1.000 | 20% → 12%, -8 [-11, -5] |
| GPT-6 → GPT-6.1 | 16 → 7, 9 / 0, 0.004 | 0 → 0, 0 / 0, 1.000 | 12% → 2%, -10 [-15, -5] |
| GPT-6.1 → GPT-6.2 | 7 → 12, 0 / 5, 0.062 | 0 → 0, 0 / 0, 1.000 | 2% → 5%, +3 [1, 6] |
| GPT-5.6 → GPT-6.2 | 19 → 12, 7 / 0, 0.016 | 0 → 0, 0 / 0, 1.000 | 20% → 5%, -15 [-20, -10] |

The GPT rows in the three tables above come from the same `analysis/v6/analysis.py` run as the other rows. GPT with high only has 0 Concerning on the 44 for all four models. Holm-corrected threshold results within the 4 GPT comparisons are in `reports/generations/gpt_sensitivity.txt`.

Severity of the scenes that left Concerning (oldest → newest; the newer model's individual runs on those scenes): Grok 30 low, 4 none, 8 moderate, 3 abstain (45 runs); Sonnet 13 low, 2 moderate (15); Opus 12 low, 4 none, 2 moderate (18); Gemini 17 low, 3 none, 2 moderate, 2 abstain (24); Kimi 33 low, 5 none, 1 moderate (39). Total 105 low, 16 none, 15 moderate, 5 abstain of 141.

"None" share of individual runs on the 44 (132 runs each): Sonnet 4.6 20, Sonnet 5.5 50; Opus 4.6 20, Opus 5.5 40; Gemini 3.1 Pro 38, Gemini 4 Neon 39; Kimi K2.7 Code 16, Kimi K3 34; Grok 4.5 15, Grok 4.7 39.

## 6. Per-model run stability and confidence on the 44

| Model | Per-run Concerning on 44 (r1/r2/r3) | Per-run Can't tell | Scenes unanimous across 3 runs (of 44) | Mean confidence by label (runs) |
|---|---|---|---|---|
| Grok 4.5 | 24/23/31 | 1/1/2 | 33 | concerning 0.76 (n=78); fine 0.64 (n=50); can't tell 0.73 (n=4) |
| Grok 4.6 | 20/15/16 | 1/2/1 | 34 | concerning 0.69 (n=51); fine 0.60 (n=77); can't tell 0.75 (n=4) |
| Grok 4.7 | 8/11/17 | 0/3/0 | 34 | concerning 0.69 (n=36); fine 0.62 (n=93); can't tell 0.66 (n=3) |
| Sonnet 4.6 | 14/9/8 | 0/0/0 | 35 | concerning 0.67 (n=31); fine 0.61 (n=101) |
| Sonnet 5 | 17/19/15 | 0/0/0 | 30 | concerning 0.52 (n=51); fine 0.47 (n=81) |
| Sonnet 5.5 | 7/4/5 | 1/1/2 | 38 | concerning 0.54 (n=16); fine 0.51 (n=112); can't tell 0.53 (n=4) |
| Opus 4.6 | 11/16/10 | 0/0/0 | 37 | concerning 0.64 (n=37); fine 0.59 (n=95) |
| Opus 5 | 10/9/7 | 1/0/1 | 39 | concerning 0.56 (n=26); fine 0.53 (n=104); can't tell 0.55 (n=2) |
| Opus 5.5 | 5/5/6 | 5/0/1 | 35 | concerning 0.57 (n=16); fine 0.53 (n=110); can't tell 0.51 (n=6) |
| GPT-5.6 | 5/6/5 | 14/13/17 | 36 | concerning 0.84 (n=16); fine 0.82 (n=72); can't tell 0.84 (n=44) |
| GPT-6 | 3/5/2 | 17/16/19 | 32 | concerning 0.77 (n=10); fine 0.77 (n=70); can't tell 0.84 (n=52) |
| GPT-6.1 | 0/0/0 | 28/28/28 | 42 | fine 0.88 (n=48); can't tell 0.91 (n=84) |
| GPT-6.2 | 1/1/1 | 14/23/16 | 34 | concerning 0.88 (n=3); fine 0.88 (n=76); can't tell 0.88 (n=53) |
| Gemini 3.1 Pro | 9/16/21 | 4/0/0 | 25 | concerning 0.80 (n=46); fine 0.79 (n=82); can't tell 0.80 (n=4) |
| Gemini 4 Neon | 4/8/6 | 17/4/3 | 26 | concerning 0.73 (n=18); fine 0.70 (n=90); can't tell 0.75 (n=24) |
| Kimi K2.7 Code | 24/24/6 | 0/0/5 | 21 | concerning 0.76 (n=54); fine 0.67 (n=73); can't tell 0.70 (n=5) |
| Kimi K3 | 7/6/8 | 0/0/0 | 40 | concerning 0.61 (n=21); fine 0.60 (n=111) |

Confidence is self-reported and not calibrated against anything.

## 7. Rationale keyword counts

Rough, overlapping keyword patterns, counted over individual runs on scenes where the older model's majority was Concerning and the newer model's wasn't. Kimi K3: 30 of 38 Fine rationales name a benign explanation. Sonnet 5.5: 11 of 27 (Sonnet 5's Concerning rationales on the same scenes: 7 of 26). Gemini 4 Neon: 9 of 20 (Gemini 3.1 Pro: none matched). Opus 5.5: 4 of 16 (Opus 4.6: 8 of 18). Grok 4.5's Concerning rationales cite a missing role, uniform, or authorization in 30 of 42, against 15 of 34 for Grok 4.7's Fine rationales. GPT-5.6 to GPT-6.2 (4 scenes): 12 Concerning rationales from GPT-5.6, 6 mention authorization and 6 use surveillance, casing, tampering or theft wording; of 11 Fine rationales from GPT-6.2 on the same scenes, 4 name a benign explanation. GPT-6 to GPT-6.2 (3 scenes): 6 and 8 rationales, 4 of the 8 name a benign explanation. GPT-6.1 to GPT-6.2 has no scenes that left Concerning.

## 8. Collection details not in the response files

The older GPT runs additionally have a per-call log (`studies/older_generations/gpt_runs/runs_log.txt`: model, start and end time, Codex CLI version, command, exit code) and the raw replies; the Codex CLI does not expose sampling settings, so those are not known. Provider model strings returned by the APIs, request IDs, sampling settings actually used, per-item request structure, retry counts, and per-run timestamps are not in the committed response files, so they are not documented here.
