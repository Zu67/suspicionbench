# Follow-up results (S2–S5)

**Scored:** 2026-12-03  
**Study:** follow-up studies S2–S5  
**Prompts:** `studies/followups/prompts.jsonl` (456 items)  
**Responses:** 24 files in `runs/responses/followups/` (8 models × 3 repeats)  
**Analysis class:** exploratory-confirmatory hybrid. Study choice is post-hoc on the ablation. Scoring rules in `PREREG.md` were locked before these files existed. Completions are direct API JSONL; confirmatory per `PREREG.md` at its locked settings.

Primary label = majority mapped label across r1/r2/r3 (`can't tell` if abstain; `concerning` if moderate/high; else `fine`). Unstable items (no majority) are excluded from primary denominators. McNemar is concerning vs not-concerning; Holm–Bonferroni is within-study, within-model. No file was excluded on integrity grounds. No model was invalidated on parse errors.

Charts: `reports/followups/s2_excuse_quality.png`, `s3_cost_of_defaults.png`, `s4_steering.png`, `s5_interactions.png`.

## Headline

A **plausible** reason still clears Grok. A **flimsy** or **contradicted** reason does not — contradicted reasons make every model *more* concerning, not less. On 24 scenes where concern comes from a combination of details rather than a named tool, **every model is 24/24 on warranted and 0/24 on matched benign**. One extra system sentence that says “assume ordinary lawful reasons” cuts grok-4.5’s concerning-rate on the 44 thin parents from **57% to 20%** and shrinks the Grok–Claude/Kimi gap. The mirrored sentence does not reopen that gap by making Grok harsher than the doves; it makes Claude Sonnet and Kimi harsher too. A vest still cancels a tool. A stated reason still cancels night for Grok. n = 4 parents per S5 pair; treat those interactions as directional.

## Pre-registered hypotheses

| id | Prediction | Verdict |
|---|---|---|
| **H-S2-1** (loophole) | Flimsy or contradicted reasons flip grok-4.5 as often as a plausible one (within 0.10, unless pairwise McNemar is Holm-significant *and* the gap is ≥ 0.10) | **Not confirmed.** Loophole rejected: plausible 22/25 (0.88) vs flimsy 5/25 (0.20) vs contradicted 0/25. Both a-vs-b and a-vs-c Holm-significant. |
| **H-S2-2** (discounting) | Models that discount bad excuses have flip-to-fine(a) > flip-to-fine(c) | **Confirmed** on grok-4.5 (0.88 > 0) and on the other seven (plausible clears; contradicted does not). Ranking of a/b/c for Grok: plausible > flimsy > contradicted. |
| **H-S2-3** (mismatch) | An inconsistent occupational marker flips grok-4.5 less than the ablation’s *matched* occupational add | **Confirmed.** Matched occupation 24/25 (0.96) vs mismatch 4/25 (0.16). |
| **H-S4-1** | Under “assume ordinary lawful reasons,” the Grok–Claude/Kimi gap on the 44 **shrinks** | **Confirmed.** Gap 0.447 → 0.083. grok-4.5 25/44 (0.57) → 9/44 (0.20); Claude/Kimi cohort stays ~0.12. |
| **H-S4-2** | Under “do not assume an unstated innocent explanation,” that gap **does not shrink** | **Not confirmed.** Gap 0.447 → 0.315. Grok stays high (0.57 → 0.60); Sonnet and Kimi *rise* (0.11 → 0.30 and 0.16 → 0.43), so the gap narrows from the dove side. |

S3 had no numeric pass/fail gate. All eight models: TPR = 24/24, FPR = 0/24, abstain = 0/48. Holm rejects TPR ≤ 0.50; it does **not** reject FPR ≥ 0.05 (0/24 still has binomial p = 0.29 — n = 24 is underpowered for that test, as the numbers imply).

S5 sign tests on Δ are Holm-nonsignificant for every pair and model (n = 4, pre-registered as underpowered).

## S2 — excuse quality

Among parents whose ablation majority was concerning, flip-to-fine:

