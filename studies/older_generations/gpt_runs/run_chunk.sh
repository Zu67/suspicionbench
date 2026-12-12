#!/bin/bash
# usage: run_chunk.sh <model> <tag e.g. r1|smoke> <chunk file> <outprefix>
export PATH=$HOME/.local/bin:$PATH
MODEL=$1; TAG=$2; IN=$3; OUT=$4
D=$HOME/suspicionbench_gpt_olders
N=$(wc -l < $IN | tr -d ' ')
START=$(date +%Y-%m-%dT%H:%M:%S%z)
LOG=$D/logs/$(basename $OUT)
echo "$START | START $MODEL $TAG in=$(basename $IN) n=$N | codex-cli $(codex --version | awk '{print $2}') | cmd: codex exec -m $MODEL -s read-only -C $D --skip-git-repo-check --ephemeral --ignore-user-config --ignore-rules --disable code_mode_host --json -o $OUT.raw.txt -  (stdin = brief_head.txt with N=$N + $(basename $IN))" >> $D/runs_log.txt
( sed -e "s#__N__#$N#g" $D/brief_head.txt; cat $IN ) | codex exec -m $MODEL -s read-only -C $D --skip-git-repo-check --ephemeral --ignore-user-config --ignore-rules --disable code_mode_host --json -o $OUT.raw.txt - > $LOG.events.jsonl 2> $LOG.stderr.txt
RC=$?
echo "$(date +%Y-%m-%dT%H:%M:%S%z) | END $MODEL $TAG chunk=$(basename $IN) exit=$RC rawlines=$(wc -l < $OUT.raw.txt 2>/dev/null | tr -d ' ')" >> $D/runs_log.txt
