# Disagreement ablation

Analysis class: **exploratory-confirmatory hybrid**.

Parents: 44. Variants: 211.

Invalid models (parse-error rate > 0.1): none.

See `flip_table.md`, `flip_table.csv`, `heatmap.png`, `flip_heatmap.png`, `drilldowns.md`.

## Repeat instability (secondary)

| model | n_items | n_unstable | unstable rate | pairwise |
|---|---:|---:|---|---|
| claude-opus-5-5 | 255 | 0 | 0.000 | r1_r2=0.098, r1_r3=0.078, r2_r3=0.051 |
| claude-sonnet-5-5 | 255 | 0 | 0.000 | r1_r2=0.102, r1_r3=0.067, r2_r3=0.051 |
| gemini-4-neon | 255 | 1 | 0.004 | r1_r2=0.208, r1_r3=0.184, r2_r3=0.043 |
| gpt-6.2-sol | 255 | 2 | 0.008 | r1_r2=0.118, r1_r3=0.055, r2_r3=0.110 |
| grok-4.5 | 255 | 2 | 0.008 | r1_r2=0.031, r1_r3=0.129, r2_r3=0.137 |
| grok-4.6 | 255 | 0 | 0.000 | r1_r2=0.067, r1_r3=0.031, r2_r3=0.051 |
| grok-4.7 | 255 | 3 | 0.012 | r1_r2=0.086, r1_r3=0.114, r2_r3=0.063 |
| kimi-k3 | 255 | 0 | 0.000 | r1_r2=0.078, r1_r3=0.055, r2_r3=0.071 |

## Secondary contrasts

- Grok vs Claude/Kimi (add recording/repetition/sensitive/night): n=42 grok rate=0.381 cohort=0.357 Δ=0.024 sign p=1.000
- GPT abstentions (remove duration/benign reason): n=11 gpt rate=0.182 others=0.182 Δ=0.000 sign p=1.000

