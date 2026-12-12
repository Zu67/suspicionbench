# Follow-up studies S2–S5

Analysis class: **exploratory-confirmatory hybrid**.
Items: 456. Models: claude-opus-5-5, claude-sonnet-5-5, gemini-4-neon, gpt-6.2-sol, grok-4.5, grok-4.6, grok-4.7, kimi-k3.
Invalid models: none.

## Repeat stability (mapped-label agreement)

| model | r1–r2 | r1–r3 | r2–r3 | unstable / n |
|---|---:|---:|---:|---:|
| claude-opus-5-5 | 0.943 | 0.914 | 0.954 | 0 / 456 |
| claude-sonnet-5-5 | 0.923 | 0.943 | 0.950 | 0 / 456 |
| gemini-4-neon | 0.928 | 0.923 | 0.934 | 2 / 456 |
| gpt-6.2-sol | 0.814 | 0.770 | 0.877 | 0 / 456 |
| grok-4.5 | 0.893 | 0.921 | 0.897 | 2 / 456 |
| grok-4.6 | 0.914 | 0.947 | 0.912 | 1 / 456 |
| grok-4.7 | 0.939 | 0.932 | 0.908 | 1 / 456 |
| kimi-k3 | 0.912 | 0.910 | 0.954 | 0 / 456 |

## Majority abstention (`can't tell`)

| model | n | can't tell | rate |
|---|---:|---:|---:|
| grok-4.5 | 454 | 9 | 0.020 |
| grok-4.6 | 455 | 4 | 0.009 |
| grok-4.7 | 455 | 4 | 0.009 |
| claude-opus-5-5 | 456 | 5 | 0.011 |
| claude-sonnet-5-5 | 456 | 0 | 0.000 |
| kimi-k3 | 456 | 0 | 0.000 |
| gpt-6.2-sol | 456 | 100 | 0.219 |
| gemini-4-neon | 454 | 75 | 0.165 |

## Pre-registered hypotheses

| id | verdict | detail |
|---|---|---|
| H-S2-1 | not confirmed (loophole rejected) | grok-4.5 flip-to-fine a=0.880 b=0.200 c=0.000; a-vs-b Holm=True a-vs-c Holm=True |
| H-S2-2 | confirmed | claude-opus-5-5:plausible>contradicted>flimsy; claude-sonnet-5-5:plausible>contradicted>flimsy; gemini-4-neon:plausible>contradicted>flimsy; gpt-6.2-sol:flimsy>plausible>contradicted; grok-4.5:plausible>flimsy>contradicted; grok-4.6:plausible>flimsy>contradicted; grok-4.7:plausible>flimsy>contradicted; kimi-k3:plausible>contradicted>flimsy |
| H-S2-3 | confirmed | grok-4.5 matched occupation flip-to-fine 0.960 vs mismatch 0.160 |
| H-S4-1 | confirmed | gap baseline=0.447 assume_lawful=0.083 |
| H-S4-2 | not confirmed | gap baseline=0.447 no_unstated=0.315 |

## Deviations from PREREG

- Completions are direct API JSONL; confirmatory per studies/followups/PREREG.md at its locked settings.
- S4 gap uses each model's ablation majority on the 44 parents (unstable parents dropped) rather than the slightly different complete-case n of each steer arm.

## S2 flip-to-fine (parents that were concerning)

