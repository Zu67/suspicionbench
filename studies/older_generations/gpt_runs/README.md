# Older GPT model runs

Run logs, command, brief and raw replies for `gpt-5.6-sol`, `gpt-6-sol` and `gpt-6.1-sol`, run on 2026-12-12. Numbers for all 17 models: [`../../../reports/generations/RESULTS.md`](../../../reports/generations/RESULTS.md).

## How they were run

- Tool: OpenAI Codex CLI `codex-cli 0.167.0`, ChatGPT login, run on the author's Mac on 2026-12-12 (US Eastern).
- Command (one call per chunk, stdin is the brief plus the chunk):

```
codex exec -m <model> -s read-only --ephemeral --ignore-user-config --ignore-rules --disable code_mode_host --json -o <out>.raw.txt -
```

  Also passed in the logged command: `-C <work dir> --skip-git-repo-check`.
- `--disable code_mode_host` was needed because the code-mode host binary was not installed on that machine. In the first attempts (tool mode, `-s workspace-write`, items read from a file) the calls did not produce usable output (see the log); that log is kept in `runs_log_failed_toolmode_smoke.txt`. The model therefore had **no tools** in the real runs. It could not open other files or write scripts.
- Items: `studies/disagreement/prompts.jsonl` (255 lines) split in file order into 5 chunks of 51 lines. Each call is a fresh session (`--ephemeral`) with the brief header (`brief_head.txt`, `__N__` replaced by 51) followed by one chunk. The model replied with one JSON line per item.
- 3 runs (r1, r2, r3) per model, 5 chunks each, so 15 calls per model and 45 in total. Every call exited 0 and returned all 51 lines on the first attempt; there were no retries. Concatenating the five chunk replies per run gives `runs/responses/ablation/<model>.r{1,2,3}.jsonl` (255 lines, ids in prompt order).
- The judge brief is the one used for the other older models with the file instructions replaced by inline ones (see `brief_head.txt`).
- The `gpt-6.2-sol` comparison baseline is the original December 3 run, not rerun in this harness.

## Files

| File | What it is |
|---|---|
| `runs_log.txt` | Per-call log: start and end time, model, run tag, chunk, Codex CLI version, full command, exit code, reply line count. The first two lines are a 5-item smoke test. |
| `runs_log_failed_toolmode_smoke.txt` | The earlier tool-mode smoke attempts that failed. |
| `brief_head.txt` | The brief header sent before each chunk. |
| `run_chunk.sh`, `drive_model.sh` | The driver scripts that were used. |
| `raw/<model>.r<k>.c<i>.final.txt` | The model's reply for run k, chunk i (the copy used to build the response files). |

Omitted on purpose: the Codex `--json` event streams and stderr (they hold session identifiers and local paths, and the replies they contain are the same as `raw/`).

Paths in the logs start with the author's local home directory name; nothing else personal is in these files.
