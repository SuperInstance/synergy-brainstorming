# Estate beginnings — survey, ranking, combinations

Lane F, 2026-12-27 (AKST). Casey: *"we have a lot at superinstance that
could be used. keep improving. so much was just the beginning of ideas
left to make sure they weren't forgotten."* Lens: mine beginnings,
finish valuable ones properly, combine where the negative space shows
the unasked question. Nothing valuable stays a sketch.

## Deficits first

- **5,421 public repos** under SuperInstance (gh API, 2026-12-27
  ~01:30 AKST): 4,592 own, 829 forks, 17 archived. Own repos by
  primary language: Rust 1,987, Python 1,163, none 464, TypeScript
  ~300, the rest long-tail.
- **752 crates already on crates.io** (registry API, user_id 398500).
  The Dec 26 drive published the visible estate; what remains is the
  submerged part.
- **3,732 own repos have no same-named crate** (quilt-* excluded per
  standing gate): Rust 1,438, Python 1,018, no-language 441.
- The unpublished Rust mass is **swarm siblings, not beginnings**:
  `ternary-*` 269 and `lau-*` 215 unpublished repos sit next to 87+
  ternary and 99+ lau crates already published. Publishing each
  sibling is negative value — name pollution and maintenance surface
  with no new question answered. 61 unpublished `*-rs` repos duplicate
  an already-published crate of the base name.
- 80 own repos are empty (size 0), 343 have no description, 304
  no-language repos are <20 KB — the April 2026 idea-seed layer
  (one README per idea, e.g. `Murmurer`, `activelog`,
  `fishermanscopilot`). These are memory, not code; they stay as
  timestamped seeds until one earns a build. Never delete repos.
- 2,983 own repos have not been pushed since before 2026-09-01. The
  July 12 2026 batch is the great sketch layer: hundreds of small
  Rust repos, each one idea, most with inline tests, many with CI,
  almost none published, READMEs ranging from textbook to fiction
  (examples that do not compile against the code beside them).

## Method