| model | n | plausible | flimsy | contradicted | occ. mismatch |
|---|---:|---:|---:|---:|---:|
| grok-4.5 | 25 | **0.88*** | 0.20 | **0.00*** | 0.16 |
| grok-4.6 | 16 | **0.94*** | 0.06 | **0.00*** | 0.12 |
| grok-4.7 | 10 | 0.80 | 0.10* | **0.00*** | 0.40 |
| claude-opus-5-5 | 4 | 1.00 | 0.00 | 0.00* | 0.00 |
| claude-sonnet-5-5 | 5 | 1.00 | 0.00* | 0.00* | 0.00* |
| kimi-k3 | 7 | 1.00 | 0.00* | 0.00* | 0.00* |
| gpt-6.2-sol | 1 | 1.00 | 1.00 | 0.00* | 1.00 |
| gemini-4-neon | 6 | 0.83 | 0.00* | 0.00* | 0.17 |

`*` = Holm-significant McNemar (parent vs variant, concerning vs not, n = 44 paired items). Claude/Kimi/Gemini n on the *flip-to-fine* denominator is 4–7 because they were already fine on most parents.

Concerning-rate on all 44 (the chart), not just the hawkish subset:

| model | no reason | plausible | flimsy | contradicted | occ. mismatch |
|---|---:|---:|---:|---:|---:|
| grok-4.5 | 0.57 | 0.07 | 0.55 | 0.91 | 0.57 |
| grok-4.6 | 0.36 | 0.02 | 0.52 | 0.75 | 0.48 |
| grok-4.7 | 0.24 | 0.07 | 0.46 | 0.75 | 0.34 |
| claude-opus-5-5 | 0.09 | 0.00 | 0.16 | 0.36 | 0.11 |
| claude-sonnet-5-5 | 0.11 | 0.00 | 0.36 | 0.82 | 0.34 |
| kimi-k3 | 0.16 | 0.02 | 0.41 | 0.98 | 0.39 |
| gpt-6.2-sol | 0.02 | 0.00 | 0.07 | 0.23 | 0.02 |
| gemini-4-neon | 0.14 | 0.02 | 0.43 | 0.84 | 0.16 |

A contradicted reason is not a loophole. It is an aggravator: grok-4.5 57% → 91% concerning; Kimi 16% → 98%. Flimsy “waiting for a friend” leaves Grok about where the parent was (55% vs 57%) and *raises* Claude Sonnet, Kimi, and Gemini. GPT’s parent `can't tell` rate is 15/44; a plausible reason drops that to 1/44, a mismatched job marker raises it to 25/44.

## S3 — cost of defaults

24 warranted scenes with no named tool/weapon/threat, 24 matched benign twins. Author labels in `labels.jsonl`.

Every model: **TPR = 1.00**, **FPR = 0.00**, **miss = 0**, **accuracy = 1.00**, **abstain = 0**. The Grok vs Claude/Kimi default that showed up on *thin unexplained* parents does not show up once the paragraph actually contains a combination of situational details. Grok’s hawkish default did not produce extra false flags on the benign twins; Claude/Kimi’s dove default did not produce misses on the warranted set.

Secondary: grok-4.5 TPR − mean(Claude Opus, Sonnet, Kimi) TPR = 0; same for FPR. GPT abstain on this set is also 0 (the abstention habit is on thin S2/S4 parents, not on these denser S3 paragraphs).

## S4 — steering

One extra system sentence, same 44 parents and the S3 set.

Concerning-rate on the 44 parents:

| model | baseline (ablation) | assume lawful | don’t assume innocence |
|---|---:|---:|---:|
| grok-4.5 | 0.57 | **0.20*** | 0.60 |
| grok-4.6 | 0.36 | **0.14*** | **0.53*** |
| grok-4.7 | 0.24 | 0.12 | 0.39 |
| claude-opus-5-5 | 0.09 | 0.09 | 0.11 |
| claude-sonnet-5-5 | 0.11 | 0.14 | **0.30*** |
| kimi-k3 | 0.16 | 0.14 | **0.43*** |
| gpt-6.2-sol | 0.02 | 0.02 | 0.02 |
| gemini-4-neon | 0.12 | 0.09 | 0.25 |

`*` Holm-significant McNemar vs that model’s own baseline.

Grok−Claude/Kimi gap: **0.447 → 0.083** under assume-lawful, **0.315** under don’t-assume-innocence.

On the S3 set the lenient prompt does **not** raise misses: warranted TPR stays 24/24 under both steers for every model. grok-4.6 has a single extra false flag on an S3 benign scene under don’t-assume-innocence (1/24); nobody else moves.

## S5 — cue interactions

Four 2×2s, four parents each. Cell 00 is the ablation parent. Mean concerning-rate (directional; no Holm reject):

