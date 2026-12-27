# SCOUTING — Rust science gaps & any-language gaps (2026-12-27)

Casey: "there's a lot that hasn't been done properly in rust for our science
and a lot that hasn't been done in any language."

Method: crates.io API (`/api/v1/crates?q=TERM`, `/crates/NAME`), downloads /
version / last-update API-returned 2026-12-27. SuperInstance's own crates
excluded as evidence of coverage. ★ = not done properly in any language
(assessment, not API-verifiable). Caveat: keyword search — "0 hits" means no
crate named/described that way; a differently-named implementation could exist
but would not constitute ecosystem coverage at these download levels.

## The pattern

The empty cells are consistently **certificates and honesty**: mixing bounds,
identification bounds, cost receipts, invariant proofs, budget conservation.
Estimation / generation / convergence are crowded; *checkable claims about*
estimation / generation / convergence are not. That is the
conservation-core / which-way thesis — gaps 5, 6, 8–11 compose into one
programme, not eleven crates.

## Ranked build list

| # | Gap | Evidence (verified) | Proper looks like | Size | Proving ground |
|---|---|---|---|---|---|
| 1 | Multi-valued logic algebra (Kleene/Łukasiewicz/Bochvar/Belnap-4, implication, proof-checked tables) | `tribool` 15,898 dl; `ternary` 9,927 dl, last 2015; `balanced-ternary` 15,239 dl v3.1.0 (arithmetic solved — don't rebuild); `strong-kleene` 51 dl | One `Logic` trait, per-system tables generated & exhaustively verified, Belnap bilattice, SQL-NULL interop | S | Exhaustive table proofs; fleet ternary crates as consumers |
| 2 | Bias-corrected entropy/divergence estimators (Rényi, min-entropy, MI, transfer entropy, CIs) | `entropy` 382k dl (Shannon of bytes only); `infomeasure` 336 dl; no mathematical `renyi` | Miller–Madow/NSB/jackknife, KSG kNN MI, error bars, estimator refuses when n≪support. Extends entropy-codec R=L−H | M | Thor Monte-Carlo bias curves vs known distributions |
| 3 | Information geometry with certificates (dual e/m-geodesics, α-connections, Bregman projections, natural gradient) | `amari-info-geom` 9,107 dl v0.25.0 active — gap is narrower | Validated dual-flat structure, projection theorems with numeric certificates, natural-gradient on belief simplices | M | Natural-gradient vs Adam, ill-conditioned | **BUILT lane-D: info-geometry-cert.**
| 4 ★ | Operator-valued free probability (subordination, free entropy χ, finite-N corrections) | `free-probability` 25 dl; `freecps-core` 37 dl (ours, scalar); `rmt` 1,796 dl | Robust subordination solver, Cauchy-transform numerics with error bounds, random-matrix cross-validation. Paper math + Mathematica notebooks elsewhere | L | Thor large random matrices, NN Hessian spectra |
| 5 ★ | Mixing certificates for Markov chains (Doeblin, coupling bounds, spectral-gap→t_mix honest constants, Ulam) | `markov-chain-mixing` 0, `doeblin` 0, `hitting-time` 0, `transfer-operator` 1 irrelevant; ergodic crates are ours | Emit checkable bound or "cannot certify" — honest uncertainty for dynamics | M | Chains with analytic t_mix; fleet gossip as subject |
| 6 ★ | Partial identification / imprecise probability (Manski bounds, credal sets, sensitivity sweeps) | `partial-identification` 1 irrelevant, `imprecise-probability` 1, `credal` 1, `affine-arithmetic` 0; `conformal-prediction` 539 dl (coverage ≠ identification) | `Estimate::Point/Bounded/Unidentified` typestate, affine-arithmetic bound propagation. Sibling to which-way/by-bearing | M | Replicate Manski/HonestDiD textbook bounds |
| 7 | Anytime-valid inference (e-values, confidence sequences, safe sequential testing) | `wald` 73 dl, `risksieve` 257 dl, `canary-machines` 77 dl — no general e-process library | Composable e-values, Ville guarantees in types/docs, peek-proof A/B + drift monitors | S–M | Agent-eval early stopping; type-I under peeking sims |
| 8 ★ | Portable deterministic cost algebra (fuel receipts, host-call pricing, cross-VM cost equivalence) | `wasmtime` fuel solved but runtime-private; `wasm-instrument` dead 2022; `keleusma` 727 dl WCET niche | Signed cost ledger (conservation-core shaped), budget conserved across VM+host boundary | M | Same program, three runtimes, compare receipts | **BUILT lane-D: cost-algebra.**
| 9 ★ | Invariant-preserving coordination (escrow/bounded CRDTs, budgeted gossip, merge that rejects invariant violations) | `automerge` 1.09M dl, `yrs` 6.19M dl (convergence solved); `gossip` 5,479 dl last 2020; `push-sum` 0 | Merge provably preserves declared invariant or escrows explicitly; per-round budget as a type. Fleet-shaped | L | Multi-box agent budget ledger, partition tests |
| 10 ★ | Semantic invariant-checked generation + verified traces (proof-carrying generation) | `llguidance` 2.59M dl (syntax solved); `verified-generation` 0, `trace-verification` 0 | Generator untrusted; trace = steps + invariant witnesses; tiny auditable checker rejects on drift | M | Thor local models; checker on Orin |
| 11 ★ | Budget-typed APIs (linear budget tokens, multi-resource: tokens/$, time, privacy ε) | `governor` 106M dl (rate limit only); `typestate` dead 2021; `smartnoise_runtime` DP dead 2022 | `Budget<R>` move-only, split/merge with conservation proof, ε-ledger | M | Fleet API spend first consumer; compile-fail tests |
| 12 | Lattice reduction, modern (LLL/BKZ, exact, invariant-checked) | `lll-rs` 5,903 dl last **2020-04**; `latred` 169 dl | Maintained LLL/BKZ with quality certificates (Hermite factor receipts) | M | Known-lattice benchmarks vs fplll results |
| 13 | Optimal transport, maintained (Sinkhorn with error bounds, exact small-n) | `rust-optimal-transport` 5,388 dl last **2022-02** | Sinkhorn with convergence certificates, unbalanced OT, deterministic | M | Analytic 1D/2D cases, POT (Python) parity |
| 14 | Sheaf/spectral beyond ours (persistent sheaf cohomology, sheaf NN primitives) | `sheaf` 641 dl v0.3.1; sheaf-spectral/lau-* are ours; `persistent-homology` 75 dl | Persistent sheaf cohomology with exact rational option; stalk-typed API | M–L | Known-topology fixtures, barcode parity vs ripser | **BUILT lane-D: sheaf-persistence (exact Q).**
| 15 | Exact geometric arithmetic (Pythagorean triples, Eisenstein integers, drift-free) | `pythagorean-hodographs` 13,064 dl last 2023; eisenstein hits are ours | Integer-exact triples/Eisenstein ops, no f32 anywhere, drift = 0 by construction | S–M | 10^8-op drift test: exact vs f64 accumulation |

## Not gaps — do not rebuild

Balanced-ternary arithmetic (`balanced-ternary` v3.1.0), Wasm fuel
(`wasmtime`), grammar-constrained decoding (`llguidance`), CRDT convergence
(`automerge`/`yrs`), rate limiting (`governor`), Shannon entropy of bytes
(`entropy`), interval arithmetic (`inari` 72,870 dl v2.0.2 active),
geometric algebra (`clifford` 16,941 dl, `amari` 3,324 dl), entropy coding
(`constriction` 42,068 dl).

## Feed order for builders

Cheapest first wins: #1, #7, #15 (S, pure tables/exactness), #2 (extends
entropy-codec). Highest novelty / publishable claims: #4, #6, #9, #10.
Programme core (certificates & honesty): #5, #6, #8, #9, #10, #11 — build
these as one interlocking family on conservation-core, not eleven islands.

