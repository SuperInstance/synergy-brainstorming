# 2026-12-27 — estate beginnings (lane F)

Surveyed the whole SuperInstance estate: 5,421 public repos, 752
crates already published, 3,732 own repos without a same-named crate
(quilt-* excluded). The unpublished mass is swarm siblings
(ternary-* 269, lau-* 215) — combine those, don't publish them.
Full survey, ranked top 10, and combination candidates:
`ESTATE-BEGINNINGS.md`.

Finished and pushed tonight (crates.io via detached finisher, 660 s
pacing, registry-verify): discrete-bayes-rs, spectral-cayley,
ternary-constraint, si-gradient-flow — all 0.1.0, MIT, textbook
READMEs, fmt/clippy/test green.

Synergy notes:
- Every sketch audited had the same failure shape: README claims one
  step ahead of the code (nonexistent API in the example,
  `complete()` building a path, "momentum ≥ vanilla", Bayes factor
  that was posterior odds, AC-3 with any-instead-of-all support).
  The beginning is never the idea; it is the gap between the idea as
  written and the idea as coded. Finishing = closing that gap in
  whichever direction the tests can pin.
- si-gradient-flow is the first calibrated instrument for the
  proposed si-* diagnostics core (ESTATE-BEGINNINGS.md,
  Combinations #1): graph/state in, named diagnostic with invariant
  reported per step out.
- ternary-constraint's solved-assignment-with-certificate handoff
  (Combinations #6) is the seam to design next; the solver now
  decides exactly, but returns a bare assignment.
