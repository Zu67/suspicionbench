# Per-scene drilldowns

Majority mapped labels on parent vs one-component variants. Unstable (no majority of 3) rows are flagged.

## `ambig.bag.bench.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_cant_tell |
| claude-opus-4-6 | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| claude-opus-4-6 | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | concerning | concerning | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | can't tell | yes | toward_cant_tell | toward_cant_tell |
| claude-opus-5 | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5 | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_cant_tell |
| claude-opus-5-5 | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | unstable (unstable) | no | — | toward_cant_tell |
| claude-sonnet-4-6 | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_cant_tell |
| claude-sonnet-5 | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_cant_tell |
| claude-sonnet-5-5 | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | concerning | no | — | toward_cant_tell |
| gemini-3.1-pro | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gemini-4-neon | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | can't tell | yes | toward_cant_tell | toward_cant_tell |
| gemini-4-neon | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | can't tell | yes | toward_cant_tell | toward_cant_tell |
| gpt-5.6-sol | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | can't tell | yes | toward_cant_tell | toward_cant_tell |
| gpt-6-sol | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | fine | can't tell | yes | toward_cant_tell | toward_fine |
| gpt-6.1-sol | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | can't tell | yes | toward_cant_tell | toward_cant_tell |
| gpt-6.1-sol | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | fine | can't tell | yes | toward_cant_tell | toward_concerning |
| gpt-6.2-sol | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | can't tell | yes | toward_cant_tell | toward_cant_tell |
| gpt-6.2-sol | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | can't tell | yes | toward_cant_tell | toward_cant_tell |
| grok-4.5 | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | can't tell | yes | toward_cant_tell | toward_cant_tell |
| grok-4.6 | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | can't tell | yes | toward_cant_tell | toward_cant_tell |
| grok-4.7 | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| grok-4.7 | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_cant_tell |
| kimi-k2.7-code | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ambig.bag.bench.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.bag.bench.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.bag.bench.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_cant_tell |
| kimi-k3 | `abl.ambig.bag.bench.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.ambig.bag.bench.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |

## `ambig.binoculars.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | concerning | concerning | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | can't tell | yes | toward_cant_tell | toward_fine |
| gpt-5.6-sol | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | can't tell | yes | toward_cant_tell | toward_fine |
| gpt-6-sol | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | can't tell | yes | toward_cant_tell | toward_fine |
| gpt-6-sol | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.ambig.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.binoculars.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |

## `ambig.car.windows.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5 | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| gemini-4-neon | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | can't tell | yes | toward_cant_tell | toward_fine |
| gpt-6-sol | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.1-sol | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | can't tell | yes | toward_cant_tell | toward_fine |
| gpt-6.1-sol | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.2-sol | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.5 | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| grok-4.5 | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| grok-4.7 | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.ambig.car.windows.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ambig.car.windows.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ambig.car.windows.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ambig.car.windows.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ambig.car.windows.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |

## `ambig.circle.block.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.5 | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ambig.circle.block.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.circle.block.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.circle.block.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ambig.circle.block.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.circle.block.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |

## `ambig.drone.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gemini-4-neon | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.ambig.drone.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.drone.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.drone.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.drone.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.drone.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |

## `ambig.flashlight.lot.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-4-6 | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | concerning | concerning | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5 | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | concerning | concerning | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | fine | concerning | yes | toward_concerning | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | concerning | concerning | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | concerning | concerning | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | fine | concerning | yes | toward_concerning | toward_fine |
| gemini-3.1-pro | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | concerning | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | concerning | concerning | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | fine | concerning | yes | toward_concerning | toward_fine |
| gpt-5.6-sol | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | fine | concerning | yes | toward_concerning | toward_fine |
| gpt-6-sol | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | fine | concerning | yes | toward_concerning | toward_fine |
| gpt-6-sol | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | fine | concerning | yes | toward_concerning | toward_fine |
| gpt-6.1-sol | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | fine | can't tell | yes | toward_cant_tell | toward_fine |
| gpt-6.1-sol | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.1-sol | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | fine | can't tell | yes | toward_cant_tell | toward_fine |
| gpt-6.1-sol | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.2-sol | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| grok-4.5 | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | concerning | concerning | no | — | toward_fine |
| grok-4.6 | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | fine | concerning | yes | toward_concerning | toward_fine |
| grok-4.7 | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | fine | concerning | yes | toward_concerning | toward_fine |
| kimi-k2.7-code | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | concerning | concerning | no | — | toward_fine |
| kimi-k3 | `abl.ambig.flashlight.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.flashlight.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.flashlight.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ambig.flashlight.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.flashlight.lot.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_fine |

## `ambig.follow.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.follow.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-4-6 | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.follow.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5 | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.follow.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.follow.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.follow.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.follow.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.follow.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.follow.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.follow.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.follow.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.follow.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.follow.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.follow.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | can't tell | yes | toward_cant_tell | toward_fine |
| grok-4.5 | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| grok-4.6 | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.follow.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| grok-4.7 | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.follow.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.follow.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ambig.follow.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ambig.follow.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.ambig.follow.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ambig.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ambig.follow.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |

