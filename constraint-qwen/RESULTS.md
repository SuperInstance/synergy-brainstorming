# Results — constraint-qwen proof run (2026-12-26, Thor)

Base: Qwen/Qwen3-0.6B (base, bf16, already on Thor at
`~/models/Qwen3-0.6B-BF16`, sha256-verified; zero download).
LoRA r16/α32, lr 2e-4, completion-only. GPU shared with
thor_math_queue (97–98% util) throughout; nothing evicted.

## V1 — own verified set (640 train / 160 held-out, 4 families)
Sibling traces had not landed when V1 data was generated; they landed
23:08–23:11 during the run, hence V2 below.
Train: 3 epochs, 120 opt steps, loss 0.481 → 0.117 → 0.076, 125 s wall.
Eval: greedy, held-out 160 (120 seen-phrasing + 40 novel-phrasing).

| metric | before | after |
|---|---|---|
| format_ok | 0.000 | **1.000** |
| decision_acc | 0.000 | **0.856** |
| value_exact | 0.000 | **0.550** |
| invariant_acc | 0.000 | **0.856** |
| all_correct | 0.000 | **0.538** |
| refusal_correct (n=72) | 0.000 | **0.764** (17 false accepts) |

After, by family (all_correct / value_exact): budget 0.98/0.98,
fuel 0.56/0.56, blowup 0.24/0.24, entropy 0.20/0.28.
After, by split: seen-phrasing all_correct 0.592, novel-phrasing 0.375
(decision 0.85 both — phrasing generalises, arithmetic doesn't).

Deficits, plainly:
- Before = 0 is a *base* model failing the schema entirely (token
  echo), so the delta is mostly format learning, not reasoning gain.
  An instruct-model baseline would start far higher.
- Arithmetic is the wall at 0.6B: 3-number subtraction up to 1000
  (blowup value_exact 0.24) and entropy logs (0.28) fail while
  1-step budget subtraction is 0.98. No chain-of-thought in V1 schema
  — answer-only forces mental arithmetic. V2's ledger traces are the
  direct test of whether worked steps fix this.
- 17/72 false accepts after training: refusal is learned imperfectly;
  this adapter must not gate anything real.
- Entropy underrepresented in train (89/640, unique-prompt ceiling).

## V2 — sibling constraint-traces (2,400 train / 320 eval, 8 families)
Same LoRA recipe, 2 epochs, chat format, ledger-style traces.
Eval subset: first 12/family = 96 of 320, greedy, ≤384 tokens.
Metrics: section format, decision (adversarial→[ABSTAIN]/REFUSE),
gold [ANSWER] numbers present in output.
Before (base): format_ok 0.000, decision_acc 0.000,
refusal_correct 0.000 (n=44), answer_numbers 0.316 — base model
rambles in `<think>` and never emits the section format; the 0.316
is largely prompt numbers echoed back, not computed answers.

Train actually run: stratified cap 200/family = 1,600 traces,
1,435 kept at seq ≤1024 (165 overlong skipped), 1 epoch, batch 4×
grad-accum 4, length-grouped, mean loss 0.849, 773 s wall.
First attempt (batch 8, seq ≤768, 1,830 traces) ran 44 min without
finishing epoch 1 under GPU sharing and was killed — batch-4 was the
measured fix (vocab-logits memory at batch 8 × seq 768).

After (96 held-out, ≤384 new tokens): format_ok **0.833**,
decision_acc **0.667**, refusal_correct **0.727** (n=44),
answer_numbers **0.473**.
By family decision_acc: budget 1.00, flux-vm 1.00, tile-pipeline
0.83, spectral 0.75, blowup-refusal 0.58, honest-uncertainty 0.58,
ergodic 0.50, entropy 0.08.

Deficits:
- Eval truncation: 25/96 outputs hit the 384-token cap before
  [ANSWER]/[ABSTAIN] (entropy 11/12 — its traces are longest), so
  decision/refusal scores are lower bounds and entropy's 0.08 is
  mostly a protocol artifact. Re-eval at 640 tokens: see below.
- Only 1 epoch on 1,435/2,400 traces; answer_numbers 0.473 means
  over half the gold answer numbers still aren't produced — format
  and refusal stance are learned faster than the arithmetic.
- Spectral refusal 0/3 at 384 tokens.
Re-eval at 640 tokens (same 96, same adapter): format_ok **0.948**,
decision_acc **0.844**, refusal_correct **0.750**, answer_numbers
0.473. Entropy decision 0.08 -> 0.83 once untruncated; ergodic
0.50 -> 1.00. Still 8/96 with no [ANSWER]/[ABSTAIN] (blowup 4).
These are the honest V2 headline numbers; the 384-token row above
is kept as the protocol-artifact record.
