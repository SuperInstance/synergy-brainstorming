# Lane C2 scouting/paper build (2026-12-27)
Checked NOTES/ first: lanes B/C/D/E claimed SCOUTING core, trending
#1-13, papers escrow/harmonic/seqe/partial-id/hardcore-mixing/
sheaf-learn/operator-valued/PCN/inner-rank. Built lane E's named
remaining paper queue — 4 zero-dep MIT crates, textbook README +
CONTRACT + proving example + CI green, 20 tests + 4 doctests green
Thor (aarch64) AND ProArt (x86_64), proving checksum identical
a767009874741e790b8ff593e36a8118e24500fc494e09451cd14e5f7256976c,
GitHub public, enqueued to the ONE sequencer (NEW after lane-E,
before sweep; running pid 494099 new=58 incl. these 4). No direct
crates.io publish by this lane.
- finite-free-convolution (2505.15575 line): MSS convolution; defining
  identity reproduced by brute force (expected char poly over all 24
  permutations, coeff-wise 1e-9); mean/variance add exactly; semicircle
  edge 2.83 at n=40. Regularity results cited, not reproved. Bug caught:
  first test used arcsine (Chebyshev) nodes, edge 3.31 — fixed to
  semicircle quantiles, documented.
- hnf-lattice (2605.07784 line): exact i128 HNF + unimodular U +
  independent verify(); 300 random matrices verify, index=prod diag,
  membership density exactly 1/|det|. Square nonsingular only, labelled.
- sparsest-cut-cert (2508.19898 line): Cheeger bracket [lambda2/2,
  sweep upper] + witness; bracket contains exact phi on 6 fixtures
  (barbell exact 1/7, bracket [0.102,0.143], gap 1.40); gossip lambda2
  estimator with message receipt (4200 msgs/300 rounds barbell, exact
  to 1e-12). Bug caught: unshifted power iteration converges to
  bipartite lambda_max mode on grids — lazy-walk shift I-L/2, documented.
- submodular-coordination (MA-OSMA 2502.05028 line): greedy/lazy/
  distributed + marginal-gain upper-bound certificate bracketing brute
  OPT on 40 instances; lazy=naive set (tie-break bug caught+fixed),
  fewer evals; audit refutes |S|^2. Honest finding: distributed
  round-robin coordination loss under full information = exactly 0;
  stale-view loss is next experiment, not claimed.
Synergy: certificates-and-honesty family; finite-free <-> operator-
valued-free/free-inner-rank, hnf <-> exact-int-linalg/lll-certified/
pslq, sparsest <-> certified-spectral-gap/mixing-certificates,
submodular <-> escrow-budget/proof-carrying-negotiation.
Remaining queues: TRENDING #10-12,14+ (docling layout, factor-graph
SLAM, system dynamics, MPC, TDA, SHAP...); PAPER conserved-capacity
(IP caution), quasi-uniform designs, minorized TV-chi2 (verify first).
