# Lane C scouting build (2026-12-27)
PAPER-SCOUT.md did not exist; papers audits (P01/P06, P04/P15/P57/P59/P60) already
done by sibling crews with verdicts in NOTES/2026-12-27-papers-audit-*.md — not redone.
SCOUTING top programme core (#5 mixing, #6 manski, #9 escrow, #10 proof-carrying,
#11 linear-budget, exact-int-linalg) already built by sibling lanes tonight; lane B
built #1/#2/#7 + gaussian-eisenstein/pslq/spectral-gap/deadband. Lane C built the
remaining gaps, all zero-dep MIT, textbook README + CONTRACT + example + CI,
tests green ProArt (x86_64) AND Thor (aarch64), GitHub public, names verified
free on crates.io API 2026-12-27. NOT published to crates.io by this lane:
publish-queue (269-repo queue) is in 429 backoff; no racing publisher started.
FINISHER: please queue these six.
- operator-valued-free (#4): ov-semicircular Cauchy transform + residual cert,
  free convolution (eta adds), Wigner recovery rho(0)=0.3182 vs 1/pi, MC resolvent
  validation d=2. Honest scope: semicircular family; general subordination = next.
- sinkhorn-certified (#13): rigorous OT bracket [dual lower, rounded upper] or
  CannotCertify; exact 1-D OT; eps-annealing. Bracket contains exact 0.625 in tests.
- lll-certified (#12): exact unimodular U, det=+-1, Hermite/defect receipts, verify().
- rational-rotations: SO(2,Q)/SO(3,Q) exact, holonomy; f64 defect 4.7e-11 @1e6 vs exact identity.
- root-lattices: A_n/D_n/E8 CVP certificates, brute-force parity; caught+fixed A_n
  covering-radius normalization (sqrt(n/(n+1)), not the quoted formula).
- noether-integrators: symplectic + invariant ledger; Kepler 1e6 steps ang-mom dev
  1.2e-16 leapfrog vs 1.4e-11 RK4 (secular).
Remaining unbuilt SCOUTING: #3 info-geometry certs (amari active, narrow), #8 cost
algebra (fuel-meter lane exists), #14 sheaf morphisms/exact Z-cohomology (L),
#15 exact geometric (pythagorean-exact exists), invariant-ledger, hodge-exact.
