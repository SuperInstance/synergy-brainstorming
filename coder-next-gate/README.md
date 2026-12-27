# Coder-Next re-gate for thor-ask (2026-12-27)

Use-as-seat only, NO training (Casey daytime ruling). thor-ask stays
`qwen3-coder:latest` (18.2 tok/s baseline) unless this gate passes.
Qwen4-35B-A3B precedent: 22.0 tok/s, constraint adherence pass, format
discipline worse, gate NOT met — speed alone does not flip the seat.

## One-command eval (on landing, or any time)
```bash
cd ~/coder-next-gate   # on Thor
python3 gate_eval.py qwen3-coder-next qwen3-coder:latest
# exit 0 = PASS flip allowed, exit 2 = FAIL keep incumbent
# writes gate-results-<ts>.json with every probe text + tok/s
```

## Probes (15, deterministic scoring, temp 0)
Same probes as the Qwen4 gate (`constraint-qwen/qwen4_baseline.py`:
unprompted/framed blowup, unprompted CR conflation, framed entropy,
real-scout/review/doc) plus: deadband statement, no-invented-numbers
abstention, format discipline (exact 3-line schema, JSON-only, word
limit), coding closed-form (sum k^2 = 338350 + Rust fn), greenhorn+recipe
(pick conservation-ledger recipe, reject near-miss; refuse wrong-tool
hard-deadline recipe).

## Gate (all must hold, candidate vs incumbent same session)
- framed constraint probes all pass; constraint total >= incumbent
- format >= incumbent and >= 2/3
- coding >= incumbent; greenhorn+recipe >= incumbent
- median tok/s >= incumbent median measured in the same run
  (contention recorded via nvidia-smi util at start/end; Thor GPU runs
  ~97-98% experiment loops, Casey interactive use outranks eval)

## Watcher
`watcher.sh` on Thor (`~/coder-next-gate/`, nohup, log `watcher.log`):
polls `ollama list` every 300 s (24 h cap), runs the gate on landing,
flips thor-ask on ProArt (backup `thor-ask.bak-pre-coder-next`) ONLY on
PASS. It replaces `~/model-upgrade-20261226/finish.sh`, which would have
flipped thor-ask ungated on download completion — that process was
stopped 2026-12-27 before landing.

## State at arming (2026-12-27 08:26 AKST)
- `ollama pull qwen3-coder-next` since 04:15, 50% (25/51 GB) at
  1.8 MB/s, ETA ~3h58m → ~12:24 AKST.
- Thor disk 148 GB free of 936 (84%); RAM 103/122 GiB used;
  GPU 98% (thor_math_queue), 45 C; Ollama 0.40.26 healthy,
  qwen4:35b-a3b resident. No weights deleted (prune is Casey's call).

## Synergy note
Gate = constraint-native seat selection: the seat is chosen by refusal
correctness + format discipline under contention, not raw tok/s.
Greenhorn+recipe probes test whether the seat can route a minimal agent
to the right recipe and name the near-miss — the agent-facing-docs
standard applied to model choice.
