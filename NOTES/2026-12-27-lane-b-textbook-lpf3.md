# 2026-12-27 lane B — textbook slice 3 (lau/plato/flux, 15 crates)

Deficits first: DOCS-COVERAGE ledger rows are NOT added by this lane —
the ledger counts registry-verified publishes, and these 15 are
enqueued to the ProArt sequencer, not yet published. Add rows after the
sequencer publishes and crates.io shows the versions below. Family
remaining after this slice (tasking freeze lau 89 / plato 85 / flux 34,
minus this slice): lau ~83, plato ~80, flux ~30 — recount live before
declaring any family finished.

Enqueued bump publishes (sequencer only, sole publisher):

| crate | version | family |
|---|---|---|
| lau-information-theory | 0.1.1 | lau |
| lau-probability-theory | 0.1.1 | lau |
| lau-matrix-analysis | 0.2.1 | lau |
| lau-chaos-theory | 0.1.1 | lau |
| lau-signal-processing | 0.1.1 | lau |
| lau-approximation-theory | 0.2.2 | lau |
| plato-deadband | 0.1.2 | plato |
| plato-trust-beacon | 0.1.1 | plato |
| plato-tile-validate | 0.2.1 | plato |
| plato-constraints | 0.2.1 | plato |
| plato-tile-search | 0.1.2 | plato |
| flux-census | 0.1.1 | flux |
| flux-compass | 0.1.1 | flux |
| flux-energy | 0.1.1 | flux |
| flux-trust | 0.2.1 | flux |

Each: textbook README (thesis, why/negative-space, theory with stated
conventions, measured worked example, API + failure modes, limitations,
near-miss routing, goes-with, help-improve, references), README
doctested via `#![doc = include_str!("../README.md")]`,
`#![forbid(unsafe_code)]`, invariant tests in
`tests/textbook_invariants.rs`, gates fmt / clippy --all-targets
-D warnings / test+doctest / rustdoc -D warnings.

Claims withdrawn or corrected (the point of the slice):

- lau-chaos-theory: Lyapunov estimator counted transient iterates in
  the sum but divided by post-transient n (magnitudes inflated ~1.1x);
  `estimate_feigenbaum_delta` returned the negative of its documented
  ratio. Both fixed, regression-tested against ln 2 / ln 0.5 / 4.6562.
- lau-signal-processing: windowed FIR highpass used sin(pi*n) for
  sin(2*pi*fc*n) — off-centre taps zeroed at even orders. Fixed.
  README example previously referenced an undefined variable.
- plato-trust-beacon: shipped with no README and no license/repository
  metadata. Adapter sign errors: revoke and failed update emitted
  *positive* strength; `set` emitted |delta|. Fixed signs; "equivalent
  to flux-trust" withdrawn — adapter is approximate, documented why.
- flux-trust: "Bayesian updates" withdrawn (additive clamped steps);
  unverified ecosystem consumers removed.
- flux-compass: bearing example wrong (143.13 deg, not 90; y-south
  convention now stated); goal/decision/adaptation/progress modules
  were undocumented; unverified consumers removed.
- flux-energy: "configurable hours" withdrawn (private fields, Default
  only); negative/NaN consume cost now refused instead of minting energy.
- plato-deadband: maze/fleet-sim numbers withdrawn (no code/data in
  crate); crate-doc example did not compile (wrong signatures);
  recommended_channel is arbitrary hash-map order, now stated.
- plato-tile-search: "stemmed matching" withdrawn (substring);
  search_domain truncates before filtering, now stated.
- plato-constraints: no forbidden-pattern built-in (description implied
  one); timeout_ms stored not enforced, stated.
- lau-information-theory: "enforces consistency" overclaim corrected;
  entropy renormalises but divergences do not, stated; differential
  entropy doc sign fixed; rate-distortion is closed form, not Blahut.
- lau-matrix-analysis: git-dependency install snippet corrected to
  crates.io; matrix_exp_pade no longer uses Pade, stated.
- flux-census: 2-line README replaced; population-vs-sample variance,
  truncated percentile, endpoint trend, NaN sort panic (now total_cmp).

Synergy: plato-trust-beacon (event mean) vs flux-trust (clamped score)
is the canonical near-miss pair — each README now routes to the other
with the distinguishing test. flux-census percentile/trend conventions
differ from lau-probability SampleStats (population vs sample variance);
both READMEs name the difference.

Process notes: gates re-verified on ProArt before each push (all 15
green: fmt, clippy -D warnings, test+doctest, rustdoc -D warnings).
Cargo.lock lesson: the version bump must be locked with a full
`cargo metadata` (not --no-deps) and committed, or `cargo publish`
dirties the lock itself and the sequencer's strict check rejects it —
first attempts failed exactly that way, locks committed+pushed, retries
published (lau-information-theory 0.1.1, lau-probability-theory 0.1.1
registry-verified 2026-12-27T15:38-15:40Z, rest draining at bump pace).
Keep ~/lane-b-textbook-20261227 clones on ProArt until all 15 publish,
then clean the estate.
