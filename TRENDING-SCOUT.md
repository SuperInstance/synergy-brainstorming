# TRENDING-SCOUT — cutting-edge ideas in other languages, missing in Rust (2026-12-27)

Casey: "scout trending and cutting edge ideas that are in other languages but
have not yet been made in rust and think what would be high-value to the world."

Method: survey of Python / Julia / OCaml-Haskell / Go / Zig / C++ / JS-TS
ecosystems (2025–2026 trending + proven-valuable), every Rust-absence claim
verified against the crates.io API 2026-12-27 (`/api/v1/crates?q=TERM` and
`/crates/NAME`; downloads/version/last-update as returned). Caveat, same as
SCOUTING.md: keyword search — "0 hits" means no crate named/described that
way; a differently-named implementation could exist but would not constitute
ecosystem coverage at these download levels. Inadequacy judgements are from
registry metadata, not code audits. SuperInstance's own crates excluded as
evidence of coverage. Ranked by value to the world × fit with our science
(constraint theory, exact arithmetic, agent tooling, scientific computing).

## The pattern

Other ecosystems' frontier is **modeling layers and adaptive loops**, not
solvers: Julia models equations acausally and compiles them; Python models
convex problems in DCP and canonicalizes them; BoTorch/Ax close the loop
between a surrogate model and the next experiment; Pluto/marimo make the
notebook a reactive dataflow. Rust has the solvers, the speed, and the type
system to make these *checked* — disciplined convexity verified at
construction, budgets as types, acquisition under hard constraints — and
almost none of the layers. That is the picks-and-shovels opening.

## Ranked list