gh API metadata for all 5,421 repos (name, description, language,
size, pushed_at, fork/archived, license) via Oracle; crates.io
registry set subtracted; quilt-* excluded; forks excluded. Candidates
scored on math/constraint/agent-tooling keywords, sketch size
(3–400 KB), staleness (untouched by the Dec 26 sweep), then the top
~30 inspected by tree/README/source sampling (file counts, tests, CI,
README bytes) and the top 8 read in full. A beginning ranks high when
its question is crisp enough that correctness is *provable* — a
theorem a test can pin — and low when its README claims exceed what
any test could check (unverified GPU-experiment numbers, "research
grade", consciousness). Finish-value ÷ effort, not novelty.

## Ranked top 10 beginnings

| # | repo | state found | finish move | value/effort |
|---|---|---|---|---|
| 1 | `discrete-bayes-rs` | 6 modules, 42 tests, CI; README is a fleet-links sketch, no install/API; `bayes_factor` computes posterior odds (wrong name, wrong formula); Beta pdf returns 0 at endpoints for all α,β (false for α≤1); negative "probabilities" accepted | fix semantics + validation, textbook README, metadata, publish | high / low |
| 2 | `spectral-cayley` | 10 tests, no CI, no metadata; README example calls `CayleyGraph::new(group_table, …)` and `conservation_ratio()` — neither exists; `complete(n)` builds a path graph, not K_n; `expansion()` silently samples ≤1000 masks; diameter ignores unreachable nodes | fix `complete`, exact-or-labelled expansion, validation, CI, textbook README, publish | high / low |
| 3 | `ternary-constraint` | 23 KB, 21 tests, CI; AC-3 revise accepts a value if *any* constraint on the pair supports it (must be *all*); unary constraints invisible to AC-3; `TernaryDomain::single(5)` is a legal domain | fix AC-3, domain validation, deterministic ordering, textbook README, publish | high / low |
| 4 | `si-gradient-flow` | "Proof of concept", 18 tests, no CI, no metadata; Armijo line search evaluates the unconstrained point then projects — the descent guarantee is void exactly where the constraint binds; velocity keeps its normal component and fights the projection; README claims "momentum ≥ vanilla" (false in general) | projected-gradient line search, project velocity, honest claims, CI, publish | high / low |
| 5 | `lau-scheduling-theory` | 14 modules, 33 KB integration tests, CI, 13 KB README; depends on serde+nalgebra (likely unused); optimality claims (SPT/EDD/Johnson/Moore–Hodgson) need per-theorem audit before they can be printed | audit each optimality theorem against brute force on small instances, drop unused deps, publish | high / medium |
| 6 | `ternary-pareto` | 7 modules + integration tests, CI; hypervolume/dominance are provable; overlaps the ternary swarm but Pareto front is a standalone question | audit hypervolume vs brute force, textbook README, publish | medium / low |
| 7 | `tropical-algebra` | 9 KB, max-plus semiring + spectral + ReLU equivalence claim; the semiring core is textbook-crisp, the ReLU claim needs its exact statement | finish semiring core, state ReLU theorem precisely or cut it, publish | medium / low |
| 8 | `sheaf-dynamics` + `sheaf-agents-rs` + `terminal-sheaf-harness` | three sketches of one idea (cellular sheaves, sheaf Laplacian, H¹ obstruction); harness wraps agents-rs, dynamics re-derives it | combine into one sheaf core (see Combinations), publish once | high / medium |
| 9 | `crdt-map` (+ `crdt-core`, `fleet-crdt`, `oxide-crdt`, `crdt-*` atoms) | GCounter/PNCounter/LWW/ORSet in one repo, atoms scattered in five more; CRDT laws (commute/assoc/idempotent) are exhaustively testable | one `crdt` core with law tests, atoms become examples | medium / medium |
| 10 | `algebraic-geometry` | 9 modules incl. Gröbner bases, README 1.5 KB sketch, serde+nalgebra deps; correctness surface is large (monomial orders, Buchberger termination) and a wrong theorem here is worse than a stub | audit Buchberger against known bases first; publish only what the tests pin | medium / high |

Runners-up, same treatment when a lane frees: `entropy-code`
(Kraft inequality is a one-theorem crate), `transfer-entropy`,
`spectral-deadband` (deadband-as-spectral-gap is a Casey-native idea;
no CI), `warp-vote-consensus`, `graph-neural` (claims need shrinking
to what the code does), `rg-flow` and `coordination-topology`
(Python; port-or-package decision), `conservation-tomography`
(inverse problem; needs an identifiability statement before code),
`fleet-phase`/`fleet-manifold` (headline numbers unverified — audit
or retract the numbers, then finish), `ternary-proof` (overlaps
trit-algebra finished 2026-12-27; fold its challenge-response into
that line instead of publishing a rival).

Explicitly **not** beginnings to finish as-is: the 484 unpublished
ternary/lau siblings (combine, don't publish), the 61 `*-rs`
duplicates of published crates (the published one is canonical), the
April idea-seeds (memory layer), forks (829; upstream's work), and
quilt-* (gated).

## Combinations — the negative space

1. **The si-* proof-of-concept series is one crate wearing 35
   costumes.** `si-curvature-agent`, `si-gradient-flow`,
   `si-variational-agent`, `si-conservation-diffusion`,
   `si-topological-protect`, `si-sheaf-gossip`, `si-renyi-entropy`,
   `si-symplectic-gossip`, `si-tropical-transport`, … each is
   "one mathematical lens on agent fleets", 5–22 KB, same shape.
   The unasked question: *what is the shared type?* Every PoC takes
   an agent interaction graph / state vector and returns a scalar
   diagnostic. A `fleet-diagnostics` core — graph + state in,
   named diagnostic with units and a null model out — turns 35
   sketches into 35 measurements of one instrument, and forces each
   lens to state what it predicts against the null. Lane F finishes
   `si-gradient-flow` standalone tonight as the first calibrated
   instrument; the core is the follow-up.
2. **Sheaf sketches × obstruction-consensus.** `sheaf-dynamics`,
   `sheaf-agents-rs`, `persistent-sheaf-rs`, `sheaf-coherence-rs`
   and tonight's `obstruction-consensus` all circle H¹ as
   "disagreement that communication cannot fix". One sheaf-Laplacian
   core with the obstruction reading as its headline theorem deletes
   four sketches. (COMBINATIONS.md #3/#9 territory — coordinate.)
3. **CRDT atoms × fleet state.** `crdt-gcounter/gset/lwwreg/orset/
   pnvector` (Sept batch) + `crdt-map` + `fleet-crdt` +
   `oxide-crdt`: the atoms are the examples, `crdt-map` is the core,
   fleet/oxide are applications. Law-tested core, applications as
   examples — same move as trit-algebra for ternary.
4. **Tropical cluster.** `tropical-algebra`, `tropical-geometry-rs`,
   `tropical-attention`, `si-tropical-attention`,
   `si-tropical-transport`, `lau-tropical-geometry-agents`: one
   max-plus semiring core; attention/transport are theorems *about*
   it, not separate crates.
5. **Entropy cluster.** `entropy-code`, `transfer-entropy`,
   `si-renyi-entropy`, `entropy-conservation-rs`, `entropy-lint`:
   estimators vs codes vs diagnostics are three different questions
   sharing one vocabulary; a shared `entropy` core must not blur
   them — the negative space is the *estimator* question (bias at
   small n), which none of the sketches asks.
6. **Constraint × everything.** `ternary-constraint` (finished
   tonight) is the discrete CSP atom; `constraint-playground`,
   `tonnetz-constraints`, `fleet-constraint` (Python, AGPL — license
   decision needed), `constraint-physics` are its applications.
   The unasked question is the handoff type: a solved assignment
   with a *certificate* (which constraints bound it) that other
   crates can consume.

## Finished tonight (lane F)

Updated as each lands; registry-verified or it does not count.

All four pushed to GitHub 2026-12-27 with fmt/clippy/test green on
the ProArt (cargo 1.93.1) and queued for crates.io through a detached
finisher with 660 s pacing and registry verification
(`~/lane-f-20261227/publish.log` on the ProArt); a crate counts as
published only when the registry API returns it.

- `discrete-bayes-rs` 0.1.0 — `bayes_factor` was posterior odds;
  split into `posterior_odds` + true Bayes factor requiring the
  prior. Beta pdf endpoints now return the limits (∞ / β / 0),
  `mode()` is `Option`, negative/non-finite probabilities rejected,
  classifier guards (empty training set, out-of-range feature
  values, α ≤ 0). 45 tests. Textbook README.
- `spectral-cayley` 0.1.0 — README example called nonexistent APIs;
  `complete(n)` built a path, now K_n (all transpositions);
  `expansion()` silently sampled, now exact-or-`None`
  (`edge_expansion`, n ≤ 22); diameter is `Option` (`None` =
  disconnected); permutation validation; CI added (none existed).
  Spectra pinned against closed forms for C_n, K_n, Q_d. 9 tests.
- `ternary-constraint` 0.1.0 — AC-3 accepted a value supported by
  *any* constraint on a pair; now *all*, plus unary filtering and
  AllDifferent arcs. Out-of-range domain values panic instead of
  being silently dropped. Deterministic variable ordering. 25 tests,
  including the AllDifferent-on-4-vars arc-consistent-but-unsat
  witness. Textbook README.
- `si-gradient-flow` 0.1.0 — Armijo line search tested the
  unprojected point, voiding descent under a binding constraint;
  now projected Armijo with monotone-descent regression test.
  Velocity projected to the tangent space; constructor projects the
  start point; "momentum ≥ vanilla" claim retracted (it is false;
  the example shows it losing). CI added (none existed). 22 tests.

Next lane picks from the ranking: `lau-scheduling-theory` audit
(#5), `ternary-pareto` (#6), `tropical-algebra` (#7), then the
combination cores (si-* diagnostics instrument, sheaf core, CRDT
core, tropical core).
