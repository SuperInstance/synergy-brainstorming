# Textbook slice 8 (lane textbook-lpf8, 2026-12-27)

Six lau-family crates, claimed in
[2026-12-27-textbook-slice8-claim.md](2026-12-27-textbook-slice8-claim.md):

1. lau-free-probability
2. lau-kahler-geometry
3. lau-derived-topos
4. lau-categorical-homotopy
5. lau-singular-spde
6. lau-gravity-field

Work dir: `~/lane-textbook-slice8-20261227/` (NOT `~/lane-textbook-lpf8-20261227/`,
which another live lane was already using — see the claim file for the
correction that swapped `lau-sheaf-cohomology` out for `lau-gravity-field`).

Publishing discipline for this lane: **never `cargo publish`**. Each finished
crate is patch-bumped, pushed to GitHub after a secret scan, and ENQUEUED as a
tuple line in
`~/publish-sequencer-20261227/ENQUEUE-textbook-lpf8-20261227.txt`. The Lane A
sequencer is the sole publisher and was left undisturbed (only the tuple file
was dropped, which is the documented mechanism).

## lau-free-probability 0.1.0 -> 0.1.1

Done by the lane lead (the maths needed reading, not templating).

### Errors found in the shipped code and fixed (each with a regression test)

| Old claim / behaviour | Truth | Fix | Test |
|---|---|---|---|
| `MarchenkoPasturLaw::free_cumulants` returned `λ` for every order | free cumulants of MP(λ) are `κ_n = λ^{n-1}` | `free_cumulants` now returns `λ^{n-1}` | `marchenko_pastur_cumulants_are_lambda_to_the_n_minus_one` |
| `MarchenkoPasturLaw::cauchy_transform` used the discriminant `(z-1)² - 4λz` and the denominator `2λz²` | the Cauchy transform satisfies `λzG² - (z+λ-1)G + 1 = 0`, i.e. `G(z) = [(z+λ-1) - sqrt(z² - 2z(λ+1) + (λ-1)²)] / (2λz)` | formula corrected | `marchenko_pastur_cauchy_transform_matches_the_moment_series` (against the moment series, 3 values of λ, 2 evaluation points) |
| `SemicircleLaw::moment(n)` ignored the centre `μ` (it returned centred moments while its docstring said `E[X^n]`) | `E[X^n] = Σ_{k even} C(n,k) μ^{n-k} (R/2)^k C_{k/2}` | binomial expansion implemented | `semicircle_moment_matches_the_binomial_expansion` (36 cases) |
| `NCPartition::moebius(from, to)` returned `±1` by block-count parity for every pair except `(finest, one_block)` | the NC-lattice Möbius function, computable by inversion on the interval | general inversion implemented (`O(C_n·n)` plus inversion) | `moebius_general_agrees_with_closed_form_on_all_of_nc5` (42 cases), `moebius_inversion_identity_holds_on_all_of_nc4` (91 pairs) |
| `r_transform_numerical` returned `NaN` for every input tried (unbracketed Newton on a density with square-root singularities) | a bracketed solve: support scan, `x = lo + (hi-lo) sin²(t)` quadrature, bisection | rewritten | `numerical_r_transform_recovers_the_semicircle_r_transform` |
| `nth_free_cumulant(moments, n)` panicked for `n > moments.len()` | `f64::NAN` ("not determined by the input") | no panic | `nth_free_cumulant_is_total` |
| `multiplicative_free_convolution` returned `0.0` for orders >= 4 — a plausible-looking wrong number | the general formula needs the Kreweras complement, which the crate does not implement | `f64::NAN` marker instead | `multiplicative_free_convolution_is_partial_and_marks_it` |
| `MarchenkoPasturLaw::pdf` added an atom of mass `1-λ` at 0 for `λ < 1` although the density already integrates to 1 there (measured) | the density carries all the mass for `λ ≤ 1` | atom removed; the `λ > 1` case is documented as a sub-probability density | `marchenko_pastur_density_normalises_and_matches_closed_form` |
| `AgentPopulationModel::limiting_distribution` documented "converges to semicircle" | the average concentrates at the mean (`κ_k/N^{k-1}`); the semicircle is the limit of the `√N`-normalised sum | docstrings corrected | `agent_population_average_concentrates_at_the_mean` |
| `NCPartition::kreweras_complement` documented as "the largest σ with π ∨ σ = 1_n" (which is trivially `1_n`) and is not the classical Kreweras complement | an interval-overlap construction; the classical complement of a `k`-block partition has `n+1-k` blocks | docstring corrected, function labelled a heuristic | `kreweras_complement_is_documented_as_not_classical` |
| `transform::s_transform` documented as the classical S-transform | it is `(1+ψ)/(zψ)` with `ψ = Σ m_n z^n`, which diverges like `1/(m_1 z²)`; the classical S-transform of MP(1) is `1/(1+z)` | README + docstring labelled | `s_transform_is_not_the_classical_s_transform` |
| `free_entropy_microstates` named after the microstates approach but computes the non-microstates formula; the closed form used a different additive constant | two different normalisations, stated as such | docstrings corrected | `free_entropy_estimators_are_finite_and_close` |
| `NCProbabilitySpace::from_moments` panicked on an empty moment list | added the additive `try_from_moments` returning `Err(EmptyMomentSequence)` | additive, no API break | `empty_moment_sequence_is_refused_without_a_panic` |

