# Thor Experiment Programme — 2026-12-27

Casey's standing direction (2026-12-27 13:07 AKST): *"Keep experimenting and
more novel ways — we have a lot to learn here on the Thor with all this."*

This file is the queue. It lives on the Thor (`~/thor-programme-20261227/`) and
in synergy-brainstorming NOTES so it survives any single agent's death. Every
item carries pre-stated kill criteria before it runs; results go to the
relevant public repo with the process documented in the body, honest
negatives kept. Deficits first in every report.

## Standing constraints

- Book box time on the schedule board (agent-inbox `schedule/thor.md`)
  before using the Thor; first booking wins ties.
- Casey's live use of the Thor outranks all background work. Heavy jobs
  yield; never restart or reconfigure resident services (llama-server,
  ollama, portals, governor) for an experiment.
- Do not starve the network: Coder-Next and Dory2.0 downloads are serial,
  governor-owned. Experiments are CPU/light-API/small-GPU unless a GPU
  seat is explicitly booked.
- A result counts when it is pushed and verified on GitHub, not when a
  lane reports it.

## Running

### 1. Muse5 conformance (started 2026-12-27)
Muse5's three bit-for-bit invariants as executable tests against its own
reference Rust (extracted from `muse5.md`): rot60⁶ identity + norm
invariance; RNS homomorphism Φ(a)⊙Φ(b) = Φ(ab); permutohedral
partition-of-unity + exact reconstruction. Plus: resolve the moduli
inconsistency (spec Def 1.2 says 16 pairwise-coprime moduli in [227, 256];
the code's `RNS_MODULI` runs 193–256) by enumeration, not preference. Plus:
the asserted FP16-vs-Eisenstein drift claim run for real — 10,000 rot60
applications in FP16 / FP32 / exact integer arithmetic on the Thor GPU.
Kill criteria: any invariant failing on the seed's own code kills the
conformance claim; FP16 relative drift < 1e-6 after 10k rotations kills
the drift claim. Home: constraint-native-papers
`experiments/muse5-conformance/`.

### 2. Relam on real state (started 2026-12-27)
All relam hysteresis probes so far were simulation-only. This runs the
bidirectional hysteresis survey on a real system: a real LLM workload
(Qwen via Thor llama-server, temperature 0 / cached) behind a
constraint-governor ledger (γ + H = C) whose admission deadband θ is swept
up (permissive → strict) and back down on the same ledger, plus a
reset arm (ledger wiped) re-running the down-sweep. Primary metric:
refusal-rate gap at matched θ, up vs down, against a pre-stated noise
bound. Kill criterion: gap within noise at every θ ⇒ hysteresis fails on
this real system, reported plainly. The reset arm tests the standing
warning that "reset complete" is the least-verified claim in the stack.
Home: constraint-native-papers `experiments/relam-real-state/`.

## Queued (designed, pre-stated, run as slots free)

### 3a. Tiny-companion C5 — real substrate split
Paper 11's open claim C5: the companion splits as liquid margin estimator
(always-on, 4050) + looped deliberation (Dory-style, Thor) + ternary
verdict head. Test once Dory2.0 lands and the llama.cpp dory2 build is
ready: margin estimator error on real governor traces vs the toy sim;
looped deliberation (k = 1..4) vs single-pass at equal compute on
t-minus estimation. Kill: estimator median relative error > 0.25 on real
traces, or looped deliberation failing to beat token-matched single-pass
by ≥ 10% on t-minus accuracy, kills C5 as specified. Blocked on: Dory
GGUF + build landing.

### 3b. UFC prototype on constraint-governor
Undeclared-failure counter (design: synergy NOTES
`2026-12-27-undeclared-failure-counter.md`): plant workaround loops in
governor traffic — refused requests rephrased, split, or rerouted within
72 h-equivalent windows — and test whether residual clustering +
retroactive refusal detection catches them. Kill: detection AUC < 0.8 on
planted loops at the pre-stated false-cluster budget, or false positives
above the stated rate on clean traffic, kills the design as specified.

### 3c. Seeded-logic H2 replication on a real family
Paper 10's H2 (certified-success-per-budget ≥ 1.5× for a learned picker
over geometric seed space) was synthetic-only. Replicate on a real
family: Foundry splat scenes or ESP32 crew configurations, same seasons
protocol, hash-scrambled control included. Kill: ratio < 1.5×, or the
scrambled control improving too (geometry wasn't the cause), kills H2
on real families.

### 3d. Sparse-attention audit — declared rule vs learned selector
SubQ claims a learned content selector (SSA) attends to ~0.13% of pairs.
Audit on a Thor-served open model at long context (≥ 32k): measure the
attention-mass concentration curve (fraction of pairs carrying 99% of
mass) and compare, at equal captured mass, the pair count a learned-style
top-k selector needs vs our declared snap rule (deadband + snap
positions). Kill (for our side): if the declared rule needs > 2× the
pairs of the mass-matched top-k to capture the same mass, the
declared-rule claim weakens and gets narrowed in print. Kill (for the
SubQ framing): if 99% mass needs ≫ 0.13% of pairs on real workloads,
their headline is workload-dependent, also said in print.

## Done recently (context, not queue)
Q2 exact training (bit-identity across Thor/Oracle/VM), tiny-companion
toy prototype (violations 3,257 → 0), dory-seedpicker package staged
(kill criteria K1–K5 pre-stated, pilot waits on Dory landing),
CRDT Thor-revisit phase 1 (separate lane, booked 2026-12-27 21:42 UTC).