| # | Idea (origin) | What it does | Rust status (verified) | Proper Rust version | Size |
|---|---|---|---|---|---|
| 1 | **Bayesian optimization / adaptive experimentation** (Python BoTorch + Ax, Meta) | GP surrogate + acquisition functions choose the next costly experiment; constrained, multi-objective, batch | `bayesian-optimization` search **0 hits**, name 404; GP crates tiny (`anofox-ml-gaussian-process` 3.8k dl, `sklears-gaussian-process` 1.2k) | GP regression with calibrated uncertainty, EI/UCB/knowledge-gradient, **hard constraint budgets in acquisition**, deterministic seeding, experiment ledger. ★ started tonight: `bayesopt-core` | M |
| 2 | **Acausal equation-based modeling** (Julia ModelingToolkit; Modelica) | Declare components + connections, equations compile to ODE/DAE; conservation detected and used to reduce | `modeling-toolkit` **0 hits**; `acausal` 5 dl alpha (2026-12-23) | Component/connector types, index reduction, conservation-law detection (our home turf), compile to diffsol-style solvers | L |
| 3 | **Disciplined convex programming modeling** (Python CVXPY; Julia JuMP/Convex.jl) | Write the math, DCP rules prove convexity at construction, canonicalize to conic form, any solver | `convex-optimization-modeling` **0 hits**; solvers exist (Clarabel etc.), modeling layer does not | Expression AST with curvature in the type system, atom library, canonicalization with certificates, solver traits | L |
| 4 | **Labeled N-d arrays** (Python Xarray) | Dimensions/coords/attrs on arrays; align by label, groupby/resample; climate/ocean/satellite grids, NetCDF/Zarr | `labeled-array` **0 hits**; `xarray` 6.4k dl stale 2024-07 | Named dims checked at compile time where possible, label alignment, chunked/lazy backend, NetCDF/Zarr IO. Directly useful for Sitka ocean/weather data | M–L |
| 5 | **Optimal transport suite** (Python POT; Julia OptimalTransport.jl) | Sinkhorn, exact EMD, Gromov-Wasserstein, barycenters, unbalanced/partial, differentiable | `rust-optimal-transport` 5.4k dl **dead 2022-02**; `optimal-transport` dead 2020-09 | Log-domain Sinkhorn with convergence certificates, sliced Wasserstein, GW, mass-budget (conservation) formulation | M |
| 6 | **Symbolic regression / equation discovery** (Julia SymbolicRegression.jl + Arborist.jl; Python PySR) | Evolve equations from data, Pareto frontier accuracy/complexity; Arborist adds LLM-as-mutation (FunSearch/AlphaEvolve pattern) | `symbolic_regression` 538 dl; `genetic-programming` top hit 95 dl | Fast expression evaluator (DynamicExpressions-style), dimensional-analysis-aware search, LLM mutation operator trait, exact-arithmetic simplification | M–L |
| 7 | **Probabilistic programming** (Julia Turing; Python PyMC/NumPyro; Stan) | Model as program, NUTS/VI/SMC inference, posterior predictive checks | `hamiltonian-monte-carlo` **0**, `variational-inference` **0**, `sequential-monte-carlo` **0**; `mcmc` 4.5k dl | Gradient-based NUTS with divergence diagnostics, VI, SMC; honest refusal when geometry is bad | L |
| 8 | **Reactive notebooks** (Julia Pluto; Python marimo; JS Observable) | Notebook as dataflow graph; edit a cell, dependents recompute; no hidden state | `reactive-notebook` **0 hits**; `notebook` 879 dl | Cell dependency graph (quilt incremental computation is adjacent), deterministic re-execution, plain-text notebook format | L |
| 9 | **Deterministic simulation testing** (Zig TigerBeetle VOPR; C++ FoundationDB) | Whole system in a deterministic simulator; seeded faults, time, network; bugs replay exactly | `deterministic-simulation` search returns unrelated crates; no DST framework found | Deterministic runtime trait (clock/RNG/IO injected), fault injection, seed-replay harness for agent fleets | M–L |
| 10 | **Document understanding for LLMs** (Python Docling, MarkItDown, Marker) | PDF/Office → structured markdown with layout, tables, reading order, grounding | `markitdown` 19.5k dl exists; `docling_rs` 348 dl — layout/table/OCR pipeline is the gap | Layout analysis + table structure + provenance spans (LangExtract-style grounding), pure-Rust PDF path | M–L |
| 11 | **Factor graphs / SLAM** (C++ GTSAM, g2o, Ceres) | Nonlinear least squares over factor graphs; pose-graph optimization, bundle adjustment | `factorgraph` 10 dl; `nonlinear-least-squares` **0 hits**; `slam` top 121 dl | Sparse LM/Gauss-Newton with exact Jacobians, manifold types (SO3/SE3 exact rotors), incremental smoothing | L |
| 12 | **System dynamics** (Vensim/Stella; Python PySD; Julia WorldDynamics) | Stock-flow modeling, feedback loops, policy simulation | `system-dynamics` top hit 12 dl | Stock/flow/converter types with unit checking, conservation audits per stock, Vensim/XMILE import | M |
| 13 | **Sensitivity & UQ** (Python SALib; Dakota C++) | Sobol indices, Morris screening, polynomial chaos, sparse grids | `salib` 88 dl; `polynomial-chaos` **0**; `sensitivity-analysis` top 49 dl | Sobol/Morris/FAST with CIs, PCE with exact quadrature, refusal when estimator variance too high | M |
| 14 | **Model predictive control** (Python do-mpc/CasADi; Julia ModelPredictiveControl.jl) | Receding-horizon optimal control with constraints, real-time iteration | `model-predictive-control` **0 hits**; `optimal-control` top 268 dl | QP/NLP shooting with constraint budgets, warm-start, embedded no_std core for sensor drivers | M–L |
| 15 | **Topological data analysis** (C++/Python Ripser, GUDHI) | Persistent homology, Mapper, persistence diagrams with bottleneck distances | `topological-data` **0**; `persistent-homology` 75 dl | Vietoris–Rips persistence with exact filtration, diagram distances, sheaf-cohomology bridge | M |
| 16 | **Algebraic effect systems** (OCaml 5 + Eio; Haskell heftia/effectful) | Effects as typed operations with handlers; direct-style IO, structured concurrency | `effect-system` search weak (54k dl hit is a haft library); Rust async has no handler semantics | Effect rows via traits, handler interpreters for agent tool-use (budget/perception effects as handlers) | L |
| 17 | **Mergeable / local-first store** (OCaml Irmin; TS ElectricSQL, Zero, TanStack DB IVM) | Branchable, mergeable data store; incremental view maintenance sync | `mergeable-store` **0 hits**; differential-dataflow exists but heavyweight | Lightweight IVM (d2ts-style), CRDT with invariant preservation (SCOUTING #1), SQLite-backed | L |
| 18 | **Math animation** (Python Manim) | Programmatic mathematical animation, morphing equations/geometry | `bevy_manim` 2k dl **dead 2021-06**; `manim` search top 75 dl | Scene graph + exact geometry morphs, render via wgpu, textbook-figure pipeline | M |
| 19 | **Explainability** (Python SHAP) | Shapley-value explanations, TreeSHAP exact for tree ensembles | `shap` 2.2k dl 2024-01; `treeshap` 28 dl | Exact TreeSHAP, KernelSHAP with CIs, conservation check (attributions sum to output) | M |
| 20 | **Gradient boosting** (C++/Python XGBoost, LightGBM, CatBoost) | Histogram GBDT, categorical splits, monotonicity constraints | `sequoia-boost` 563 dl; no mature crate | Histogram builder, monotone/interaction constraints as types, exact split gains | M–L |
| 21 | **Grammar of graphics** (R ggplot2; JS Vega-Lite; Julia Makie) | Declarative layered plotting grammar, scales/guides/stats | `charton` 18k dl (new); `grammar-of-graphics` otherwise thin | Vega-Lite-compatible spec, render to SVG/wgpu, uncertainty geoms first-class | M |
| 22 | **Statecharts** (JS XState) | Hierarchical/parallel state machines with guards, actions, visualization | `statechart` 13.9k dl **dead 2017-09**; `hsmc` 391 dl | SCXML semantics, typestate codegen, model-checking hooks | S–M |
| 23 | **Optics** (Haskell lens) | Composable lenses/prisms/traversals, lawful get/set | `lens` 1k dl; `optics` 2.5k dl | Law-checked optics, derive macros, traversal fusion | S–M |
| 24 | **SINDy / Koopman discovery** (Julia DataDrivenDiffEq; Python PySINDy, PyKoopman) | Sparse identification of dynamics; Koopman operator linearization | `sindy` top 1.2k dl unrelated-ish; `koopman-dmd` 128 dl | Library of candidate terms with exact sparsity promotion, EDMD with certificates | M |
| 25 | **Agent-based modeling** (Julia Agents.jl; Python Mesa) | ABM with spaces, schedulers, batch runs, data collection | `krabmaga` 22.7k dl exists — gap is ergonomics/data layer, narrower | SoA agent storage, deterministic parallel stepping, perception-budget agents | M |
| 26 | **Discrete-event simulation** (Python SimPy) | Process-based DES, resources, queues | `odem-rs` 2k dl, `sequent` dead 2022 — thin | Process DSL with deterministic replay (feeds #9), resource budgets | S–M |
| 27 | **Headless browser for agents** (Zig Lightpanda) | Browser built for AI/automation, 16× less memory than headless Chrome (claimed) | `headless_browser` 11.6k dl 2025-07; CDP clients exist, engine does not | DOM/layout subset for extraction, perception-check snapshots with staleness stamps | XL |
| 28 | **CAS** (Python SymPy; Julia Symbolics.jl) | Symbolic algebra, simplification, equation solving, codegen | `cas-kit` 2.5k dl; several small CAS crates, none SymPy-scale | E-graph simplification (egg exists in Rust — build on it), exact rational core, DCP/acausal substrate | L |
| 29 | **Synthetic tabular data** (Python SDV, MostlyAI) | Learn joint distribution, sample privacy-aware synthetic rows | `synthetic-data` top 536 dl alpha | Copula/CTGAN-style with differential-privacy budget ledger | M |
| 30 | **Durable execution** (Go Temporal; TS Restate/Inngest) | Workflows that survive crashes, replay from event history | `durare` 2k dl; AWS SDK exists — general engine thin | Event-sourced workflow runtime, deterministic replay (shares #9 substrate) | L |

## Not gaps — don't rebuild

DSPy (`dspy-rs` 45.7k dl), MarkItDown (19.5k dl), e-graphs (egg is Rust;
Julia/Python ported *from* it), differential dataflow (Rust-native, heavy),
CRDTs (automerge/yrs), units (`uom` 16.4M dl), HDBSCAN (417k dl),
tree-sitter, tokenizers, Raft (openraft), cheminformatics (`chematic`
21.7k dl, active), molecular dynamics building blocks (`minimage` 121k dl).

## Build queue feed

Top of queue for builders, in order: **#1 bayesopt-core (started tonight)**,
#5 optimal transport (Sinkhorn + certificates), #12 system dynamics,
#13 sensitivity/UQ, #4 labeled arrays, #3 DCP modeling (design first),
#2 acausal modeling (design first). Each: textbook README, honest
limitations, proving-ground numbers, MIT, zero/low deps.
