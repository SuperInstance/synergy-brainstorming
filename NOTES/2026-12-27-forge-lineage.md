# Forge lineage fold-in (2026-12-27)

Casey's yes after the execution-risk warning; queued work executed.

- 53 forge repos mined; agent = Forgemaster. No weights actually tuned
  (distilgpt2 surrogate; loss 10.25 -> 2.44, relevance 50% -> 25%).
  Relevance-regression is now a Qwen4 eval-gate check.
- CR definition split named: entropy CR = min(H(out)/H(in),1) vs byte
  CR = |out|/|in|. Same name, different quantity.
- CONSTRAINT-NATIVE-QWEN.md §15 pushed: patterns (state-frame,
  contrastive tiles, P0 negatives 20% fixed refusal "BLOCKED by
  deadband P0", coherence floor 0.3, ghost decay 0.05, deploy gate
  >= 0.7, snap-to-constraint, curriculum P0->P1->P2, backpressure,
  hardware budget law) and deficits (proof-carrying retracted,
  declarative-not-enforced metadata, prose/code mismatches).
- constraint-traces: forge-conservation-ratio + deadband-p0 appended
  at END; 3,000 train / 400 eval; original 8 families byte-identical
  (prefix-verified). Every number crate-computed + second-route check.
- Qwen4 recipe: P0-first curriculum, contrastive pairs,
  relevance-regression eval, emitter-style quality gate.
