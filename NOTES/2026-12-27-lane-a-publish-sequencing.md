# 2026-12-27 lane A — publish sequencing: one queue, no racing finishers

Deficit first: ~24 detached finishers were racing one crates.io new-crate slot
(1/11min), each sleeping 660s and retrying blind; the sweep queue was in an
exponential 429 backoff spiral (graph-spectral attempt 4, backoff 2640s) even
though crates.io's 429 body carries an exact retry-after time. Racing does not
create slots; it only burns attempts and makes order unknowable. Other lanes
also relaunched finishers after the first kill (seqe-guard, crew-a finisher3)
— killed again; check `~/PUBLISH-SEQUENCER-ACTIVE.txt` before launching any
publisher.

What replaced it (ProArt, `~/publish-sequencer-20261227/sequencer.py`, detached,
flock single-instance, `STATUS.log` + durable `state.json`, safe to re-run):
- Killed: 20 finisher scripts + launchers/sleeps (48 procs), sweep `queue.py`,
  and the laneC watchdog that relaunched it (`~/laneC-watch.STOP` touched).
  mcode tmux untouched.
- Order: tonight's 31 not-yet-live new crates first (value order:
  anytime-valid, e-process, multivalued-logic, gaussian-eisenstein,
  pslq-stern-brocot, entropy-estimators, certified-spectral-gap,
  spectral-cayley, discrete-bayes-rs, harmonic-entropy, invariant-flow,
  constraint-diffusion, sensor-geometry, obstruction-consensus,
  exact-int-linalg, spectral-gap-cert, mixing-certificates, manski-bounds,
  linear-budget, escrow-crdt, proof-carrying-generation,
  proof-carrying-decision, evolving-state-ledger, ternary-constraint,
  si-gradient-flow, deadband-primitive, seqe-guard, escrow-budget,
  agent-perception, splat-lattice, bayesopt-core), max-version dir per crate.
- Bumps don't consume the new-crate slot, so tonight's 13 bumps
  (conservation/entropy-codec/coboundary/flux-vm/plato-tile 0.1.4,
  si-homomorphic-hash/si-zero-knowledge/si-commitment-scheme/flux-algebra/
  conservation-sheaf-flow/edge-conservation 0.2.3, ergodic-transport/
  west-african-math 0.1.4) + publish_merged remainder interleave in the
  11-min waits at ~1/min. 429 = sleep retry-after parsed from the error body.
- publish_merged is COMPLETE: 207 rows = 67 published / 138 already / 2 failed
  (`~/publish_results-final.tsv`). Remainder queued: plato-kernel-constraints
  0.2.0 (clone TLS transient) and quilt-adapters 0.3.0 (test compile error
  GOLDEN_RATIO — genuine, no code edits, expect fail+log). TSV updated in place.
- Then sweep: existing `~/publish-queue/queue.py` (269, math-core-first as
  scored, 17 done) with gauss-markov + linear-algebra-rs requeued (skips were
  DNS failure and clone timeout, both transient) and its 429 handling patched
  from exponential backoff to retry-after (backup `queue.py.bak-laneA-20261227`).
- Every publish registry-verified via index.crates.io before marking done.
  Babysit gate: avail mem <1.5GiB or load1>20 pauses the queue.
  CARGO_BUILD_JOBS=2. No version/README/code edits (Cargo.lock-only dirt gets
  --allow-dirty; lane-cleaned dirs are re-cloned from the pushed repo).
- Proven live 2026-12-27T11:30Z: anytime-valid 0.1.1 (new) + 6 bumps
  published and registry-verified in the first 7 minutes.

ETA: 31 new x 11min ~ 5.7h; bumps fit inside the waits; sweep 254 remaining
x 11min ~ 46h. Total ~2.2 days wall clock, unattended.

Pattern for next time: finishers should register into ONE sequencer queue,
never race. A crate is "done" when the registry says so, not when a finisher
exits. Retry-after is data — parse it, don't exponentiate.
