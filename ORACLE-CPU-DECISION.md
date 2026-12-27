# Oracle CPU decision models — measured 2026-12-27

Box: Oracle aarch64 Ampere, 4 cores, 23 GiB RAM, load ~0.1, disk 83% full
(8.1 GiB free). Bench: `oracle-decision-bench` (zero-dep Rust, seeded,
one-command rerun), RSS 2.5 MiB end-to-end, binary 616 KiB.

## Survey (crates.io verified 2026-12-27)

On registry: e-process 0.1.2, deadband-primitive 0.1.2,
proof-carrying-decision 0.1.1, agent-perception 0.1.0, escrow-budget
0.1.0, linear-budget 0.1.1, conservation-core 0.1.4,
obstruction-consensus 0.1.0, ternary-types 0.3.4, coboundary-core
0.1.4, evolving-state-ledger 0.1.1, escrow-crdt 0.1.2, seqe-guard
0.1.1, anytime-valid 0.1.1.
Built, publish queued: gbdt-core, dst-core, reactive-cells,
invariant-ledger, mpc-certified, shapley-explain, sensitivity-uq,
partial-identification-lp.

## Envelopes (one Ampere core, median of 5)

| primitive | ns/op | ops/s/core |
|---|---|---|
| deadband+carry check | 3.4 | 296M |
| e-process update | 12.1 | 83M |
| escrow reserve+commit | 16.7 | 60M |
| ternary vote n=256 | 210 | 4.8M |
| partial-id bounds grid 200 | 245 | 4.1M |
| alloc n=64 + cert verify | 317 | 3.2M |
| logistic 1024-dim | 719 | 1.4M |
| gbdt 200 trees depth 6 | 3,120 | 320k |
| MPC H=20, 50 iters | 4,403 | 227k |
| Shapley MC n=12, 2000 perm | 141,804 | 7k |

Verdict: every decision primitive in the estate runs at always-on
rates on the smallest box in the fleet. Shapley is the only one that
needs a budget (7k/s — fine for audit, not for inner loop). Nothing
here needs a GPU; the constraint is design, not compute.

## Governor proving ground (100k ticks, 3 resources, 12 bursty lanes)

Unconstrained greedy: 93,998 cap violations / 300k resource-ticks.
Constraint governor: 0 violations, utility 0.9998 of oracle at
deadband 0.1x cap, 58 ns/tick. Snap deadband 0.5x cap halves
reallocations at 3.7% utility; 1.0x cap cuts 5x at 5.9%. Honest
limit: small deadband under bursty demand barely suppresses
reallocation — size deadband to volatility.

## Innovative prototypes (seeded, measured)

1. **E-value currency** — null false-allocation under continuous
   peeking: peeked p 0.407 vs e-value 0.046 at alpha 0.05. → crate
   `e-currency` (public, tests+doctest+clippy clean, publish queued).
2. **Obstruction disagreement** — holonomy around agent-preference
   cycle detects frustration 1.000 vs vote margin 0.472. Disagreement
   is a measurement, not a vote. (obstruction-consensus exists; the
   conflict-detector framing is the new part.)
3. **Ternary decision** — abstain-inside-deadband: error 0.286 forced
   binary → 0.167 on covered half (coverage 0.509). Refusal as a
   first-class decision value, priced.
4. **Conservation allocation gamma+H=C** — 0.913 of greedy utility in
   static shifting values; greedy wins static, allocation keeps
   options. Honest negative for pure utility; value is optionality
   under regime change (untested — open question).
5. **Sheaf residual** — tied pairwise checks 1.000/1.000 in v1 sim;
   cancelling-pair inconsistency was still adjacent-visible. Needs
   restriction-map (unit/scale) inconsistency to separate. Honest tie.

→ crate `constraint-governor` (public, clean, publish queued).

## Open questions

1. Adaptive deadband from measured demand volatility — does it beat
   fixed 0.5x on utility/reallocation frontier? (seeded harness exists)
2. E-currency with aGRAPA lambda: power gain at same alpha?
3. Holonomy detector on real fleet disagreement (lane preference
   cycles from schedule bookings) — does frustration predict stalls?
4. Conservation allocation under regime change: does gamma+H=C beat
   greedy when value distribution shifts mid-run?
5. Sheaf residual with restriction maps (mixed units/scales across
   lanes) vs pairwise — where does it separate?
6. Ternary coverage/error frontier as function of deadband width;
   optimal width vs signal noise (analytic?).
7. Multi-box governor: escrow-crdt replication of governor state,
   violation bound under partition.
8. Shapley budget: anytime-valid Shapley (e-process stopping) —
   certificate at 10x fewer permutations?

Papers programme: feed governor + e-currency + holonomy results into
decision paper; do not duplicate.
