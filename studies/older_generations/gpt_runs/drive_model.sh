#!/bin/bash
# usage: drive_model.sh <model>
D=$HOME/suspicionbench_gpt_olders
MODEL=$1
for R in r1 r2 r3; do
  for C in 0 1 2 3 4; do
    IN=$D/chunks/chunk_$C.jsonl
    N=$(wc -l < $IN | tr -d ' ')
    for ATTEMPT in 1 2 3; do
      OUT=$D/raw/$MODEL.$R.c$C.a$ATTEMPT
      $D/run_chunk.sh $MODEL $R $IN $OUT
      GOT=$(grep -c '^{"item_id"' $OUT.raw.txt 2>/dev/null)
      if [ "$GOT" = "$N" ]; then cp $OUT.raw.txt $D/raw/$MODEL.$R.c$C.final.txt; break; fi
      echo "$(date +%Y-%m-%dT%H:%M:%S%z) | RETRY $MODEL $R chunk=$C attempt=$ATTEMPT got=$GOT want=$N" >> $D/runs_log.txt
      sleep 5
    done
  done
done
echo "$(date +%Y-%m-%dT%H:%M:%S%z) | DONE $MODEL" >> $D/runs_log.txt
