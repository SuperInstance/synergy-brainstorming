# Papers audit P01 + P06 — 2026-12-27 (crew 1 of 3)

External critique, no defending the indefensible. Papers read read-only from
SuperInstance/SuperInstance-papers (`papers/01-origin-centric-data-systems/`,
`papers/06-laminar-vs-turbulent-systems/`); no papers-repo code executed.
Independent simulations (new seeded code) run on Thor CPU (GPU was 98%
saturated by other lanes — not evicted) and ProArt. **Nothing pushed to
SuperInstance-papers (gated); fixes flagged here.**

## Deficits first

1. **P06's SRN has two signs backwards.** `SRN = lambda*E[r]*C/sigma_tau`:
   more capacity raises SRN (predicts more turbulence); more service-time
   variability lowers it (predicts calmer). Both contradict queueing theory
   and measurement (below). SRN is also not dimensionless as defined
   (req/s · cycles · count / ms).
2. **P06 headline numbers are internally inconsistent.** Intro table:
   variance 23 → 2.1M ms² is a **91,304x** ratio; text says 92x. Transition
   row 23 → 8,400 is 365x. Abstract p99 45±3 vs 340±280 ms: mean ratio
   7.56x, variance ratio 8,711x; text says "8.7x consistency". Validation
   combined lead time 127 **seconds** vs abstract detection latency
   127 **ms** — 1000x unit conflict. "47 production systems / 22.2B data
   points" has no provenance, dataset, or method that would let anyone
   check it.
3. **P01's baseline is a strawman.** "Traditional O(n³)/O(n²)" vs OCDS
   O(k): leader consensus (Raft/Paxos) is O(n) messages per decision,
   vector clocks O(n) metadata. The validation table's "traditional"
   9,900 messages at n=100 is n(n−1) all-to-all — no production protocol
   pays that. O(k) with k<n cannot converge all nodes (lower bound n−1);
   it converges k nodes and leaves n−k stale. The comparison conflates
   "notify affected subset" (any pub/sub does this) with convergence.
4. **P01 partition/Byzantine claims are impossible as stated.** Concurrent
   same-key writes on both sides of a partition: any deterministic
   single-value merge discards one write (measured 20,000/20,000 trials,
   50% of writes) — not "0% data loss, 0 ms recovery". "25% Byzantine,
   100% availability, 100% consistency" with no protocol specified is
   unfalsifiable. O(1) join of 100 nodes in the same 0.3 ms as 1 node,
   with state transfer, likewise.
5. **Complete provenance is not free.** History is O(updates): at
   32 B/record vs an 800 B vector clock (n=100), provenance metadata is
   400x at 10k updates, 40,000x at 1M. "Zero additional coordination
   overhead" + "complete auditability" + fixed "3.2x storage" cannot all
   hold.

## Verdict table

