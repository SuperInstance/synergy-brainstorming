#!/bin/bash
# Coder-Next landing watcher (armed 2026-12-27 ~08:30 AKST).
# Replaces model-upgrade finish.sh, which flipped thor-ask UNGATED.
# Polls for qwen3-coder-next in `ollama list` (300s, cap 24h), then runs
# gate_eval.py (candidate vs incumbent, same session). Flips thor-ask on
# ProArt ONLY on gate PASS (exit 0); on FAIL leaves qwen3-coder:latest.
# Sequential single-model eval; Casey interactive use outranks this —
# Ollama queues behind live use, nothing is evicted by this script.
set -u
cd ~/coder-next-gate || exit 1
exec >> watcher.log 2>&1
echo "WATCHER-START $(date -Is) pid=$$"
for i in $(seq 1 288); do
  if ollama list 2>/dev/null | grep -q '^qwen3-coder-next'; then
    echo "LANDED $(date -Is)"
    ollama list | grep -E 'coder'
    nice -n 10 python3 gate_eval.py qwen3-coder-next qwen3-coder:latest
    rc=$?
    echo "GATE-RC=$rc $(date -Is)"
    if [ "$rc" -eq 0 ]; then
      ssh -o ConnectTimeout=30 proart-lan \
        'cp /usr/local/bin/thor-ask /usr/local/bin/thor-ask.bak-pre-coder-next 2>/dev/null; sudo sed -i "s/qwen3-coder:latest/qwen3-coder-next/" /usr/local/bin/thor-ask && grep -o "qwen3-coder-next" /usr/local/bin/thor-ask | head -1'
      echo "FLIPPED thor-ask -> qwen3-coder-next $(date -Is) (rollback: thor-ask.bak-pre-coder-next on ProArt)"
    else
      echo "GATE FAIL — thor-ask stays qwen3-coder:latest. See gate-results-*.json"
    fi
    echo "WATCHER-DONE $(date -Is)"
    exit 0
  fi
  sleep 300
done
echo "WATCHER-TIMEOUT 24h, model never landed $(date -Is)"
