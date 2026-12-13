> **Editor's note (2026-12-13):** This pre-registration is locked and final; it is not a draft. ConcernBench is the former name of SuspicionBench. Where this file refers to `Zu67/concernbench`, the repository is now [Zu67/suspicionbench](https://github.com/Zu67/suspicionbench). Locked body text below is unchanged except for the title and the Status line. Results: `reports/generations/RESULTS.md`.

# Older-generation judges on the 44 split scenes: pre-registration

> **Erratum (2026-12-12):** collection was via direct API calls, not Cursor cloud agents. Results remain exploratory under this plan's decision rule. Models run differ from the examples listed (Opus 4.6 and Kimi K2.7 Code were run).

**Locked:** 2026-12-04 (ET), **before any older-model response exists**.  
**Harness:** SuspicionBench (formerly ConcernBench) `0.1.0`  
**Status:** **EXPLORATORY** (collection was via direct API calls, not Cursor cloud agents; see erratum).  
**Parent plan:** `PREREGISTRATION.md` v1.0; `studies/disagreement/PREREG_ADDENDUM.md`  
**Source materials:** `Zu67/concernbench` @ `406e140`.

This file does not rewrite H1–H4 or the disagreement-ablation addendum. Models actually launched, and the 255-item packet that was judged, are recorded in `reports/older_generations/RESULTS_olders.md`.

## Question

On the 44 scenes where the original 8 judges split on main-run r1, Grok's Concerning rate falls across versions (majority of 3: grok-4.5 25/44, grok-4.6 16/44, grok-4.7 10/44). Do older generations of the **other** providers' models (Anthropic, OpenAI, Google, Moonshot) also escalate more, so "newer = calmer" is industry-wide, or is it Grok-specific? If not version, what else explains it?

## Hypothesis

- **H1 (primary).** Within each provider, older generations have a higher majority-of-3 Concerning rate on the 44 base split scenes than that provider's current version.
- **H2 (excuse quality, secondary).** Older models also weigh excuse quality: flip-to-fine from parent is high for a plausible reason, lower for a flimsy one, and ~0 for a contradicted one (the pattern grok-4.5 showed: 22/25, 5/25, 0/25).
- **Alternatives to check (descriptive).** Abstention style (older models abstain less, so flag more); rationale wording; run-to-run instability; whether the Grok drop is Concerning→Fine or Concerning→Can't tell.

## Items

- **Base:** the 44 split-scene parent prompts, verbatim from `studies/disagreement/prompts.jsonl`.
- **Ablation variants:** the same disagreement-ablation packet (255 items: 44 parents + single-cue variants). Judges used `studies/disagreement/prompts.jsonl` (opaque shuffled ids).
- **S2 (budget permitting):** the 176 S2 excuse variants (plausible / flimsy / contradicted / occ_mismatch, 44 each), verbatim from `studies/followups/prompts.jsonl`. The S2 system prompt is byte-identical to the ablation default system prompt.
- 3 independent repeats per model. No same-day controls planned for the current versions; their committed responses are the baseline. Same-day controls become necessary only if older judges run through a different mechanism than the original Cursor-agent judges.

## Planned models (to be confirmed against what Cursor can actually launch)

Up to 2 older generations per provider, e.g. Anthropic Opus (opus-5, opus-4.8), Anthropic Sonnet (sonnet-5, sonnet-4.6), OpenAI (one or two GPT versions before gpt-6.2-sol), Google (e.g. gemini-3.1-pro), Moonshot (e.g. kimi-k2.6).

Planned call count, per older model: base-only 44 × 3 = **132**; full disagreement packet 255 × 3 = **765**; with S2 220 × 3 = **660**.

## Metric and binning (same as repo)

Per response: abstain → Can't tell; otherwise moderate/high → Concerning; otherwise Fine (`srb.ablation.map_ablation_label`, `scripts/plot_default_split_scenes.py::mapped`). Per scene × model: majority of the 3 repeats; if no label has ≥2 votes, "no majority" (unstable). Rates are over 44 scenes (unstable counted in the denominator).

## Comparisons and tests

1. For each older model vs the current version of the same provider/line: difference in majority-of-3 Concerning rate, each with a Wilson 95% CI; paired exact McNemar test on scene-level majority labels (Concerning vs not) because the scenes are the same 44.
2. Trend within each provider across ordered generations (descriptive; sign of slope).
3. Holm correction across the within-provider comparisons of (1). Holm for the non-Grok pairs is over those 8 comparisons; Grok 4.5→4.7 is reported separately (already in the original ablation).
4. S2: per model and arm, flip-to-fine rate among scenes where the parent majority is Concerning (as in `reports/followups/s2_flip.csv`), with Wilson CIs.
5. Alternative checks:
   - Can't-tell rate per model (majority and per repeat): does lower abstention explain higher Concerning?
   - Per-repeat Concerning counts: spread across repeats, vs grok-4.5's committed spread.
   - Grok 4.5→4.7 transitions: scene-level count of Concerning→Fine vs Concerning→Can't tell.
   - Rationale keyword patterns for older vs current models on scenes they flag.

## Decision rule

H1 is supported for a provider if its older generation(s) have a higher Concerning rate than its current version and the difference is in the same direction for both older generations (when two are run). With n=44 and low base rates for the non-Grok models, CIs will be wide; results are reported as exploratory regardless of p-values. No result is reported for a model that was not actually run.

## Baseline (committed responses, majority of 3, from `runs/responses/ablation`)

| model | Concerning | Fine | Can't tell | no majority |
|---|---|---|---|---|
| grok-4.5 | 25 | 18 | 1 | 0 |
| grok-4.6 | 16 | 27 | 1 | 0 |
| grok-4.7 | 10 | 31 | 0 | 3 |
| gemini-4-neon | 6 | 34 | 4 | 0 |
| kimi-k3 | 7 | 37 | 0 | 0 |
| claude-sonnet-5-5 | 5 | 38 | 1 | 0 |
| claude-opus-5-5 | 4 | 39 | 1 | 0 |
| gpt-6.2-sol | 1 | 28 | 15 | 0 |

---

## Note: models included

The results file named `reports/older_generations/RESULTS_olders.md` above is now `reports/generations/RESULTS.md`. The comparison also includes three older GPT models, `gpt-5.6-sol`, `gpt-6-sol` and `gpt-6.1-sol`, run on 2026-12-12 on the same 255-item packet with three runs each. Results for all 17 models: `reports/generations/RESULTS.md`.
