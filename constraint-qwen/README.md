# constraint-qwen — Thor-native Qwen that thinks in constraints (proof run)

2026-12-26. LoRA fine-tune of a small Qwen already on the Thor, evaluated
before/after on held-out constraint problems. Proof of recipe, not a
capability claim.

## Base model choice (zero pipe cost)
Brief assumed no trainable Qwen safetensors on Thor and budgeted a
~1.2 GB HF download against a precious pipe (Qwen4 Ollama pull running
at ~1 MB/s, ~8 h ETA). Reality: `~/models/Qwen3-0.6B-BF16/` already
existed (Qwen/Qwen3-0.6B base, pinned rev c1899de, downloaded
2026-11-07). Verified 2026-12-26: model.safetensors 1,503,300,328
bytes, sha256 f47f7117…96874b — matches both the on-disk
DOWNLOAD-RECEIPT.md and the HF LFS hash recorded there. **No download
was made; Qwen4 pull untouched.** A Qwen3-8B safetensors copy also
exists on Thor (16 GB) if a mid-scale step is wanted before Qwen4.
Note: this is the *base* model, not instruct — the before-eval
therefore measures schema+arithmetic from zero, and the delta is
dominated by format learning. Honest deficit, see results.

## Data
Sibling `~/constraint-traces/` did not exist at run time (checked
23:04 and again before training), so `gen_data.py` generated a minimal
verified set: 640 train / 160 held-out, four families —
budget (γ+H=C), entropy (−Σ p log2 p, refuse if Σp≠1), fuel
(required+reserve vs available), blow-up (projected load vs cap).
Every number computed in Python and re-derived by an independent
verifier assert before writing; prompt strings disjoint train/held-out.
Answer schema, exactly three lines: `decision: ACCEPT|REFUSE`,
`value: <2dp>`, `invariant: OK|VIOLATED`.
Held-out = 120 seen-phrasing (new numbers) + 40 novel-phrasing, reported
separately so generalisation is measured, not assumed.
Known skew: entropy is 89/640 train (unique-prompt ceiling for
distributions), held-out entropy n=25.

## Recipe
LoRA r=16, α=32, dropout 0.05, targets q/k/v/o/gate/up/down, bf16,
lr 2e-4 cosine, 3 epochs, batch 8×grad-accum 2, seq ≤256,
completion-only loss. Small batch + `nice -n 10`: training shared the
GPU with the thor_math_queue experiment loop (97–98% util) and never
evicted it; Casey interactive use outranks both.
Eval: greedy decode, 40 tokens, regex-parse the schema; metrics =
format_ok, decision_acc, value_exact (|err|≤0.011), invariant_acc,
all_correct, refusal correctness + false accepts, by family and split.

## Results
See `RESULTS.md` (filled from results/eval_before.json,
results/eval_after.json, results/train_config.json).

## Qwen4
`QWEN4-PLAN.md` + `qwen4_finisher.sh` (armed, watch-only: polls
`ollama list`, writes QWEN4-READY.md, downloads/trains nothing — the
HF safetensors pull is a deliberate pipe-costed step in the plan).

## Files
gen_data.py · train_lora.py · eval.py · QWEN4-PLAN.md ·
qwen4_finisher.sh · RESULTS.md · results/*.json (summaries + raw rows)
Weights/adapter stay on Thor (`~/constraint-qwen/adapter/`), not pushed.