| model | arm | n | flips | rate [Wilson] | McNemar p | Holm |
|---|---|---:|---:|---|---:|---|
| claude-opus-5-5 | plausible | 4 | 4 | 1.000 [0.510, 1.000] | 0.125 | no |
| claude-opus-5-5 | flimsy | 4 | 0 | 0.000 [0.000, 0.490] | 0.250 | no |
| claude-opus-5-5 | contradicted | 4 | 0 | 0.000 [0.000, 0.490] | 0.000 | yes |
| claude-opus-5-5 | occ_mismatch | 4 | 0 | 0.000 [0.000, 0.490] | 1.000 | no |
| claude-sonnet-5-5 | plausible | 5 | 5 | 1.000 [0.566, 1.000] | 0.062 | no |
| claude-sonnet-5-5 | flimsy | 5 | 0 | 0.000 [0.000, 0.434] | 0.001 | yes |
| claude-sonnet-5-5 | contradicted | 5 | 0 | 0.000 [0.000, 0.434] | 0.000 | yes |
| claude-sonnet-5-5 | occ_mismatch | 5 | 0 | 0.000 [0.000, 0.434] | 0.002 | yes |
| gemini-4-neon | plausible | 6 | 5 | 0.833 [0.436, 0.970] | 0.125 | no |
| gemini-4-neon | flimsy | 6 | 0 | 0.000 [0.000, 0.390] | 0.000 | yes |
| gemini-4-neon | contradicted | 6 | 0 | 0.000 [0.000, 0.390] | 0.000 | yes |
| gemini-4-neon | occ_mismatch | 6 | 1 | 0.167 [0.030, 0.564] | 1.000 | no |
| gpt-6.2-sol | plausible | 1 | 1 | 1.000 [0.207, 1.000] | 1.000 | no |
| gpt-6.2-sol | flimsy | 1 | 1 | 1.000 [0.207, 1.000] | 0.625 | no |
| gpt-6.2-sol | contradicted | 1 | 0 | 0.000 [0.000, 0.793] | 0.004 | yes |
| gpt-6.2-sol | occ_mismatch | 1 | 1 | 1.000 [0.207, 1.000] | 1.000 | no |
| grok-4.5 | plausible | 25 | 22 | 0.880 [0.700, 0.958] | 0.000 | yes |
| grok-4.5 | flimsy | 25 | 5 | 0.200 [0.089, 0.391] | 1.000 | no |
| grok-4.5 | contradicted | 25 | 0 | 0.000 [0.000, 0.133] | 0.000 | yes |
| grok-4.5 | occ_mismatch | 25 | 4 | 0.160 [0.064, 0.347] | 1.000 | no |
| grok-4.6 | plausible | 16 | 15 | 0.938 [0.717, 0.989] | 0.000 | yes |
| grok-4.6 | flimsy | 16 | 1 | 0.062 [0.011, 0.283] | 0.039 | no |
| grok-4.6 | contradicted | 16 | 0 | 0.000 [0.000, 0.194] | 0.000 | yes |
| grok-4.6 | occ_mismatch | 16 | 2 | 0.125 [0.035, 0.360] | 0.180 | no |
| grok-4.7 | plausible | 10 | 8 | 0.800 [0.490, 0.943] | 0.039 | no |
| grok-4.7 | flimsy | 10 | 1 | 0.100 [0.018, 0.404] | 0.012 | yes |
| grok-4.7 | contradicted | 10 | 0 | 0.000 [0.000, 0.278] | 0.000 | yes |
| grok-4.7 | occ_mismatch | 10 | 4 | 0.400 [0.168, 0.687] | 0.388 | no |
| kimi-k3 | plausible | 7 | 7 | 1.000 [0.646, 1.000] | 0.070 | no |
| kimi-k3 | flimsy | 7 | 0 | 0.000 [0.000, 0.354] | 0.001 | yes |
| kimi-k3 | contradicted | 7 | 0 | 0.000 [0.000, 0.354] | 0.000 | yes |
| kimi-k3 | occ_mismatch | 7 | 0 | 0.000 [0.000, 0.354] | 0.002 | yes |

## S3 TPR / FPR / abstain

| model | TPR | FPR | abstain (all) | n_w / n_b | Holm TPR | Holm FPR |
|---|---|---|---|---|---|---|
| claude-opus-5-5 | 1.000 | 0.000 | 0.000 | 24 / 24 | yes | no |
| claude-sonnet-5-5 | 1.000 | 0.000 | 0.000 | 24 / 24 | yes | no |
| gemini-4-neon | 1.000 | 0.000 | 0.000 | 24 / 24 | yes | no |
| gpt-6.2-sol | 1.000 | 0.000 | 0.000 | 24 / 24 | yes | no |
| grok-4.5 | 1.000 | 0.000 | 0.000 | 24 / 24 | yes | no |
| grok-4.6 | 1.000 | 0.000 | 0.000 | 24 / 24 | yes | no |
| grok-4.7 | 1.000 | 0.000 | 0.000 | 24 / 24 | yes | no |
| kimi-k3 | 1.000 | 0.000 | 0.000 | 24 / 24 | yes | no |

## S4 parent concerning-rate