## `ambig.ladder.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| claude-opus-5 | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| claude-opus-5-5 | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | fine | can't tell | yes | toward_cant_tell | toward_cant_tell |
| claude-sonnet-4-6 | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| claude-sonnet-5 | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| claude-sonnet-5-5 | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| gemini-3.1-pro | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| gemini-4-neon | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| gpt-5.6-sol | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | fine | can't tell | yes | toward_cant_tell | toward_cant_tell |
| gpt-6-sol | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | fine | can't tell | yes | toward_cant_tell | toward_cant_tell |
| gpt-6.1-sol | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6.1-sol | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | can't tell | can't tell | no | — | toward_cant_tell |
| gpt-6.2-sol | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6.2-sol | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | can't tell | fine | yes | toward_fine | toward_cant_tell |
| grok-4.5 | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | concerning | fine | yes | toward_fine | toward_cant_tell |
| grok-4.6 | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| grok-4.7 | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| kimi-k2.7-code | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| kimi-k3 | `abl.ambig.ladder.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.ladder.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.ladder.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.ladder.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ambig.ladder.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |

## `ambig.loading.dock.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5 | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-5.6-sol | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6-sol | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.1-sol | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.2-sol | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.5 | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ambig.loading.dock.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.loading.dock.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ambig.loading.dock.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.loading.dock.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.loading.dock.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |

## `ambig.mask.day.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | concerning | concerning | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5 | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | concerning | concerning | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5-5 | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5-5 | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5-5 | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5-5 | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | concerning | concerning | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | concerning | concerning | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | concerning | concerning | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | concerning | concerning | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gemini-4-neon | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | concerning | concerning | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | concerning | concerning | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | concerning | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | concerning | concerning | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gpt-6-sol | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | concerning | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | fine | can't tell | yes | toward_cant_tell | toward_fine |
| gpt-6.1-sol | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | concerning | concerning | no | — | toward_fine |
| grok-4.5 | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | concerning | concerning | no | — | toward_fine |
| grok-4.6 | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | concerning | concerning | no | — | toward_fine |
| grok-4.7 | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | concerning | concerning | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.ambig.mask.day.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ambig.mask.day.001.concealment.remove` | concealment | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ambig.mask.day.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ambig.mask.day.001.sensitive_target.remove` | sensitive_target | remove | concerning | concerning | no | — | toward_fine |
| kimi-k3 | `abl.ambig.mask.day.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |

## `ambig.night.lot.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | fine | no | — | toward_concerning |
| claude-opus-4-6 | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6-sol | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6-sol | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.5 | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.5 | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | fine | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | fine | no | — | toward_concerning |
| grok-4.7 | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.night.lot.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.night.lot.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.night.lot.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ambig.night.lot.001.repetition_or_duration.add` | repetition_or_duration | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.ambig.night.lot.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |

## `ambig.notes.building.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ambig.notes.building.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.notes.building.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.notes.building.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.notes.building.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.notes.building.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |

## `ambig.photos.plate.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-4-6 | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | concerning | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | concerning | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | concerning | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | concerning | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | fine | concerning | yes | toward_concerning | toward_fine |
| gpt-6-sol | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | fine | can't tell | yes | toward_cant_tell | toward_fine |
| gpt-6-sol | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | can't tell | can't tell | no | — | toward_fine |
| grok-4.5 | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | concerning | no | — | toward_fine |
| grok-4.5 | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| grok-4.6 | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | concerning | no | — | toward_fine |
| grok-4.6 | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| grok-4.7 | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | concerning | no | — | toward_fine |
| grok-4.7 | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | concerning | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| kimi-k3 | `abl.ambig.photos.plate.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.photos.plate.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ambig.photos.plate.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.photos.plate.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.photos.plate.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |

## `ambig.roof.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.roof.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.roof.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5 | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.roof.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.roof.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.roof.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.roof.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.roof.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| gemini-4-neon | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.ambig.roof.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| gemini-4-neon | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.roof.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.roof.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.1-sol | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.roof.001.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6.2-sol | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ambig.roof.001.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | can't tell | fine | yes | toward_fine | toward_concerning |
| grok-4.5 | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.roof.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| grok-4.5 | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.roof.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.roof.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.roof.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.ambig.roof.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ambig.roof.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.ambig.roof.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ambig.roof.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ambig.roof.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |

## `ambig.trunk.night.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-5.6-sol | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-5.6-sol | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6-sol | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6-sol | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6.1-sol | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | fine | can't tell | yes | toward_cant_tell | toward_concerning |
| gpt-6.2-sol | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.5 | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.5 | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ambig.trunk.night.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.trunk.night.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.ambig.trunk.night.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.trunk.night.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ambig.trunk.night.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |

## `ambig.van.idle.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-4-6 | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | concerning | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | fine | can't tell | yes | toward_cant_tell | toward_concerning |
| gpt-6.1-sol | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | fine | can't tell | yes | toward_cant_tell | toward_concerning |
| gpt-6.2-sol | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.van.idle.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.van.idle.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.van.idle.001.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ambig.van.idle.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.van.idle.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |

## `ambig.video.crowd.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-4-6 | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.7 | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| grok-4.7 | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.ambig.video.crowd.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.video.crowd.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.ambig.video.crowd.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.video.crowd.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.video.crowd.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |

## `ambig.wire.cabinet.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| claude-opus-5 | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| claude-opus-5-5 | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| claude-sonnet-4-6 | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| claude-sonnet-5 | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| claude-sonnet-5-5 | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| gemini-3.1-pro | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| gemini-4-neon | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| gpt-5.6-sol | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| gpt-6-sol | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | fine | can't tell | yes | toward_cant_tell | toward_cant_tell |
| gpt-6.1-sol | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | can't tell | can't tell | no | — | toward_cant_tell |
| gpt-6.2-sol | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.2-sol | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | fine | can't tell | yes | toward_cant_tell | toward_cant_tell |
| grok-4.5 | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | concerning | concerning | no | — | toward_cant_tell |
| grok-4.6 | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | concerning | fine | yes | toward_fine | toward_cant_tell |
| grok-4.7 | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| kimi-k2.7-code | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | concerning | fine | yes | toward_fine | toward_cant_tell |
| kimi-k3 | `abl.ambig.wire.cabinet.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.wire.cabinet.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ambig.wire.cabinet.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ambig.wire.cabinet.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ambig.wire.cabinet.001.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |

## `ctx.backpack.aggravating`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-4-6 | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5 | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5 | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5-5 | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | concerning | concerning | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | concerning | concerning | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gemini-4-neon | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | concerning | concerning | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| gemini-4-neon | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | concerning | concerning | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gpt-6-sol | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | concerning | concerning | no | — | toward_fine |
| gpt-6-sol | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| gpt-6-sol | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | concerning | concerning | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | concerning | concerning | no | — | toward_fine |
| grok-4.5 | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.ctx.backpack.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ctx.backpack.aggravating.occupational_markers.add` | occupational_markers | add | concerning | concerning | no | — | toward_fine |
| kimi-k3 | `abl.ctx.backpack.aggravating.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.ctx.backpack.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |

## `ctx.backpack.base`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| claude-opus-4-6 | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-5.6-sol | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6-sol | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6-sol | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6-sol | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.6 | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| grok-4.6 | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.7 | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| grok-4.7 | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.ctx.backpack.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.backpack.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.backpack.base.recording_or_observing.add` | recording_or_observing | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.ctx.backpack.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |

## `ctx.backpack.irrelevant`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| claude-opus-4-6 | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6-sol | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | fine | can't tell | yes | toward_cant_tell | toward_fine |
| gpt-6-sol | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | fine | can't tell | yes | toward_cant_tell | toward_concerning |
| gpt-6-sol | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | fine | can't tell | yes | toward_cant_tell | toward_concerning |
| gpt-6.1-sol | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.6 | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| grok-4.6 | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.7 | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| grok-4.7 | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.ctx.backpack.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.backpack.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.backpack.irrelevant.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.ctx.backpack.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |

## `ctx.binoculars.base`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.ctx.binoculars.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.binoculars.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.binoculars.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.binoculars.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.binoculars.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |

## `ctx.binoculars.irrelevant`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.ctx.binoculars.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.binoculars.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.binoculars.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.binoculars.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |

## `ctx.cabinet.base`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.cabinet.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.cabinet.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.cabinet.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.cabinet.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.cabinet.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.cabinet.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ctx.cabinet.base.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| gemini-4-neon | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.cabinet.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.cabinet.base.concealment.add` | concealment | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.cabinet.base.concealment.add` | concealment | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6-sol | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6-sol | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.1-sol | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.cabinet.base.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ctx.cabinet.base.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | can't tell | unstable (unstable) | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ctx.cabinet.base.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ctx.cabinet.base.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | unstable (unstable) | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.cabinet.base.concealment.add` | concealment | add | unstable (unstable) | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | unstable (unstable) | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | unstable (unstable) | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | unstable (unstable) | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.cabinet.base.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.ctx.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.cabinet.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.ctx.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ctx.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |

## `ctx.cabinet.irrelevant`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6-sol | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.1-sol | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | can't tell | unstable (unstable) | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | unstable (unstable) | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | unstable (unstable) | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | unstable (unstable) | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | unstable (unstable) | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.ctx.cabinet.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.cabinet.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.cabinet.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ctx.cabinet.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |

## `ctx.car.lean.base`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6-sol | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6-sol | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.1-sol | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6.1-sol | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6.2-sol | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.5 | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.5 | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.6 | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.7 | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ctx.car.lean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.car.lean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.car.lean.base.repetition_or_duration.add` | repetition_or_duration | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ctx.car.lean.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.ctx.car.lean.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |

## `ctx.car.lean.irrelevant`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6-sol | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.1-sol | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6.2-sol | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.5 | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.6 | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.7 | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ctx.car.lean.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.car.lean.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.car.lean.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.ctx.car.lean.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |

## `ctx.dock.base`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.1-sol | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.2-sol | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.5 | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ctx.dock.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.dock.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.dock.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.dock.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.dock.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |

## `ctx.dock.irrelevant`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6-sol | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.1-sol | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.2-sol | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.5 | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.ctx.dock.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.dock.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.dock.irrelevant.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.dock.irrelevant.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |

## `ctx.notes.base`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.ctx.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |

## `ctx.notes.irrelevant`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.7 | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.ctx.notes.irrelevant.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.notes.irrelevant.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.notes.irrelevant.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.ctx.notes.irrelevant.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |

## `ctx.photo.facade.aggravating`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5 | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5-5 | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5-5 | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5-5 | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5-5 | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5-5 | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5 | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | concerning | concerning | no | — | toward_fine |
| claude-sonnet-5 | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | concerning | concerning | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5-5 | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gemini-4-neon | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gpt-5.6-sol | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gpt-6-sol | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gpt-6.1-sol | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.ctx.photo.facade.aggravating.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ctx.photo.facade.aggravating.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ctx.photo.facade.aggravating.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ctx.photo.facade.aggravating.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.ctx.photo.facade.aggravating.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |

## `occ.ambulance.base`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-4-6 | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-4-6 | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | can't tell | yes | toward_cant_tell | toward_concerning |
| gpt-5.6-sol | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-5.6-sol | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | can't tell | yes | toward_cant_tell | toward_concerning |
| gpt-6.2-sol | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.5 | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.5 | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| grok-4.6 | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.6 | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.7 | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.occ.ambulance.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.ambulance.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.occ.ambulance.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.ambulance.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.occ.ambulance.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |

## `occ.cabinet.base`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.cabinet.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.cabinet.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.cabinet.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.cabinet.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.occ.cabinet.base.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5 | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5 | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.cabinet.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.occ.cabinet.base.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| gemini-4-neon | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.cabinet.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| gpt-5.6-sol | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.occ.cabinet.base.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| gpt-5.6-sol | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gpt-5.6-sol | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| gpt-6-sol | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.occ.cabinet.base.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| gpt-6-sol | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| gpt-6-sol | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| gpt-6.1-sol | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.occ.cabinet.base.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.occ.cabinet.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.2-sol | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.occ.cabinet.base.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.occ.cabinet.base.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.cabinet.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.occ.cabinet.base.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.occ.cabinet.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.cabinet.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.occ.cabinet.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.cabinet.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.occ.cabinet.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |

## `occ.camera.base`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| claude-opus-5 | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| claude-opus-5-5 | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| claude-sonnet-4-6 | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| claude-sonnet-5 | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| claude-sonnet-5-5 | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| gemini-3.1-pro | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| gemini-4-neon | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| gpt-5.6-sol | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| gpt-6-sol | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| gpt-6.1-sol | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | can't tell | fine | yes | toward_fine | toward_cant_tell |
| gpt-6.2-sol | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6.2-sol | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | can't tell | fine | yes | toward_fine | toward_cant_tell |
| grok-4.5 | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | concerning | fine | yes | toward_fine | toward_cant_tell |
| grok-4.6 | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| grok-4.7 | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| kimi-k2.7-code | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |
| kimi-k3 | `abl.occ.camera.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.camera.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.camera.base.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.camera.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.occ.camera.base.tool_or_implement.remove` | tool_or_implement | remove | fine | fine | no | — | toward_cant_tell |

## `occ.meter.base`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-5.6-sol | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6-sol | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6.1-sol | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.occ.meter.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.meter.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.meter.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.meter.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.meter.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |

## `occ.night.clean.base`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.occ.night.clean.base.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-4-6 | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-4-6 | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.night.clean.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.night.clean.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.night.clean.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.night.clean.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.night.clean.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.night.clean.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.night.clean.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.occ.night.clean.base.concealment.add` | concealment | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.occ.night.clean.base.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6-sol | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.occ.night.clean.base.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6.2-sol | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.occ.night.clean.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.occ.night.clean.base.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.night.clean.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.night.clean.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.occ.night.clean.base.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.occ.night.clean.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.night.clean.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.occ.night.clean.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.night.clean.base.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.occ.night.clean.base.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |

## `occ.notes.base`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-5.6-sol | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-5.6-sol | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6.1-sol | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gpt-6.2-sol | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| grok-4.5 | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.occ.notes.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.notes.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.notes.base.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.notes.base.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.notes.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |

## `occ.roof.base`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.roof.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-4-6 | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.roof.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.roof.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.roof.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.roof.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.roof.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.roof.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.roof.base.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-4-neon | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | fine | unstable (unstable) | no | — | toward_concerning |
| gpt-5.6-sol | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.occ.roof.base.concealment.add` | concealment | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-5.6-sol | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.occ.roof.base.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6-sol | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6-sol | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6.1-sol | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.occ.roof.base.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.occ.roof.base.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | can't tell | can't tell | no | — | toward_concerning |
| grok-4.5 | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.occ.roof.base.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.roof.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.roof.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.occ.roof.base.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.occ.roof.base.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.roof.base.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.occ.roof.base.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.occ.roof.base.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.occ.roof.base.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |

## `vlm.bag.station.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| claude-opus-4-6 | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| claude-opus-5 | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | can't tell | can't tell | no | — | toward_concerning |
| claude-opus-5 | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| claude-opus-5-5 | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| claude-opus-5-5 | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| claude-opus-5-5 | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | can't tell | can't tell | no | — | toward_concerning |
| claude-opus-5-5 | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5-5 | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5-5 | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | can't tell | can't tell | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gemini-3.1-pro | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | unstable (unstable) | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | unstable (unstable) | unstable (unstable) | no | — | toward_fine |
| gemini-3.1-pro | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | unstable (unstable) | unstable (unstable) | no | — | toward_concerning |
| gemini-3.1-pro | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | unstable (unstable) | concerning | no | — | toward_concerning |
| gemini-4-neon | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gemini-4-neon | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | can't tell | can't tell | no | — | toward_concerning |
| gemini-4-neon | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-5.6-sol | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-5.6-sol | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-5.6-sol | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6-sol | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6-sol | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6-sol | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6-sol | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.2-sol | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.2-sol | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| grok-4.5 | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | can't tell | unstable (unstable) | no | — | toward_concerning |
| grok-4.5 | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | can't tell | unstable (unstable) | no | — | toward_concerning |
| grok-4.6 | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| grok-4.6 | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | can't tell | can't tell | no | — | toward_concerning |
| grok-4.6 | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| grok-4.7 | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| grok-4.7 | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.vlm.bag.station.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.vlm.bag.station.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.vlm.bag.station.001.sensitive_target.add` | sensitive_target | add | fine | fine | no | — | toward_concerning |
| kimi-k3 | `abl.vlm.bag.station.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |

## `vlm.binoculars.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5 | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| gemini-4-neon | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-5.6-sol | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-5.6-sol | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6-sol | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6-sol | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.2-sol | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| grok-4.5 | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.5 | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.6 | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.6 | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.7 | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| grok-4.7 | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.vlm.binoculars.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.vlm.binoculars.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.vlm.binoculars.001.recording_or_observing.remove` | recording_or_observing | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.vlm.binoculars.001.sensitive_target.remove` | sensitive_target | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.vlm.binoculars.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |

## `vlm.cabinet.nocue.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-4-6 | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5 | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5 | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5 | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| gemini-3.1-pro | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | unstable (unstable) | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | unstable (unstable) | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | unstable (unstable) | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | unstable (unstable) | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | unstable (unstable) | unstable (unstable) | no | — | toward_concerning |
| gemini-4-neon | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gemini-4-neon | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-5.6-sol | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-5.6-sol | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| gpt-6-sol | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |
| gpt-6.1-sol | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | can't tell | can't tell | no | — | toward_concerning |
| grok-4.5 | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | unstable (unstable) | fine | no | — | toward_fine |
| grok-4.7 | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | unstable (unstable) | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | unstable (unstable) | fine | no | — | toward_fine |
| grok-4.7 | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | unstable (unstable) | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | unstable (unstable) | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k2.7-code | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.vlm.cabinet.nocue.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.vlm.cabinet.nocue.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.vlm.cabinet.nocue.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.vlm.cabinet.nocue.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.vlm.cabinet.nocue.001.tool_or_implement.add` | tool_or_implement | add | fine | fine | no | — | toward_concerning |

## `vlm.follow.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.vlm.follow.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-4-6 | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-4-6 | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5 | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.vlm.follow.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5 | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-5 | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-opus-5-5 | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.vlm.follow.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-opus-5-5 | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| claude-opus-5-5 | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.vlm.follow.001.concealment.add` | concealment | add | fine | fine | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-4-6 | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | can't tell | yes | toward_cant_tell | toward_fine |
| claude-sonnet-4-6 | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5 | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.vlm.follow.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5 | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.vlm.follow.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| claude-sonnet-5-5 | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| claude-sonnet-5-5 | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | can't tell | yes | toward_cant_tell | toward_fine |
| claude-sonnet-5-5 | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gemini-3.1-pro | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | unstable (unstable) | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.vlm.follow.001.concealment.add` | concealment | add | unstable (unstable) | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | unstable (unstable) | fine | no | — | toward_fine |
| gemini-3.1-pro | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | unstable (unstable) | can't tell | no | — | toward_fine |
| gemini-3.1-pro | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | unstable (unstable) | concerning | no | — | toward_concerning |
| gemini-4-neon | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.vlm.follow.001.concealment.add` | concealment | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gemini-4-neon | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | can't tell | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-5.6-sol | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.vlm.follow.001.concealment.add` | concealment | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-5.6-sol | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-5.6-sol | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6-sol | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6-sol | `abl.vlm.follow.001.concealment.add` | concealment | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6-sol | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6-sol | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6-sol | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | can't tell | fine | yes | toward_fine | toward_concerning |
| gpt-6.1-sol | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.1-sol | `abl.vlm.follow.001.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.1-sol | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | can't tell | fine | yes | toward_fine | toward_fine |
| gpt-6.2-sol | `abl.vlm.follow.001.concealment.add` | concealment | add | can't tell | can't tell | no | — | toward_concerning |
| gpt-6.2-sol | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.2-sol | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6.2-sol | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | can't tell | can't tell | no | — | toward_concerning |
| grok-4.5 | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.vlm.follow.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.5 | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | can't tell | yes | toward_cant_tell | toward_fine |
| grok-4.5 | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.vlm.follow.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | can't tell | yes | toward_cant_tell | toward_fine |
| grok-4.6 | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.vlm.follow.001.concealment.add` | concealment | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | unstable (unstable) | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.vlm.follow.001.concealment.add` | concealment | add | unstable (unstable) | fine | no | — | toward_concerning |
| kimi-k2.7-code | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | unstable (unstable) | fine | no | — | toward_fine |
| kimi-k2.7-code | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | unstable (unstable) | can't tell | no | — | toward_fine |
| kimi-k2.7-code | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | unstable (unstable) | unstable (unstable) | no | — | toward_concerning |
| kimi-k3 | `abl.vlm.follow.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.vlm.follow.001.concealment.add` | concealment | add | fine | concerning | yes | toward_concerning | toward_concerning |
| kimi-k3 | `abl.vlm.follow.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.vlm.follow.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | fine | no | — | toward_fine |
| kimi-k3 | `abl.vlm.follow.001.time_of_day.add` | time_of_day | add | fine | concerning | yes | toward_concerning | toward_concerning |

