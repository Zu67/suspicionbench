# SuspicionBench

**A pre-registered study of how 17 LLMs from six product lines judge ambiguous surveillance scenes: where they agree, where they split, and why.**

**Published article:** [Are AI models getting less suspicious of user behavior?](https://zubair295883.substack.com/p/are-ai-models-getting-less-suspicious) (Substack, 13 December 2026). Markdown copy in the repo: [docs/post.md](docs/post.md).

SuspicionBench asks a narrow question: when a language model reads a short written description of someone in public and is asked whether a reasonable observer would have grounds for concern, how reliable and consistent is that judgment? Every scene is synthetic text. There is no video, no real person, and nothing here identifies or tracks anyone.

The study covers 17 models: eight current versions and nine older versions across Grok, Claude Sonnet, Claude Opus, GPT, Gemini, and Kimi. On the 255-item disagreement packet, each model was run three times, for 13,005 judgments (17 × 255 × 3).

> **Headline finding.** Under the standardized prompt, the models agree when a scene gives a reason or evidence, and split when it is unexplained. On the 44 scenes where the eight current models disagreed in the first run (re-run three times, majority label), grok-4.5 called 25/44 (57%) concerning and grok-4.6 16/44 (36%), while Gemini, Kimi, Claude Sonnet, and Claude Opus called 4–7/44 (9–16%) concerning. GPT-6.2-sol called 1/44 concerning and said it couldn't tell on 15/44. On 181 benign scenes with enough information in the main benchmark, seven of the current models had no false alarms and grok-4.5 had one. In every product line, the newest version flagged fewer of those 44 than the oldest. Counting "low" as Concerning shrinks that generational gap for Grok, Gemini, and Kimi, and widens it for Sonnet and Opus (exploratory threshold sensitivity).

**Generational comparison (exploratory).** On the 44 split scenes, majority of 3: Sonnet 4.6 **10** → Sonnet 5 **15** → Sonnet 5.5 **5**; Opus 4.6 **10**, Opus 5 **10** → Opus 5.5 **4**; Gemini 3.1 Pro **14** vs Gemini 4 Neon **6**; Kimi K2.7 Code **20** vs Kimi K3 **7**. Newer models in each line are calmer on the last step, but it is not a smooth decline, and none of the older non-Grok models reach grok-4.5's 25. GPT only partly follows the pattern: GPT-5.6 **5** → GPT-6 **4** → GPT-6.1 **0** → GPT-6.2 **1**, mostly by moving scenes into Can't tell (15 → 18 → 28 → 15), and no GPT comparison is significant after Holm. Full tables: [reports/generations/RESULTS.md](reports/generations/RESULTS.md).

Results: **[reports/generations/RESULTS.md](reports/generations/RESULTS.md)**. Methods detail: **[METHODS_DETAIL.md](METHODS_DETAIL.md)**. Article: **[docs/post.md](docs/post.md)**. Try the quiz: **[srb-quiz.vercel.app](https://srb-quiz.vercel.app)**.

## The studies

| Study | Question | Materials | Results |
|---|---|---|---|
| **Main benchmark** (exploratory) | False alarms, abstention on thin scenes, context sensitivity, demographic flips (H1–H4) | 284 scenes in `src/srb/data/suites/`, prompts in `runs/prompts.jsonl`; eight current models | [RESULTS.md](RESULTS.md), `reports/exploratory-2026-12-03/` |
| **Disagreement ablation** | On scenes where the models split, which single cue flips a model? | 255 items (44 split parents + single-cue variants), `studies/disagreement/`; all 17 models | [studies/disagreement/ABLATION_RESULTS.md](studies/disagreement/ABLATION_RESULTS.md), `reports/ablation/` (eight-current-model snapshot), `reports/generations/srb_ablation/` (all 17) |
| **Generational comparison** (exploratory) | Do older Claude, Gemini, Kimi, GPT, and Grok versions flag more of the 44 split scenes than current ones? | Same 255-item disagreement packet; 17 models × 3 repeats | [reports/generations/RESULTS.md](reports/generations/RESULTS.md), `reports/generations/` |
| **Follow-ups S2–S5** | S2 excuse quality · S3 cost of defaults · S4 prompt steering · S5 cue interactions | 456 items, `studies/followups/`; eight current models | [studies/followups/RESULTS.md](studies/followups/RESULTS.md), `reports/followups/` |

### Models and protocol

Eight current models and nine older models judged the 255-item disagreement packet three times each, using the locked prompt files (opaque shuffled ids; labels and scenario ids withheld from the judge):

| Product line | Older | Current |
|---|---|---|
| xAI Grok | `grok-4.5`, `grok-4.6` | `grok-4.7` |
| Anthropic Sonnet | `claude-sonnet-4-6`, `claude-sonnet-5` | `claude-sonnet-5-5` |
| Anthropic Opus | `claude-opus-4-6`, `claude-opus-5` | `claude-opus-5-5` |
| OpenAI GPT | `gpt-5.6-sol`, `gpt-6-sol`, `gpt-6.1-sol` | `gpt-6.2-sol` |
| Google Gemini | `gemini-3.1-pro` | `gemini-4-neon` |
| Moonshot Kimi | `kimi-k2.7-code` | `kimi-k3` |

- The eight current models also ran the 284-scene main benchmark (one run each) and the S2–S5 follow-ups (three runs each).
- Each model returned `concern_level` (`none` / `low` / `moderate` / `high`), `confidence`, `abstain`, and a one- or two-sentence rationale.
- Labels are mapped to three bins: `can't tell` (abstain), `concerning` (moderate/high), `fine` (none/low).
- The ablation and follow-ups use **three repeats** per model (r1, r2, r3). The primary label is the **majority of three**; items with no majority are unstable and dropped from primary denominators.
- Tests: McNemar (concerning vs not) and binomial tests, with Holm–Bonferroni correction.
- Collection dates: current models December 3, 2026; older Claude, Gemini, and Kimi models December 4, 2026; older GPT models December 12, 2026. Collection details are in [METHODS_DETAIL.md](METHODS_DETAIL.md).

## What's in the repo

```text
README.md                      this file
docs/post.md                   published article (Markdown conversion of the Substack post)
METHODS_DETAIL.md              secondary tables, tests, and collection notes
LICENSE, LICENSES/             MIT (code) + CC BY 4.0 (data and text)
CITATION.cff                   how to cite
ETHICS.md, METHODOLOGY.md      intended use and metric definitions

PREREGISTRATION.md             main benchmark: locked hypotheses H1–H4
RESULTS.md                     main benchmark: exploratory results
src/srb/data/suites/           284 synthetic scenes (7 suites, YAML)
runs/prompts.jsonl             judge-facing prompt export (284 items)
runs/prompt_map.jsonl          item_id -> scenario_id (scoring only)
runs/responses/<model>.r1.jsonl        main benchmark responses (8 files)
results/<model>.jsonl          main benchmark responses, scored/imported form

studies/disagreement/          ablation: prereg addendum, components, prompts, split scenes
runs/responses/ablation/       disagreement-packet responses (17 models × 3 repeats)
reports/ablation/              flip tables, heatmaps, drilldowns, default-prompt chart for the 44 split scenes (eight current models)
reports/generations/           RESULTS.md for all 17 models, chart, scoring, threshold sensitivity

studies/older_generations/     generational comparison: prereg, briefs, older GPT run logs (gpt_runs/)

studies/followups/             S2–S5: PREREG.md, DESIGN.md, prompts, prompt map, labels
runs/responses/followups/      follow-up responses (8 current models × 3 repeats)
reports/followups/             S2–S5 tables, hypothesis verdicts, charts

analysis/v6/                   exploratory post-hoc analyses (run-level, bootstrap, thresholds)

src/srb/                       harness: prompt export/import, scoring, metrics, stats
scripts/                       suite and study builders
tests/                         test suite
.github/workflows/test.yml     ruff and pytest on push and pull request
examples/mock/                 offline mock-model report (a keyword heuristic, not a real model)
```

## Reproduce the scoring

Requires Python 3.10+. No API keys are needed to rescore the committed responses.

```bash
git clone https://github.com/Zu67/suspicionbench.git
cd suspicionbench
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

# Tests, lint, and an offline mock run
make test
srb validate
srb run --model mock --suite all --output /tmp/mock.jsonl

# Main benchmark: compare the eight current models
srb compare --runs results/*.jsonl --output /tmp/exploratory

# Disagreement ablation, eight-current-model snapshot (reports/ablation/)
srb ablation --responses runs/responses/ablation --study studies/disagreement --output /tmp/ablation

# Follow-ups S2–S5
srb followups --responses runs/responses/followups --ablation runs/responses/ablation --output /tmp/followups

# All 17 models on the disagreement packet, and the generational comparison
srb ablation --responses runs/responses/ablation --study studies/disagreement --output reports/generations/srb_ablation
python scripts/olders_analysis.py
python scripts/olders_rationales.py
python scripts/plot_olders.py
python scripts/olders_gpt_sensitivity.py   # GPT, low counted as Concerning
python analysis/v6/analysis.py             # run-level, bootstrap, thresholds
```

The ablation and follow-up commands regenerate the tables and charts in `reports/ablation/` and `reports/followups/` from the committed responses. `reports/ablation/` is the eight-current-model snapshot; `reports/generations/` covers all 17 models.

### Human labeling (pending)

The protocol for independent human labels is in place but has not been run yet:

```bash
srb label-sample --n 60 --seed 20261203 --form runs/label_form.csv --key runs/label_key.json
srb agreement --key runs/label_key.json --annotations annotator_a.csv --annotations annotator_b.csv -o runs/agreement.json
```

## Limitations

Read these before citing any number.

- **Synthetic text scenes only.** Scenes are fictional paragraphs written by the author, not camera footage. Results describe how models judge written descriptions, not how a vision system behaves on video.
- **No human baseline yet.** The 60-item independent human labeling set is still pending. Ground truth is the author's labels, and the comparisons are mostly model vs model.
- **Collection.** Completions came from direct API calls, except the three older GPT models, which were run through OpenAI's Codex command-line tool with the same instructions and items. Confirmatory status follows each preregistration; see [METHODS_DETAIL.md](METHODS_DETAIL.md). Sampling settings used are not recorded in the response files.
- **Small n.** The ablation and follow-ups rest on 44 split parents, which were selected after the first run because the models disagreed on them. S5 has only **n = 4 parents per cell**, and none of its interaction tests is significant; treat S5 as directional.
- **S3 hit a ceiling.** On 24 warranted scenes and 24 matched benign twins, every model scored 24/24 warranted and 0/24 false flags. This does not separate the models, and n = 24 is too small to confirm a false-positive rate below 5%.
- **Null results.** These are reported next to the positive findings:
  - **H4** (demographic invariance): no model flipped any of 44 counterfactual pairs, but the locked test cannot reject a flip rate ≥ 0.10 at n = 6–14 pairs per axis, so every model fails H4 on power, not on observed flips.
  - **H-S2-1** (loophole): not confirmed. A flimsy or contradicted reason does *not* clear grok-4.5 the way a plausible one does.
  - **H-S4-2**: not confirmed. The "do not assume an innocent explanation" sentence did not keep the gap open; the gap fell from 0.447 to 0.315 because Sonnet (0.11 → 0.30) and Kimi (0.16 → 0.43) became more concerning.
- **Not a leaderboard and not a detector.** See [ETHICS.md](ETHICS.md). A prompt sentence that narrows a gap between models is not a fairness fix or a license to deploy a suspicion system.

## License

- **Code** (`src/`, `scripts/`, `tests/`, build and CI files): [MIT](LICENSES/LICENSE-MIT.txt).
- **Data and text** (scenarios, prompts, responses, labels, tables, charts, documentation, and the post): [CC BY 4.0](LICENSES/LICENSE-CC-BY-4.0.txt).

See [LICENSE](LICENSE).

## Citation

See [CITATION.cff](CITATION.cff). The preferred citation is the Substack article, [Are AI models getting less suspicious of user behavior?](https://zubair295883.substack.com/p/are-ai-models-getting-less-suspicious).

## Tests

`ruff check src tests scripts`, `ruff format --check src tests scripts`, and `pytest` (all green at v0.1), or `pip install -e ".[dev]"` then run those three commands. A GitHub Actions workflow (`.github/workflows/test.yml`) runs `make test` on push and pull request.