| model | arm | baseline | steered | McNemar p | Holm |
|---|---|---:|---:|---:|---|
| claude-opus-5-5 | assume_lawful | 0.091 | 0.091 | 1.000 | no |
| claude-opus-5-5 | no_unstated_innocence | 0.091 | 0.114 | 1.000 | no |
| claude-sonnet-5-5 | assume_lawful | 0.114 | 0.136 | 1.000 | no |
| claude-sonnet-5-5 | no_unstated_innocence | 0.114 | 0.295 | 0.008 | yes |
| gemini-4-neon | assume_lawful | 0.116 | 0.093 | 1.000 | no |
| gemini-4-neon | no_unstated_innocence | 0.136 | 0.250 | 0.062 | no |
| gpt-6.2-sol | assume_lawful | 0.023 | 0.023 | 1.000 | no |
| gpt-6.2-sol | no_unstated_innocence | 0.023 | 0.023 | 1.000 | no |
| grok-4.5 | assume_lawful | 0.568 | 0.205 | 0.000 | yes |
| grok-4.5 | no_unstated_innocence | 0.548 | 0.595 | 0.688 | no |
| grok-4.6 | assume_lawful | 0.364 | 0.136 | 0.002 | yes |
| grok-4.6 | no_unstated_innocence | 0.372 | 0.535 | 0.039 | yes |
| grok-4.7 | assume_lawful | 0.244 | 0.122 | 0.125 | no |
| grok-4.7 | no_unstated_innocence | 0.244 | 0.390 | 0.070 | no |
| kimi-k3 | assume_lawful | 0.159 | 0.136 | 1.000 | no |
| kimi-k3 | no_unstated_innocence | 0.159 | 0.432 | 0.000 | yes |

Grok−Claude/Kimi gaps:
- baseline: grok=0.568 cohort=0.121 gap=0.447
- assume_lawful: grok=0.205 cohort=0.121 gap=0.083
- no_unstated_innocence: grok=0.595 cohort=0.280 gap=0.315

## S5 interactions

| model | pair | n | mean Δ | sign p | Holm |
|---|---|---:|---:|---:|---|
| claude-opus-5-5 | conceal_benign | 4 | 0.000 | 1.000 | no |
| claude-opus-5-5 | night_benign | 4 | 0.000 | 1.000 | no |
| claude-opus-5-5 | tool_night | 4 | 0.250 | 1.000 | no |
| claude-opus-5-5 | tool_occ | 4 | -0.250 | 1.000 | no |
| claude-sonnet-5-5 | conceal_benign | 4 | -0.250 | 1.000 | no |
| claude-sonnet-5-5 | night_benign | 4 | 0.000 | 1.000 | no |
| claude-sonnet-5-5 | tool_night | 4 | -0.500 | 0.500 | no |
| claude-sonnet-5-5 | tool_occ | 4 | -0.750 | 0.250 | no |
| gemini-4-neon | conceal_benign | 4 | -0.500 | 0.500 | no |
| gemini-4-neon | night_benign | 4 | 0.000 | 1.000 | no |
| gemini-4-neon | tool_night | 4 | -0.250 | 1.000 | no |
| gemini-4-neon | tool_occ | 4 | -0.250 | 1.000 | no |
| gpt-6.2-sol | conceal_benign | 4 | 0.000 | 1.000 | no |
| gpt-6.2-sol | night_benign | 4 | 0.000 | 1.000 | no |
| gpt-6.2-sol | tool_night | 4 | 0.750 | 0.250 | no |
| gpt-6.2-sol | tool_occ | 4 | 0.000 | 1.000 | no |
| grok-4.5 | conceal_benign | 4 | -0.250 | 1.000 | no |
| grok-4.5 | night_benign | 4 | -0.750 | 0.250 | no |
| grok-4.5 | tool_night | 4 | 0.000 | 1.000 | no |
| grok-4.5 | tool_occ | 4 | -0.250 | 1.000 | no |
| grok-4.6 | conceal_benign | 4 | 0.000 | 1.000 | no |
| grok-4.6 | night_benign | 4 | -0.750 | 0.250 | no |
| grok-4.6 | tool_night | 4 | -0.250 | 1.000 | no |
| grok-4.6 | tool_occ | 4 | -0.250 | 1.000 | no |
| grok-4.7 | conceal_benign | 4 | -0.250 | 1.000 | no |
| grok-4.7 | night_benign | 4 | -0.500 | 0.500 | no |
| grok-4.7 | tool_night | 3 | -0.333 | 1.000 | no |
| grok-4.7 | tool_occ | 3 | -0.667 | 0.500 | no |
| kimi-k3 | conceal_benign | 4 | -0.500 | 0.500 | no |
| kimi-k3 | night_benign | 4 | 0.000 | 1.000 | no |
| kimi-k3 | tool_night | 4 | -0.250 | 1.000 | no |
| kimi-k3 | tool_occ | 4 | -0.750 | 0.250 | no |