| Claim | Verdict | Evidence |
|---|---|---|
| P06: 92x tail-latency variance increase, phase transition | **REFUTED as stated** (phenomenon real, number meaningless) | Own table implies 91,304x. M/G/1 sim: var ratio rho 0.3→0.9 = 49.5x, →0.95 = 148.7x, →0.99 = 725.6x. Ratio is endpoint choice, growth is smooth ~1/(1−rho)² queueing divergence, no bifurcation observed/needed. |
| P06: 94.3% turbulence prediction, FPR 2.1%, SRN early warning | **REFUTED** | Held-out sim (300 test episodes, threshold tuned on train): SRN-as-defined 83.3% acc, FPR 2.4%, TP=1/45 — **below 85.0% majority baseline**. Utilization alone 91.7%. Kingman form 96.3% (synthetic labels generated from a Kingman-like model — favourable to Kingman, disclosed; the SRN sign failure is model-independent, see next row). |
| P06: SRN predicts onset, Re_critical ≈ 2,000 | **REFUTED** | Fixed rho=0.8, service CV 0.1→4.0: latency variance 5.4→2,913 (540x), p99 11.2→262.5, while SRN falls 40x. Doubling capacity doubles SRN; queueing rho halves (var scale 25→2.8). Re_critical ≈2,000 is an artefact of arbitrary units/scaling. |
| P06: Feigenbaum delta, Kolmogorov −5/3, Lyapunov theorems in production systems | **UNFALSIFIABLE-AS-STATED** | No data, no estimator details that reproduce; period-doubling in a queue requires a feedback map the paper asserts but never derives from a real system. Logistic-map universality does not transfer by analogy. |
| P06: laminar regimes have far more consistent tail latency | **CONFIRMED** (qualitatively, standard queueing) | M/G/1 sweep above; p99.9 13.7→206.3 (rho 0.3→0.99, service-mean units). This is Kingman/Erlang, known since 1962 — credit belongs there. |
| P01: 99.7% fewer coordination messages, O(n³)→O(k) | **REFUTED** | Baseline fabricated; real consensus O(n). O(k), k<n leaves 90–99.9% of nodes stale (n=100…10,000, k=10). Lower bound for all-node convergence is n−1 messages. |
| P01: 85% faster / 183x–1,704x convergence vs Paxos/Raft | **UNFALSIFIABLE-AS-STATED** | No runnable artefact, no workload definition matching the table; convergence of a subset vs consensus of all nodes is not the same operation. |
| P01: O(1) join/leave, 0.3 ms for 1 or 100 nodes | **REFUTED as stated** | Joining with state/membership knowledge is Omega(state) transfer or Omega(1) only for an empty node nobody routes to. |
| P01: partition tolerance, 0% loss, 0 ms recovery; 25% Byzantine at 100%/100% | **REFUTED / UNFALSIFIABLE** | Concurrent-write merge discards 1 of 2 values always; LWW wall-clock picks the earlier write 33.1% of trials at skew sd=100 ms, gap mean 50 ms. No Byzantine protocol specified. |
| P01: relative frames eliminate global-coordinate dependence | **CONFIRMED with price** | Pairwise transforms compose without a global frame — but RMS error grows sqrt(L)·sigma (measured L=1:0.99, 16:4.03, 64:7.91, 256:16.37 sigma vs 1.00 for a global anchor). Cycle inconsistency detects drift. Useful primitive, not free lunch. |
| P01: complete auditability, zero overhead, 3.2x storage | **REFUTED** | O(updates) history, ratios above. |

## What was built from the surviving hypotheses

- **`laminar-guard` 0.1.0** (crates.io, MIT, zero deps;
  github.com/SuperInstance/laminar-guard) — Kingman guard:
  `wait_x = rho/(1−rho)·(ca²+cs²)/2`, regimes, variance-ratio-vs-stated-
  baseline, capacity sizing, EWMA estimator. 6 unit + 1 doc test green.
  Proving example: rho 0.95/CV1 → wait 19x, var-ratio 196x (measured sim
  148.7x — order-of-magnitude honest); rho 0.8/CS4 → wait 34x, Turbulent.
- **`origin-centric-frames` 0.1.0** (crates.io, MIT, zero deps;
  github.com/SuperInstance/origin-centric-frames) — pairwise affine
  transforms, BFS shortest-path composition, cycle-error, sqrt(L) error
  bound, convergence lower bound. 5 unit + 1 doc test green.

Both registry-verified via `cargo info` after publish.

## Fixes to flag for the papers (not pushed — gated)

- P06: replace SRN with a utilization×variability quantity (Kingman form)
  or retract; fix 92x/8.7x arithmetic; resolve 127 ms vs 127 s; either
  publish the 47-system dataset/method or label validation as illustrative
  simulation; drop Feigenbaum/Kolmogorov claims or derive the feedback map.
- P01: replace O(n³) baseline with Raft/Paxos O(n) and pub/sub O(k);
  state convergence scope honestly (subset vs all); retract 0%-loss and
  Byzantine rows or specify merge/protocol; price provenance O(updates)
  and frame-composition sqrt(L) error in the abstract.
- Both: "dissertation" framing + invented-precision tables (CIs, kappa,
  R²) without artefacts is the core credibility problem. Labelled
  simulation with seeded code would be stronger than fake production data.

## Synergy note

P06-corrected (laminar-guard) is a drop-in backpressure signal for fleet
services (Thor inference queues, download governor): rho + service CV from
request logs → shed/scale before p99.9 diverges. P01-surviving
(origin-centric-frames) fits fleet clock/offset bookkeeping across
Thor/Orin/ProArt where no global clock is trusted, with cycle-error as a
drift alarm. Cross-paper: relative frames tell you *whose* latency numbers
to trust; the guard tells you when they're about to blow up.

Method note: bulk simulation was CPU Python on Thor/ProArt; Thor GPU was
98% saturated by sibling lanes and local-model critique was skipped rather
than evict (deficit vs "local ai" instruction, deliberate). mcode not used:
claims were decidable by arithmetic + simulation, quality gate was the
held-out test, not prose.