## Second scout lane: certified/exact/typed composition layer

Headline: in sheaf/spectral/conservation/Eisenstein niches SuperInstance *is*
most of the ecosystem; scalars are well served (num-rational, malachite,
petgraph, faer — all float/scalar, no invariants). Gaps are the layer above.

| Gap | Evidence | Size | Proving ground |
|---|---|---|---|
| Constraint budgets as linear types (split/merge/spend, compile-time) | budget-context 68 dl; invariant 4,128 dl last **2016**; rest are rate-limiters | M | trybuild compile-fail (double-spend/leak); Σ leaves = root property test |
| Certified spectral gap / Cheeger bounds | no external cheeger/graph-laplacian hit; float eigensolvers give numbers not certificates | M | Known spectra enclosed exactly; independent checker |
| Exact integer linear algebra (SNF/HNF, integer kernel, Bareiss) | neco-linear-exact 437 dl; SNF search surfaces only a symbolic CAS | M–L | U·A·V=S parity; Betti numbers vs hand values. Unlocks sheaf ℤ-cohomology + exact Hodge |
| Sheaf morphisms + exact ℤ-cohomology (torsion) | external `sheaf` 641 dl hierarchy only; rest ours | L | ℤ/2 torsion in H¹; long-exact-sequence parity |
| Discrete variational/Noether integrators + invariant ledger | cons-laws 18k dl last 2022; noether crate is abstract algebra | M | Kepler 10⁶ steps, invariant drift = 0 exact |
| Rational rotations SO(2,ℚ)/SO(3,ℚ) + holonomy | pythagorean-hodographs 13k dl last 2023 (splines) | S–M | Closed-loop holonomy = identity exactly |
| Root lattices Aₙ/Dₙ/E₈ exact quantization + CVP certificates | E8 only buried in vector-DB internals; A₂ ours | M | E8 covering radius on deep holes; brute-force parity |
| Gaussian/Eisenstein prime factorization (ℤ[i], ℤ[ω] UFD) | gaussiant 14k dl last 2022 | S | Factor–multiply-back parity; norm certificates |
| Deadband filter as provable primitive (no-chatter guarantee) | hysteresis 10k dl last 2023; pieces exist, composition doesn't | S–M | Adversarial noise: event count ≤ bound, zero chatter |
| Invariant-typed ledger (balanced-by-construction + Merkle) | crowded but split: hash-chain ≠ accounting types | M | Balance invariant under posting fuzz; replay = same root |
| Exact combinatorial Hodge/DEC over ℤ | dexterior/cartan-dec are float/manifold | M | Exact reconstruction; harmonic dim = Betti |
| Stern–Brocot / continued fractions / PSLQ exact | only ours + two micro-crates | S | Best-approximation vs brute force; PSLQ recovers π/e/√2 relations |

Highest leverage: budget linear types, exact integer LA (unlocks sheaf
ℤ-cohomology + Hodge), certified spectral gap. Cheapest: Gaussian/Eisenstein
factorization, Stern–Brocot/PSLQ, rational rotations.
