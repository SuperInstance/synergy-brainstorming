# Lane D scouting + paper flagship (2026-12-27, third shift)

Built remaining SCOUTING gaps #3/#8/#14 + PAPER-SCOUT flagship, all zero-dep
MIT Rust, textbook README + CONTRACT + CI, GitHub public, CI green 4/4,
tests green ProArt (x86_64) AND Thor (aarch64) with identical proving-ground
checksums. crates.io: ENQUEUED in publish sequencer (NEW 45->49, restart
between publishes, state preserved) — sequencer remains sole publisher.
Names verified free on crates.io 2026-12-27 (persistent-sheaf is taken by
another 0.1.0, hence sheaf-persistence); keywords audited <20 chars;
cargo package OK x4.

- partial-identification-lp (PAPER flagship, Ben-Michael arXiv:2506.12215):
  sharp bounds as LPs, conditional (stratified) aggregation, primal/dual
  certificates verified independently; Manski/MTR/Gamma-missingness/
  Balke-Pearl IV/Frechet estimands. 11 tests incl. random LP vs vertex
  enumeration, Beale cycling. Proving: Gamma=2 conditional width 0.0744 vs
  pooled 0.0896; Balke-Pearl width 0.50. Honest limit: no inference layer
  (debiased estimators/CIs not implemented), f64 certificates to tolerance.
- info-geometry-cert (#3): e/m/alpha geodesics, Bregman, dual coords,
  m-flat/e-flat projections with Pythagorean/moment certificates, natural
  gradient (closed-form Fisher pseudoinverse + backtracking). 10 tests.
  Proving: fit KL<1e-10 natural 6 iters vs Adam 1460 vs GD 15159.
- cost-algebra (#8 star): versioned pricing schedule, semantic events,
  SHA-256 hash-chained receipts, conserved VM/host budget ledger.
  5 tests. Proving: tree/stack/register runtimes, private steps 13/13/26,
  receipts byte-identical, total 589.
- sheaf-persistence (#14): cellular sheaf persistent cohomology over exact
  rationals, delta^2=0 verified exactly, restriction-rank barcode (reversed
  module, stage intervals). 7 tests incl. twisted sheaf H0=H1=0, barcode
  reproduces Betti curve. Honest limit: Q coefficients (no torsion), dense.

Also fixed pslq-stern-brocot keyword rational-approximation (22 chars,
crates.io 400) -> rational-approx, pushed e6f3131; sequencer local dir is
that same clean clone. No direct publishes from this lane.

Synergy: certificates-and-honesty family complete for SCOUTING 1-15;
partial-ID bounds + anytime-valid = sequential honest sets next;
sheaf-persistence + exact-int-linalg SNF = torsion sequel;
cost-algebra receipts + escrow-budget = priced delegation.
