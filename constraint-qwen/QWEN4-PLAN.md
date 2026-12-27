# QWEN4 PLAN — constraint LoRA at scale (armed 2026-12-26)

Status at arming: `ollama pull qwen4:35b-a3b` in flight on Thor
(~/model-upgrade-20261226/run.log; 2026-12-26 23:04 AKST: blob
daea797ee6a0 at 15%, 5.5/36 GB, ~1.0 MB/s, ETA ~8h18m — worse than the
~5h first estimate; single-stream CDN rate, not pipe saturation).
Proof run on Qwen3-0.6B (this directory) validates the recipe first.
**Nothing in this plan auto-starts a multi-GB download.** The finisher
only watches and marks readiness; the HF pull below is a deliberate,
pipe-costed step for whoever fires it (one-download-at-a-time doctrine,
courtesy throttle, hash-gate before use).

## 0. Trigger
`qwen4_finisher.sh` (nohup, pid in `qwen4_finisher.pid`) polls
`ollama list` every 600 s (cap 72 h), and on seeing `qwen4` writes
`QWEN4-READY.md` + logs. It downloads nothing, trains nothing.

## 1. Verify the Ollama model first (zero extra pipe)
```bash
ssh -F ~/workspace/ssh/thor.config thor
ollama list | grep qwen4
ollama run qwen4:35b-a3b "Reply with exactly: OK"   # smoke + tok/s feel
tail -5 ~/model-upgrade-20261226/run.log
```
GGUF from Ollama is inference-only — NOT LoRA-trainable. Training needs
safetensors.

## 2. Obtain trainable weights (PIPE COST — deliberate step)
Verify the official HF repo id, licence, file list and sizes at fire
time (do not trust this file for the repo name — Qwen4 naming may
differ; check the model card / Ollama manifest provenance first):
```bash
# size expectation: 35B total params (A3B active) ->
#   bf16 safetensors ~70 GB, fp8 ~35 GB. Disk had 206 GB free 2026-12-26;
#   re-check df before starting. At the observed ~1 MB/s single-stream
#   rate bf16 is ~19 h of pipe; fp8 ~10 h. Prefer fp8 if a first-party
#   fp8 checkpoint exists; otherwise bf16, smallest-first, serial curl
#   per file with --limit-rate courtesy cap, sha256 vs HF LFS metadata
#   before any load (same receipt pattern as ~/models/Qwen3-0.6B-BF16/
#   DOWNLOAD-RECEIPT.md). Route through the download-governor queue if
#   it is the pipe owner at fire time; never parallel with another pull.
mkdir -p ~/models/Qwen4-35B-A3B && cd ~/models/Qwen4-35B-A3B
# per file from the verified HF file list:
curl -L --limit-rate 2600k -C - -o <file> \
  https://huggingface.co/<VERIFIED-REPO>/resolve/<PINNED-REVISION>/<file>
sha256sum <file>   # must match HF-listed LFS sha256; mismatch = quarantine
```

## 3. Training data at scale
Reuse the verified generator pattern (`gen_data.py`): numbers computed
in Python, independent re-derivation assert, disjoint held-out.
Scale: >=5,000 train / 500 held-out, add families (conservation with
two-step transfers, rate*time budgets, entropy of joint distributions,
refusal under contradictory constraints), keep the 3-line schema
(decision/value/invariant) or extend it deliberately — schema change
invalidates direct comparison with the 0.6B proof numbers.
If sibling `~/constraint-traces/` has landed by then, merge only rows
that pass the same independent verifier; report provenance counts.

## 4. LoRA recipe scaled (Thor: 122 GB unified, torch 2.11, peft 0.21)
Base frozen. bf16 base (~70 GB) + LoRA is the default; fp8 base halves
that if the checkpoint is fp8-native. Do NOT assume bitsandbytes works
on Thor arm64 — probe import + a 1-step smoke before committing.
```bash
cd ~/constraint-qwen
# train_lora.py with BASE=~/models/Qwen4-35B-A3B and CFG:
#   r=32, alpha=64, dropout=0.05, targets q/k/v/o/gate/up/down
#   (check MoE module names first: model.named_modules() — expert
#    projections may need explicit target names; attention-only LoRA
#    is the fallback and must be reported as such)
#   lr=7e-5 cosine, warmup 3%, epochs=2, seq_len=512,
#   batch=1, grad_accum=16, gradient_checkpointing=True,
#   completion-only loss, bf16, grad clip 1.0
# Memory estimate: base 70 (bf16) + LoRA params/AdamW ~1-2 +
#   activations w/ checkpointing ~5-10 = ~80 GB < 122 GB unified.
#   Leaves headroom; still book the GPU (schedule board) and yield to
#   Casey interactive use. Checkpoint adapter every epoch + mid-epoch.
nice -n 10 ~/ml/.venv/bin/python train_lora.py   # after CFG/BASE edit
```

