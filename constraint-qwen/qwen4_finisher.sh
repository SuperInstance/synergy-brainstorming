#!/bin/bash
# QWEN4 finisher: watch for the Ollama pull to land, then mark readiness.
# Downloads NOTHING, trains NOTHING. The HF safetensors pull in
# QWEN4-PLAN.md section 2 is a deliberate pipe-costed step, not automated.
set -u
cd "$HOME/constraint-qwen" || exit 1
echo $$ > qwen4_finisher.pid
LOG=qwen4_finisher.log
echo "$(date -Is) finisher armed; polling ollama list every 600s, cap 72h" >> "$LOG"
for i in $(seq 1 432); do
  if ollama list 2>/dev/null | grep -qi '^qwen4'; then
    {
      echo "# QWEN4 READY — $(date -Is)"
      echo
      ollama list | grep -i qwen4
      echo
      echo "Next: QWEN4-PLAN.md section 1 (verify), then section 2 is a"
      echo "deliberate pipe-costed HF pull. Nothing auto-started."
    } > QWEN4-READY.md
    echo "$(date -Is) qwen4 present in ollama list; QWEN4-READY.md written; exiting" >> "$LOG"
    exit 0
  fi
  if [ $((i % 6)) -eq 0 ]; then
    echo "$(date -Is) still waiting (poll $i/432); run.log tail:" >> "$LOG"
    tail -c 300 "$HOME/model-upgrade-20261226/run.log" 2>/dev/null | tr '\r' '\n' | tail -2 >> "$LOG"
  fi
  sleep 600
done
echo "$(date -Is) TIMEOUT after 72h without qwen4 in ollama list; exiting" >> "$LOG"
echo "# QWEN4 finisher timed out $(date -Is) — check ~/model-upgrade-20261226/run.log" > QWEN4-READY.md
exit 1
