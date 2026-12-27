# RECIPES assembly kits (greenhorn blueprint item 4, 2026-12-27)

- **What:** `RECIPES/` — 15 assembly kits (21–30 lines each): 1-line task,
  bricks+versions, when NOT to use, compilable Rust, plus `verify/` harness
  (one bin per recipe, verbatim) with results table. 15/15 compile+run on
  the Thor, CARGO_BUILD_JOBS=2, `--locked`.
- **Canonical/mirror:** canonical is `SuperInstance/superinstance` `RECIPES/`
  (flagship, self-bootstrapping entry point; additive only, no existing docs
  touched); identical mirror here in synergy-brainstorming (working notes).
  If they diverge, superinstance wins.
- **Blueprint check:** every named brick exists as a repo tonight
  (deadband-primitive, invariant-flow, evolving-state-ledger, escrow-budget,
  escrow-crdt, e-process, seqe-guard, proof-carrying-decision,
  harmonic-entropy) — no substitutions. 16 of 24 bricks are
  pending-registry (git deps, rev-pinned in Cargo.lock); 8 published.
- **Synergies:** recipes are the interdependent layer made loadable by a
  minimal agent: conservation-core is the audit reading in 02/05/06/09,
  deadband gates spend in 01/04/08/14, fuel-meter bounds 05/12/14,
  e-process honesty in 03/13. When a pending crate publishes, swap its git
  dep for the version in the recipe + verify/Cargo.toml and re-run.
- **Deficits:** splat-lattice full-history git fetch stalls (shallow-seeded
  for verification; see RECIPES/verify/RESULTS.md); ProArt cross-check not
  done (cargo lock contention with publish finisher); Bayesian-optimization
  recipe omitted — no canonical crate verified.