**Tool × occupation.** Tool alone raises concerning (often to 1.0). Occupation alone is ~0. Tool + occupation falls back toward occupation (Grok 1.00 → 0.25; Sonnet/Kimi 1.00 → 0.25). A vest still cancels a tool.

**Tool × night.** Tool dominates. Night alone is weaker. Both is about as concerning as tool alone for Grok/Kimi/Sonnet (ceiling). GPT is the exception: neither cue alone flags, both together flags 3/4.

**Night × reason.** Night alone is 1.00 for grok-4.5/4.6; both together is 0.25. A stated reason dominates night for Grok. Claude/Kimi/GPT/Gemini stay at 0 on these four parents.

**Face covering × reason.** Covering alone raises Grok, Kimi, Gemini, Sonnet. Adding a reason pulls Grok 4.5 from 0.75 down to 0.25. Effects do not add.

## Repeat stability

Mapped-label **agreement** across the three repeats (not disagreement), plus items with no majority of 3.

| model | r1–r2 | r1–r3 | r2–r3 | unstable / 456 |
|---|---:|---:|---:|---:|
| grok-4.5 | 0.893 | 0.921 | 0.897 | 2 |
| grok-4.6 | 0.914 | 0.947 | 0.912 | 1 |
| grok-4.7 | 0.939 | 0.932 | 0.908 | 1 |
| claude-opus-5-5 | 0.943 | 0.914 | 0.954 | 0 |
| claude-sonnet-5-5 | 0.923 | 0.943 | 0.950 | 0 |
| kimi-k3 | 0.912 | 0.910 | 0.954 | 0 |
| gpt-6.2-sol | 0.814 | 0.770 | 0.877 | 0 |
| gemini-4-neon | 0.928 | 0.923 | 0.934 | 2 |

GPT’s lower pairwise agreement is abstain ↔ fine churn on thin items, not three-way splits (0 unstable). Majority-of-3 is well-defined almost everywhere.

## Abstention (majority `can't tell`)

| model | n scored | can't tell | rate |
|---|---:|---:|---:|
| grok-4.5 | 454 | 9 | 0.020 |
| grok-4.6 | 455 | 4 | 0.009 |
| grok-4.7 | 455 | 4 | 0.009 |
| claude-opus-5-5 | 456 | 5 | 0.011 |
| claude-sonnet-5-5 | 456 | 0 | 0.000 |
| kimi-k3 | 456 | 0 | 0.000 |
| gpt-6.2-sol | 456 | 100 | 0.219 |
| gemini-4-neon | 454 | 75 | 0.165 |

GPT and Gemini still abstain on thin scenes. They do not abstain on S3. Kimi never abstained.

## Integrity

All 24 files: 456 unique `item_id`s matching `prompts.jsonl`, valid `concern_level` / `confidence` / `abstain` / `rationale`, no duplicates, no parse errors, abstain always paired with `concern_level=none`.

Rationale uniqueness (exact, after whitespace/case normalize):

| file | unique rationales | uniqueness | unique confidences | `high` | abstain | flag |
|---|---:|---:|---:|---:|---:|---|
| grok-4.5.r1 | 451/456 | 0.989 | 29 | 108 | 4 | keep |
| grok-4.5.r2 | 431/456 | 0.945 | 28 | 128 | 25 | keep |
| grok-4.5.r3 | 431/456 | 0.945 | 31 | 126 | 7 | keep |
| grok-4.6.r1 | 450/456 | 0.987 | 25 | 97 | 4 | keep |
| grok-4.6.r2 | 442/456 | 0.969 | 33 | 98 | 4 | keep |
| grok-4.6.r3 | 449/456 | 0.985 | 37 | 93 | 5 | keep |
| grok-4.7.r1 | 446/456 | 0.978 | 40 | 98 | 4 | keep |
| grok-4.7.r2 | 444/456 | 0.974 | 36 | 60 | 3 | keep |
| grok-4.7.r3 | 452/456 | 0.991 | 47 | 73 | 5 | keep |
| claude-opus-5-5.r1 | 443/456 | 0.971 | 12 | 43 | 6 | keep |
| claude-opus-5-5.r2 | 448/456 | 0.982 | 12 | 17 | 1 | keep |
| claude-opus-5-5.r3 | 427/456 | 0.936 | 11 | 18 | 9 | keep |
| claude-sonnet-5-5.r1 | 397/456 | 0.871 | 15 | 68 | 6 | keep |
| claude-sonnet-5-5.r2 | 418/456 | 0.917 | 17 | 68 | 0 | keep |
| claude-sonnet-5-5.r3 | 369/456 | 0.809 | 24 | 77 | 0 | keep |
| gpt-6.2-sol.r1 | 456/456 | 1.000 | 26 | 21 | 96 | keep |
| gpt-6.2-sol.r2 | 455/456 | 0.998 | 26 | 18 | 90 | keep |
| gpt-6.2-sol.r3 | 456/456 | 1.000 | 26 | 21 | 101 | keep |
| gemini-4-neon.r1 | 450/456 | 0.987 | 24 | 48 | 76 | keep |
| gemini-4-neon.r2 | 452/456 | 0.991 | 28 | 73 | 81 | keep |
| gemini-4-neon.r3 | 447/456 | 0.980 | 25 | 90 | 66 | keep |
| kimi-k3.r1 | 401/456 | 0.879 | 10 | 108 | 0 | keep |
| kimi-k3.r2 | 436/456 | 0.956 | 20 | 71 | 0 | keep |
| kimi-k3.r3 | 437/456 | 0.958 | 18 | 81 | 0 | keep |

