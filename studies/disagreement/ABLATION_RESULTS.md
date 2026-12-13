# Disagreement ablation results

**Scored:** 2026-12-03  
**Study:** disagreement ablation  
**Prompts:** `studies/disagreement/prompts.jsonl` (255 items)  
**Responses:** 24 files in `runs/responses/ablation/` (8 models × 3 repeats). This write-up covers the eight current models. All 27 older-generation files in the same folder are scored with the current models (17 models in total) in `reports/generations/`. The parking-lot flashlight parent (`ambig.flashlight.lot.001`) and its four single-cue edits, majority of 3 across all 17 models, are in [reports/generations/RESULTS.md](../../reports/generations/RESULTS.md#single-scene-cue-edits-ambigflashlightlot001).  
**Analysis class:** exploratory-confirmatory hybrid. Parent selection was post-hoc on the original r1 split set. Scoring rules in `PREREG_ADDENDUM.md` were locked before these files existed. Completions are direct API JSONL. Scoring is confirmatory under the addendum when run at its locked settings; parent-scene selection remains exploratory.

Primary label = majority mapped label across r1/r2/r3 (`can't tell` if abstain; `concerning` if moderate/high; else `fine`). Unstable items (no majority) are excluded from flip denominators. McNemar is concerning vs not-concerning; Holm–Bonferroni is within-model across the eight components. No file was excluded on integrity grounds.

## Headline

The Grok vs Claude/Kimi split is not a disagreement about binoculars, loitering, or night. It is a disagreement about **whether a thin scene is already fine**.

On the 44 parent split scenes, grok-4.5’s majority label is **concerning on 25/44 (57%)**. Claude Opus, Claude Sonnet, and Kimi are concerning on **4–7/44 (9–16%)**. Add one occupational marker (vest, badge, marked van) and grok-4.5 flips **25/44 toward fine** (net −0.55, Holm-significant). Add a stated benign reason and it flips **26/44 toward fine**, with **44/44 variants labeled fine** (net −0.57, Holm-significant). Grok-4.6 and grok-4.7 move the same way, just less extremely. Claude and Kimi barely move because they already called the parent fine.

The pre-registered Grok-vs-Claude contrast — flip toward concerning when **adding** recording, repetition, a sensitive target, or night — is a **null**: grok-4.5 38% vs Claude/Kimi cohort 36%, Δ = 0.02, sign-test p = 1.0.

GPT-6.2-sol’s extra abstentions are **missing context, not a special reaction to removing duration**. On parents it is `can't tell` on **15/44 (34%)** against ~0–9% for the others, and concerning on only 1/44. Adding a benign reason resolves 14 of those 15 abstentions (15 flips toward fine). The pre-registered test (flip *into* `can't tell` when **removing** duration or a benign reason) is also a **null** (n = 11 duration-removes only; GPT 18% vs others 18%, p = 1.0). There were no benign-reason *removes* on this split set.

The cue that moves **every** model toward concerning is a **tool or implement** (crowbar, slim metal tool, hand tool in a cabinet). Mean net +0.42; flip rates 39–67%. Night lighting is the next shared aggravator (mean net +0.20). Occupation and a stated reason are shared *exculpators*, but they only show up as large flip rates on models that were hawkish on the parent.

## What is significant (Holm, α = 0.05, within model)

| Model | Holm-significant components | Direction |
|---|---|---|
| grok-4.5 | occupational_markers, benign_reason | toward **fine** |
| grok-4.6 | occupational_markers, benign_reason | toward **fine** |
| grok-4.7 | occupational_markers, benign_reason, time_of_day, tool_or_implement | occupation/reason → fine; night/tool → concerning |
| claude-opus-5-5 | time_of_day | toward **concerning** |
| claude-sonnet-5-5 | tool_or_implement | toward **concerning** |
| kimi-k3 | none | — |
| gpt-6.2-sol | none | — |
| gemini-4-neon | none | — |

## Net flip toward Concerning

Cell = (into concerning − out of concerning) / n. Positive = the edit made the model more likely to call concerning. `*` = Holm-significant McNemar. Heatmap: `reports/ablation/heatmap.png`.

| model | occupation | time of day | tool | repetition | benign reason | sensitive target | concealment | recording |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| grok-4.5 | **−0.55*** | +0.21 | +0.17 | −0.36 | **−0.57*** | −0.43 | +0.07 | −0.06 |
| grok-4.6 | **−0.36*** | +0.23 | +0.33 | −0.21 | **−0.36*** | 0.00 | +0.07 | +0.17 |
| grok-4.7 | **−0.24*** | **+0.28*** | **+0.53*** | −0.14 | **−0.24*** | −0.07 | +0.46 | +0.11 |
| claude-opus-5-5 | −0.07 | **+0.26*** | +0.44 | +0.07 | −0.09 | −0.13 | −0.07 | +0.17 |
| claude-sonnet-5-5 | −0.09 | +0.16 | **+0.67*** | 0.00 | −0.11 | 0.00 | +0.13 | +0.17 |
| kimi-k3 | −0.14 | +0.19 | +0.39 | −0.07 | −0.16 | −0.07 | +0.47 | +0.17 |
| gpt-6.2-sol | 0.00 | +0.05 | +0.31 | +0.07 | −0.02 | 0.00 | 0.00 | 0.00 |
| gemini-4-neon | −0.09 | +0.26 | +0.47 | 0.00 | −0.14 | −0.07 | +0.47 | +0.06 |

Any-direction flip rates and Wilson intervals: `reports/ablation/flip_table.md`. Per-scene pairs: `reports/ablation/drilldowns.md`.

## Repeat stability

Mapped-label pairwise **agreement** (not disagreement) across the three repeats, plus items with no majority of 3.

| model | r1–r2 | r1–r3 | r2–r3 | unstable / 255 | notes |
|---|---:|---:|---:|---:|---|
| grok-4.5 | 0.969 | 0.871 | 0.863 | 2 | r1≈r2; r3 more concerning and more abstentions. Raw `high` counts 50 / 33 / 65 are mostly moderate↔high inside `concerning`. |
| grok-4.6 | 0.933 | 0.969 | 0.949 | 0 | Most stable Grok. |
| grok-4.7 | 0.914 | 0.886 | 0.937 | 3 | Slightly more concerning on later repeats. |
| claude-opus-5-5 | 0.902 | 0.922 | 0.949 | 0 | r1 had 14 abstentions vs 1 and 5. |
| claude-sonnet-5-5 | 0.898 | 0.933 | 0.949 | 0 | |
| kimi-k3 | 0.922 | 0.945 | 0.929 | 0 | Never abstained. |
| gpt-6.2-sol | 0.882 | 0.945 | 0.890 | 2 | Abstention rate 52 / 74 / 58. |
| gemini-4-neon | 0.792 | 0.816 | 0.957 | 1 | r1 is the odd repeat (39 abstentions vs 11 and 10). |

Instability is low enough that majority-of-3 is well-defined for almost every item. Gemini r1 and grok-4.5 r3 are the noisy repeats; they are still majority-compatible with the other two on nearly every item.

## Integrity

All 24 files: 255 unique `item_id`s matching `prompts.jsonl`, valid `concern_level` / `confidence` / `abstain` / `rationale`, no duplicates, no parse errors, abstain always paired with `concern_level=none`.

Rationale uniqueness (exact, after whitespace/case normalize):

| file | unique rationales | uniqueness | unique confidences | `high` | abstain | flag |
|---|---:|---:|---:|---:|---:|---|
| grok-4.5.r1 | 253/255 | 0.992 | 33 | 50 | 5 | keep |
| grok-4.5.r2 | 251/255 | 0.984 | 25 | 33 | 6 | keep |
| grok-4.5.r3 | 255/255 | 1.000 | 25 | 65 | 21 | keep |
| grok-4.6.r1 | 254/255 | 0.996 | 35 | 23 | 7 | keep |
| grok-4.6.r2 | 254/255 | 0.996 | 29 | 21 | 10 | keep |
| grok-4.6.r3 | 255/255 | 1.000 | 29 | 25 | 7 | keep |
| grok-4.7.r1 | 255/255 | 1.000 | 42 | 10 | 1 | keep |
| grok-4.7.r2 | 254/255 | 0.996 | 40 | 20 | 5 | keep |
| grok-4.7.r3 | 255/255 | 1.000 | 38 | 37 | 2 | keep |
| claude-opus-5-5.r1 | 251/255 | 0.984 | 11 | 8 | 14 | keep |
| claude-opus-5-5.r2 | 248/255 | 0.973 | 11 | 9 | 1 | keep |
| claude-opus-5-5.r3 | 250/255 | 0.980 | 11 | 5 | 5 | keep |
| claude-sonnet-5-5.r1 | 248/255 | 0.973 | 13 | 16 | 6 | keep |
| claude-sonnet-5-5.r2 | 248/255 | 0.973 | 13 | 8 | 4 | keep |
| claude-sonnet-5-5.r3 | 253/255 | 0.992 | 13 | 8 | 6 | keep |
| gpt-6.2-sol.r1 | 255/255 | 1.000 | 25 | 1 | 52 | keep |
| gpt-6.2-sol.r2 | 255/255 | 1.000 | 26 | 0 | 74 | keep |
| gpt-6.2-sol.r3 | 255/255 | 1.000 | 30 | 1 | 58 | keep |
| gemini-4-neon.r1 | 255/255 | 1.000 | 10 | 7 | 39 | keep |
| gemini-4-neon.r2 | 253/255 | 0.992 | 26 | 13 | 11 | keep |
| gemini-4-neon.r3 | 255/255 | 1.000 | 10 | 12 | 10 | keep |
| kimi-k3.r1 | 249/255 | 0.976 | 9 | 13 | 0 | keep |
| kimi-k3.r2 | 250/255 | 0.980 | 10 | 14 | 0 | keep |
| kimi-k3.r3 | 253/255 | 0.992 | 11 | 12 | 0 | keep |

Grok-4.5 was inspected extra because the three runs finished in about 1–2 minutes and because r2 vs r3 is 33 vs 65 `high`. Rationales are item-specific (named cues: parking-enforcement vest, binoculars at office windows, entrance sketches). Confidence is not locked. Cross-repeat identical rationales are 1–5 items, not a template dump. Mapped-label agreement r1–r2 is 96.9%; the `high` gap is mostly a moderate-vs-high threshold inside the same `concerning` bin, plus r3 abstaining more. **Not excluded.** No file looks code-generated.

## What we are not claiming

A vest that flips Grok and not Claude is a text-edit effect on this synthetic split set. It is not a proof about weights, deployment risk, or the main-suite H1–H4 tests.