One false alarm worth recording: the semicircle Cauchy transform was first
"fixed" to the denominator `2`; the moment-series test showed the shipped
formula (`R²/2`) was right (the law has variance `R²/4`, and `G(z) ~ 1/z`
requires the denominator `2σ² = R²/2`). The change was reverted. The test,
not the reading, settled it.

### Deliverables

- `README.md` rewritten as a textbook chapter: thesis, why it exists, prior-art
  note (crates.io queries of 2026-12-27), conventions, four definitions,
  seven theorems with an explicit verification column, a numbered list of
  what the crate does **not** implement, five worked examples with
  hand-checkable numbers, the proving-ground table, the API guide with exact
  signatures, honest limitations, interconnections, and the three routing
  headings (`## Not this? Look next`, `## Goes with`, `## Help improve / expand`).
- The README is included as a doctest (`#[doc = include_str!("../README.md")]`),
  so all seven example blocks are compiled and executed by `cargo test --doc`.
  API-signature listings are fenced as ```text so rustdoc does not try to
  compile them.
- `tests/textbook_invariants.rs` — 33 invariant tests, each naming the claim
  it pins and how (exhaustive case count, sweep range, or comparison against an
  independently derived closed form).
- `CONTRACT.md` + `examples/contract_example.rs` (compile-verified),
  `examples/basic.rs`, `examples/bench.rs` (the proving-ground timings quoted
  in the README).
- Metadata: `documentation`, `readme`, `keywords` (5, each <= 20 chars),
  `categories`, `rust-version`; the unused `nalgebra` dependency dropped;
  version 0.1.0 -> 0.1.1.

### Gates (ProArt WSL2 x86_64, rustc 1.93.1, `CARGO_BUILD_JOBS=2`)

- `cargo fmt --all -- --check` — clean (the repo was not fmt-clean on arrival;
  `cargo fmt --all` reformatted it)
- `cargo clippy --all-targets -- -D warnings` — clean
- `cargo test --all-targets` — 56 unit tests + 33 invariant tests, 0 failures
- `cargo test --doc` — 7 doctests, 0 failures
- `RUSTDOCFLAGS="-D warnings" cargo doc --no-deps` — clean

Secret scan of the diff: no key/token/credential patterns. Pushed to GitHub
(`master`), enqueued as
`("lau-free-probability","0.1.1","lane-textbook-slice8-20261227/lau-free-probability")`.

## lau-derived-topos 0.1.0 -> 0.1.1

Done by a worker agent, reviewed and re-gated by the lane lead.

Errors corrected in the code (worker's report, re-verified by the lane lead):
the `∂² = 0` check multiplied the differentials in the reverse order; the
image basis computed the rank from a wrong nullity relation (and returned an
empty basis for a 2x1 rank-1 matrix); `naturality_square` defaulted a missing
component to index 0 and so answered `true` for a missing square;
`compose` panicked out of range (now `None`); `identity` used `unwrap` (now a
documented panic plus an additive `try_identity`); ragged matrices panicked
(now a zero-extended view plus a `MatrixError`).

Labelled rather than claimed: `is_sheaf` is a stub that always returns `true`;
`compute_ln`/`compute_rn` report a group size, not a derived functor;
`universal`/`existential` do no binding; `consistent` is a duplicate check
without a negation map; `is_topos`, `is_cartesian_closed`, `is_full` and
`is_essentially_surjective` are proxies; `is_iso` is mono and epi.

Deliverables: 1005-line README with a theorem table (20 claims, each with its
verification method and the test that pins it) and a proof sketch for the
internal-logic claim; `CONTRACT.md` (351 lines) plus
`examples/contract_example.rs`, `examples/proving_ground.rs` and
`docs/PROVING-GROUND.md`; `tests/textbook_invariants.rs` (1075 lines, 33
tests) on top of 81 integration tests; metadata and version bump.

Gates re-run by the lane lead after the worker's commit: fmt clean, clippy
`-D warnings` clean, `cargo test --all-targets` 81 + 33 passing,
`cargo test --doc` 7 passing, `RUSTDOCFLAGS="-D warnings" cargo doc --no-deps`
clean. Secret scan clean. Pushed and enqueued as
`("lau-derived-topos","0.1.1","lane-textbook-slice8-20261227/lau-derived-topos")`.

## Remaining in this slice

- lau-kahler-geometry, lau-categorical-homotopy, lau-singular-spde and
  lau-gravity-field are in flight with worker agents; each will be reviewed,
  re-gated, secret-scanned, pushed and enqueued the same way, and the
  DOCS-COVERAGE ledger updated only for crates that are actually enqueued.