## 5. Eval gate (must pass before anything replaces thor-ask)
```bash
~/ml/.venv/bin/python eval.py --tag qwen4_before            # base, held-out
~/ml/.venv/bin/python eval.py --tag qwen4_after --adapter adapter-qwen4
```
Gate: all_correct and refusal_correct strictly above base, false
accepts not increased, novel-phrasing split reported separately, plus
a general sanity set (20 ordinary prompts, eyeball for format collapse
outside the schema). Fail = keep incumbent, publish the negative.

## 6. Merge + GGUF for Ollama (only after gate passes)
```bash
# merge LoRA into base (CPU/unified RAM, bf16), save merged safetensors
~/ml/.venv/bin/python - <<'EOF'
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel
base = AutoModelForCausalLM.from_pretrained(
    "/home/caseydigennaro/models/Qwen4-35B-A3B", dtype=torch.bfloat16)
m = PeftModel.from_pretrained(base, "adapter-qwen4").merge_and_unload()
m.save_pretrained("/home/caseydigennaro/models/qwen4-constraint-merged")
AutoTokenizer.from_pretrained(
    "/home/caseydigennaro/models/Qwen4-35B-A3B").save_pretrained(
    "/home/caseydigennaro/models/qwen4-constraint-merged")
EOF
# llama.cpp conversion (verify checkout exists / arch supported for Qwen4
# at fire time; unsupported arch = stop, serve via transformers/vLLM instead)
python3 ~/llama.cpp/convert_hf_to_gguf.py \
  ~/models/qwen4-constraint-merged --outfile ~/models/qwen4-constraint-f16.gguf
~/llama.cpp/build/bin/llama-quantize \
  ~/models/qwen4-constraint-f16.gguf ~/models/qwen4-constraint-Q8_0.gguf Q8_0
cat > /tmp/Modelfile.qwen4-constraint <<'EOF'
FROM /home/caseydigennaro/models/qwen4-constraint-Q8_0.gguf
EOF
ollama create qwen4-constraint -f /tmp/Modelfile.qwen4-constraint
ollama run qwen4-constraint "Constraint problem. Reply with exactly three lines: decision (ACCEPT or REFUSE), value (a number), invariant (OK or VIOLATED).
Problem: C = 100, gamma = 130, and gamma + H = C. Report H as value; refuse if the invariant cannot hold with H >= 0.
Answer:"
# expect: decision: REFUSE / value: -30.00 / invariant: VIOLATED
```

## 7. Swap into thor-ask (rollback kept)
Point thor-ask at `qwen4-constraint` only after §5+§6 pass; keep the
previous model tag untouched as rollback; announce swap + numbers in
the synergy note. Weights stay local; plan/results/config are what get
published.

## Deficits / unknowns at arming
- HF repo id, licence, fp8 availability, MoE LoRA target names,
  llama.cpp Qwen4 arch support: all unverified until fire time.
- Pipe: bf16 pull is ~19 h at observed rates — the real cost of this
  plan; fp8 or governor scheduling decides feasibility.
- 0.6B proof shows recipe/format learning only; transfer to 35B-A3B
  and to constraint families beyond the generator's templates is
  unproven until §5 runs.

## 8. Forge lineage recipe updates (2026-12-27)

From the forge repos (Forgemaster; see CONSTRAINT-NATIVE-QWEN.md §15).
These amend §3-§5; where they conflict, this section wins.

- **P0-first curriculum.** Train in priority order: P0 hard-deadband
  behaviour (floor, coherence floor 0.3, fixed refusal
  "BLOCKED by deadband P0") first, P1 deploy-gate judgement
  (coherence >= 0.7) second, P2 ordinary framed work last. Do not
  shuffle P0 negatives into the general mix at low rate: forge used
  20% P0 negatives; keep at least that share in stage 1.
- **Contrastive pairs.** Training units include Q / Good / Bad /
  Domain contrastive tiles: for each accepted trace, a paired Bad
  variant (same frame, violated invariant or substituted quantity --
  e.g. byte CR offered as entropy CR) whose correct output is the
  refusal. `constraint-traces` families `forge-conservation-ratio`
  and `deadband-p0` (3,000 train / 400 eval total) are the verified
  source; merge only rows passing the independent verifier (§3).
- **Relevance-regression eval check (hard gate, §5).** Forge's
  distilgpt2 surrogate cut loss 10.25 -> 2.44 while PLATO-term
  relevance regressed 50% -> 25%. Therefore: held-out relevance on
  constraint vocabulary (frame fields named correctly, quantities
  named not substituted, refusal wording exact) must be >= base
  model, measured separately from loss and from all_correct. Loss
  down + relevance down = reject the adapter, publish the negative.
- **Emitter-style quality gate.** Generated training batches pass an
  emitter gate before training: errors == 0 under the independent
  verifier, no partial credit, batch rejected whole on any failure
  (agent-forge quality gate pattern). Buffer backpressure >= 0.8
  pauses generation rather than dropping verification.
- **Snap-to-constraint in decoding.** Where the serving layer can
  project state onto the constraint surface (budget split, floor),
  snap exactly (drift -> 0) instead of correcting asymptotically;
  log every snap in the ledger.
