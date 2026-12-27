# 2026-12-26 — Constraint-native Qwen: design doc landed

Casey's direction, same evening: build towards a Thor-native Qwen4 that
innately thinks in constraints — purpose-built, not general — to prevent
blow-up in our data. This lane's piece is the design doc:
[`CONSTRAINT-NATIVE-QWEN.md`](../CONSTRAINT-NATIVE-QWEN.md) at repo root.

The shape in one line: frame before generation (budget / law `γ+H=C` /
floor / invariants / deadband / tells, all typed), generation only inside
the frame with every quantity ledgered, conservation check at the end —
pass, or the output converts to an abstention naming the failing field.
Refusal-by-construction in four layers: typed schemas (violations
unrepresentable), budget-checked decoding (decoder owns the counters,
fuel semantics from `flux-vm-core`), verifier-in-the-loop (the crates
re-derive the trace before anything ships), abstention as a first-class
output rewarded like completion.

Why this is a synergy note and not just a model plan: the vocabulary is
the fleet's crates, each term a checker a verifier can call —
`conservation-core` (Ledger/Law/Floor/Graph/entropy), `coboundary-core`
(`L=δᵀδ`, stalk choices), `entropy-codec` (`R=L−H(X)` caps description
length), `flux-vm-core` (fuel), `plato-tile-core` (only Store advances
version, only Score writes score), `freecps` I2/I3 cited by name and
evaluated by the crate, `by-bearing`/`which-way` for honest uncertainty
(bearing, which-way, deciding observation as mandatory frame fields).
Training data is verified traces generated *by* those crates — positives
that pass the verifier, injected violations paired with correct
abstention/shrink — then LoRA SFT on the Thor, held-out eval scored by
the crates (invariant preservation, budget accounting, blow-up refusal,
false-abstention rate, frame overhead). Data the crates cannot verify
does not enter training.

**Priority for the sibling crew, stated plainly: constraint-theory
crates get production-grade hardening priority.** The verifier is only
as strong as the crates it calls — checker APIs callable from outside,
exact statements documented where the frame cites them (I2/I3 above
all), parity/proving-ground green cross-device, published versions the
verifier can pin. Every hardening gap in `conservation-core`,
`coboundary-core`, `entropy-codec`, `flux-vm-core`, `plato-tile-core`,
`freecps`, `by-bearing`, or `which-way` is a hole in
refusal-by-construction. Hardening these is not background polish; it is
the mechanism the whole design stands on.

Process/deficits, kept in the open: design only, nothing measured yet.
Qwen4-35B-A3B GGUF `q4_K_M` is downloading to the Thor (~5 h at
~1.6 MB/s, Ollama) — inference artifact, wrong shape for training;
doc's Option A is HF safetensors base → LoRA → merge → quantize back to
GGUF, eval pre/post quantization, download through the governor after
the GGUF lands. Unbuilt: trace-generation harness, grammar/budget-checked
decoding layer in front of Ollama (probably the real first build),
LoRA fit measurement on Thor, freecps checker interface confirmation.
Sacrifices named in the doc §10: no open-ended chat, no unverifiable
domains, frame overhead on every task, general capability regresses
undefended. That narrowing is the point.
