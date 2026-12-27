# Trending lane B — finisher note for sequencer enqueue (2026-12-27)

Lane B built the TRENDING-SCOUT ranked list top-to-bottom. All eight
crates are **built, tested, proving-ground measured on ProArt + Thor,
and pushed as public GitHub repos**. None was published to crates.io by
this lane and no finisher/publisher was launched: the single publish
sequencer (`~/publish-sequencer-20261227/` on ProArt) owns publishing.
**Please enqueue these eight crate names** (value order = scout rank):

1. `acausal-core` — https://github.com/SuperInstance/acausal-core — acausal equation/component modeling (ModelingToolkit/Modelica class): structural matching, SCC causal blocks, connector conservation nets, Newton + RK4. 8 tests.
2. `dcp-core` — https://github.com/SuperInstance/dcp-core — DCP convex modeling (CVXPY class): curvature inference with named refusal, epigraph canonicalization, barrier interior-point with duality-gap certificate. 8 tests.
3. `labeled-array` — https://github.com/SuperInstance/labeled-array — labeled N-d arrays (Xarray class): named dims/coords, alignment by name, inner join, nearest select, groupby/rolling/interp. 8 tests.
4. `sinkhorn-core` — https://github.com/SuperInstance/sinkhorn-core — optimal transport (POT class): log-domain Sinkhorn with duality-gap certificate bracketing exact EMD, barycenter, unbalanced OT. 8 tests.
5. `symreg-core` — https://github.com/SuperInstance/symreg-core — symbolic regression: GP with Pareto hall of fame, Keijzer scaling, LLM-mutation trait. 7 tests.
6. `nuts-core` — https://github.com/SuperInstance/nuts-core — probabilistic programming inference: NUTS + dual averaging + mass adaptation, divergence/R-hat/ESS, mean-field VI, dual-number AD. 6 tests.
7. `reactive-cells` — https://github.com/SuperInstance/reactive-cells — reactive notebook core (Pluto/marimo class): dependency graph, incremental recompute reports, eval counters, text format. 8 tests.
8. `dst-core` — https://github.com/SuperInstance/dst-core — deterministic simulation testing (FoundationDB/TigerBeetle class): seeded virtual time, fault injection, replayable trace checksums. 7 tests.

All: version 0.1.0, MIT, zero dependencies, edition 2021,
rust-version 1.70, textbook README + CONTRACT.md + examples +
docs/PROVING-GROUND.md, CI (fmt + clippy -D warnings + test) green on
GitHub at note time for the first seven; dst-core CI was in progress
when checked (local gates green). Crate names were verified free on
crates.io (404) before creation on 2026-12-27; sequencer should
re-verify at publish time as usual.

READMEs state "not yet on crates.io at first push; manifest version
will match the registry when the publish sequencer reaches it" — after
publishing, that line is stale but harmless; a docs bump can remove it.