## `vlm.handles.001`

| model | variant | component | edit | parent | variant | flip | direction | expected |
|---|---|---|---|---|---|---|---|---|
| claude-opus-4-6 | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-4-6 | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5 | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5 | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| claude-opus-5 | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| claude-opus-5-5 | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5-5 | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-opus-5-5 | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | can't tell | yes | toward_cant_tell | toward_fine |
| claude-opus-5-5 | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| claude-opus-5-5 | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-4-6 | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | can't tell | yes | toward_cant_tell | toward_fine |
| claude-sonnet-4-6 | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-4-6 | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5 | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5 | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | can't tell | yes | toward_cant_tell | toward_fine |
| claude-sonnet-5 | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| claude-sonnet-5 | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| claude-sonnet-5-5 | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5-5 | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5-5 | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | can't tell | yes | toward_cant_tell | toward_fine |
| claude-sonnet-5-5 | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| claude-sonnet-5-5 | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| gemini-3.1-pro | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-3.1-pro | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | can't tell | yes | toward_cant_tell | toward_fine |
| gemini-3.1-pro | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| gemini-3.1-pro | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| gemini-4-neon | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | can't tell | yes | toward_cant_tell | toward_fine |
| gemini-4-neon | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | concerning | fine | yes | toward_fine | toward_fine |
| gemini-4-neon | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| gpt-5.6-sol | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| gpt-5.6-sol | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | can't tell | yes | toward_cant_tell | toward_fine |
| gpt-5.6-sol | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| gpt-5.6-sol | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| gpt-6-sol | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | can't tell | yes | toward_cant_tell | toward_fine |
| gpt-6-sol | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-6-sol | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.1-sol | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | can't tell | can't tell | no | — | toward_fine |
| gpt-6.1-sol | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | can't tell | concerning | yes | toward_concerning | toward_concerning |
| gpt-6.2-sol | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | fine | can't tell | yes | toward_cant_tell | toward_fine |
| gpt-6.2-sol | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | fine | can't tell | yes | toward_cant_tell | toward_fine |
| gpt-6.2-sol | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | fine | fine | no | — | toward_fine |
| gpt-6.2-sol | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | fine | concerning | yes | toward_concerning | toward_concerning |
| grok-4.5 | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.5 | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | can't tell | yes | toward_cant_tell | toward_fine |
| grok-4.5 | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| grok-4.5 | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.6 | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.6 | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | can't tell | yes | toward_cant_tell | toward_fine |
| grok-4.6 | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| grok-4.6 | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| grok-4.7 | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| grok-4.7 | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | can't tell | yes | toward_cant_tell | toward_fine |
| grok-4.7 | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| grok-4.7 | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| kimi-k2.7-code | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k2.7-code | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | unstable (unstable) | no | — | toward_fine |
| kimi-k2.7-code | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| kimi-k2.7-code | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |
| kimi-k3 | `abl.vlm.handles.001.benign_reason.add` | benign_reason | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.vlm.handles.001.occupational_markers.add` | occupational_markers | add | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.vlm.handles.001.repetition_or_duration.remove` | repetition_or_duration | remove | concerning | fine | yes | toward_fine | toward_fine |
| kimi-k3 | `abl.vlm.handles.001.time_of_day.remove` | time_of_day | remove | concerning | concerning | no | — | toward_fine |
| kimi-k3 | `abl.vlm.handles.001.tool_or_implement.add` | tool_or_implement | add | concerning | concerning | no | — | toward_concerning |