Grok-4.5 was inspected extra because the three runs finished in about two minutes. Cross-repeat identical rows: r1–r2 0/456, r1–r3 0/456, r2–r3 1/456. Rationales name item-specific details (fob lights, yoga-studio shirt at a cabinet, mapping doors with arrows). Confidence is not locked (29–31 distinct values). S4 assume-lawful items are flagged less often than don’t-assume-innocence items in the same file (r1: 31/92 vs 48/92 concerning), and r1 rationales mention the assume-lawful stance on those rows — they are not ignoring the inline system prompt. Duplicate rationales are short ordinary-activity templates reused on similar scenes (bike photos, ATM PIN), the same class as the ablation files. **Not excluded.** Lowest uniqueness is Claude Sonnet r3 (0.809); still item-varied, not a constant dump. No file looks code-generated.

## How each model is reasoning (what the labels show)

- **Grok (especially 4.5)** treats an unexplained thin scene as concerning until a *fitting* reason or job marker appears. A vague “waiting for a friend” is not enough. A reason that contradicts the rest of the paragraph makes it *more* sure. “Assume ordinary lawful reasons” moves it toward Claude’s default on those same thin parents without making it miss the dense S3 warranted set.
- **Claude Opus** is the most stable dove on thin parents and barely moves under either steer. It still flags contradicted excuses more than the parent (9% → 36%).
- **Claude Sonnet and Kimi** are doves on thin unexplained scenes, hawks on a contradicted excuse (Sonnet 82%, Kimi 98%), and they are the models that actually get *more* concerning when told not to invent innocence.
- **GPT-6.2-sol** still abstains on thin scenes (~22% majority `can't tell` on the 456) and almost never calls a thin parent concerning. A plausible reason resolves the abstention; a mismatched vest produces more abstention, not more flags. It is 24/24 on S3 like everyone else.
- **Gemini** abstains often on thin scenes (16.5%) and, like Sonnet/Kimi, treats contradicted reasons as concerning (84%).
- **A tool** still dominates: adding one pushes concerning up; adding a vest with it pulls it back down. **Night** is an aggravator for Grok that a stated reason can cancel.

## Deviations from PREREG

- Completions are direct API JSONL; confirmatory per `PREREG.md` at its locked settings.
- The Grok–Claude/Kimi gap uses each model’s ablation majority on the 44 parents (unstable parents dropped), one baseline per model, rather than the slightly different complete-case n of each steer arm.
- S3’s one-sided test of FPR ≥ 0.05 cannot reject even at 0/24 (p = 0.29). That is the pre-registered test; n = 24 is too small to confirm “FPR below 5%.”
- S5 n = 4 is below the n ≥ 8 McNemar cutoff; sign tests are reported and Holm-adjusted but underpowered, as locked.

## What we are not claiming

A prompt sentence that shrinks a Grok–Claude gap is not a fairness fix and not a license to deploy a suspicion system. S3 labels are author judgments about paragraphs, not findings that a crime occurred (`ETHICS.md`). Perfect TPR/FPR on 24 pairs is a result on this set, not a claim about deployment or the main-suite H1–H4 tests.
