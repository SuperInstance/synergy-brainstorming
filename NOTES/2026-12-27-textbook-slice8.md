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

**0.1.2 follow-up.** The 0.1.1 README still carried three wrong numbers in the
Marchenko-Pastur section: the free-cumulant power, the Cauchy-transform
discriminant and the moment series. A published README that states a wrong
number is not left as it is, so the corrections went out as 0.1.2 with the
same gates re-run. Published and registry-verified; the ledger records 0.1.2.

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

## lau-kahler-geometry 0.1.0 -> 0.1.1

Worker agent; reviewed and re-gated by the lane lead.

Errors corrected in the code: `KahlerEinsteinMetric::new` claimed to verify
`Ric = λg` and never did (dead branch) — now documented, with an additive
`verify_einstein_condition`; `satisfies_first_bianchi` claimed the first Bianchi
identity but is a three-term component sum that the crate's own space form
fails — relabelled; `hard_lefschetz_is_isomorphism` compares two always-equal
binomials — relabelled; `holomorphic_bisectional_curvature` ignored its metric
argument; `real_metric` returns `n×n Re H` rather than an induced Riemannian
metric; `volume_form` mixed up `det H` and `sqrt|det Ω|`; `from_matrix` panicked
on a 0×0 matrix. Panicking paths gained additive `try_*` variants
(`try_to_hermitian_metric`, `try_covariant_derivative`, `try_get`,
`try_from_curvature`, `try_scalar_curvature`).

Labelled rather than claimed: the crate never differentiates a metric, so
every curvature it builds is flat or chosen by hand; the space-form tensor is
a model, not derived curvature; the Hodge/Lefschetz operators are placeholders.

Gates re-run by the lane lead: fmt clean, clippy `-D warnings` clean, 70 unit
+ 20 invariant tests passing, 7 doctests passing, rustdoc `-D warnings` clean.
The lane lead additionally dropped the crate's unused `serde` dependency
(patch, non-breaking) and re-ran every gate. Secret scan clean. Pushed and
enqueued as `("lau-kahler-geometry","0.1.1", ...)`.

## lau-gravity-field 0.1.0 -> 0.1.1

Worker agent; reviewed and re-gated by the lane lead.

Errors corrected in the code: "energy always decreases" is false — the
forward-Euler step of the graph heat equation is only energy-non-increasing
when `dt·d_max ≤ 1` (counterexample pinned); "coupling·dt < 1 suffices" was
insufficient, so `max_weighted_degree` was added; the attractor magnitude is
`strength/d`, not `strength/d²`, and the guard is a discontinuity; the
consensus limit is the *unweighted* mean, not a weighted centre of mass;
`rate_of_change` ignored `room_id` and panicked on backwards timestamps — now
global and `None` for backwards time; `max_weighted_degree` counted
connections to missing rooms.

Gates re-run by the lane lead: fmt clean, clippy `-D warnings` clean, 65 unit
+ 30 invariant + 1 contract-example test passing, 11 doctests passing, rustdoc
`-D warnings` clean. Secret scan clean. Pushed and enqueued as
`("lau-gravity-field","0.1.1", ...)`.

## lau-categorical-homotopy 0.1.0 -> 0.1.1

Worker agent; reviewed and re-gated by the lane lead.

Errors corrected in the code: `relative()` ignored its subspace; the order of
`AbelianGroup::zn(0)` was `Some(0)` instead of `None`; `image()` overwrote
column entries instead of accumulating them; `contractible()` accepted a
self-loop; `nearest` panicked on `NaN` (now total, with `try_nearest`);
`SparseMatrix::apply`/`image` could index out of bounds (malformed entries
are now ignored and the arithmetic saturates through `i128`); the 0.1.0
README claim `π₁(S¹) = ℤ` was false and was deleted — the crate holds one class per
base point.

Gates re-run by the lane lead: fmt clean, clippy `-D warnings` clean, 81 unit
+ 32 invariant tests passing, 53 doctests passing, rustdoc `-D warnings`
clean. Secret scan clean. Pushed and enqueued as
`("lau-categorical-homotopy","0.1.1", ...)`.

## lau-singular-spde 0.1.0 -> 0.1.2

Worker agent; reviewed and re-gated by the lane lead.

Errors corrected in the code: the one-loop mass counter-term of
`Phi4Renormalization::compute` carried the ultraviolet power
`Lambda^(2(D-2))` instead of the tadpole power `Lambda^(D-2)`, because the
factor was counted twice; `FixedPoint::gaussian(d)` panicked with an integer
underflow for `d > 4` and `FixedPoint::kpz(d)` for `d > 2`, both now compute in
`f64`; `discrete_laplacian` did not annihilate constant vectors on the
degenerate grids `n = 1` and `n = 2` (the two periodic neighbours were
assigned instead of added), and now is the periodic centred-difference
operator on every grid; `WickProduct::evaluate` returned `NaN` for orders five
and above at zero variance and now returns the `sigma -> 0` limit `u^n`;
`rescale` panicked with an integer underflow on an empty input vector.

The README also documents, as heuristics rather than textbook constructions,
that the one-loop counter-term rule is not BPHZ, that the Hoelder losses are
hard-coded, and that the KPZ and Tracy-Widom constants are tabulated. The
`is_critical` / `correlation_length` pair is labelled a scaling placeholder
with the critical mass `-coupling / 2`, not the Ising value.

Gates re-run by the lane lead: fmt clean, clippy `-D warnings` clean, 126 unit
+ 47 invariant tests passing, 8 doctests passing, rustdoc `-D warnings` clean.
Secret scan clean. Pushed.

**Registry rejection and the 0.1.2 follow-up.** The 0.1.1 upload was rejected
by crates.io: `"regularity-structures" is an invalid keyword (keywords must
have less than 20 characters)`. The keyword is 21 characters. The published
0.1.0 carried `regularity`, so the manifest had drifted. The keyword was
restored to `regularity` and the release moved to 0.1.2; no library behaviour
changed between the two attempts, and the CHANGELOG says so. The sequencer
records a failed version in its own state and does not retry it, and its state
file was left untouched on purpose, so the fix had to go out as a new version
rather than a retry of 0.1.1. Enqueued as
`("lau-singular-spde","0.1.2", ...)`, published and registry-verified
(`registry_verify=OK`).

## Remaining in this slice

None. All six claimed crates are finished, pushed, published and
registry-verified, and each is recorded in the DOCS-COVERAGE ledger.

## Summary

| Crate | Published version | Registry |
|---|---|---|
| lau-free-probability | 0.1.2 | `registry_verify=OK` |
| lau-kahler-geometry | 0.1.1 | `registry_verify=OK` |
| lau-derived-topos | 0.1.1 | `registry_verify=OK` |
| lau-categorical-homotopy | 0.1.1 | `registry_verify=OK` |
| lau-gravity-field | 0.1.1 | `registry_verify=OK` |
| lau-singular-spde | 0.1.2 | `registry_verify=OK` |

Every crate above was published by the Lane A sequencer, never by this lane.
The lau family row in DOCS-COVERAGE.md moves from 29 done / 70 remaining to
30 done / 69 remaining. No crate was blocked in this slice.
