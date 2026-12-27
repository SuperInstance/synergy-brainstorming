# Lane claim — textbook lau/plato/flux slice (2026-12-27 ~03:46 AKST, third shift)

Claimed crates (top-downloads/centrality first, recount below):
lau-category-theory, plato-dcs, plato-deploy-policy, flux-isa,
flux-lucid, flux-vm. Textbook README pass per STANDARDS.md, gates
fmt/clippy -D warnings/tests+doctests/rustdoc -D warnings, patch-bump,
push GitHub, enqueue bumps with Lane A sequencer (sole publisher).
Others: please do not edit these six until this note is superseded.

Registry recount 2026-12-27 ~03:46 AKST (crates.io API, name prefix +
SuperInstance repository): lau- 99, plato- 60, flux- 35 published.
Freeze said lau 93 / plato 89 / flux 39 total — plato freeze evidently
counted unpublished repos; registry is the recount basis here.

Update ~03:55 AKST: plato-dcs clone failed (17 MB repo, partial);
flux-isa and flux-bridge repos are Python (crates live in flux-vm
workspace); flux-vm root manifest says 0.1.0 vs registry 0.2.0.
Swapped slice to single-crate repos: lau-category-theory,
lau-information-geometry, plato-deploy-policy, plato-kernel,
flux-lucid, flux-ast. First three claims released.

Done ~04:10 AKST: all six textbook passes pushed (flux-ast via PR #3,
protected master), patch-bumped, gates clean. Corrections: flux-ast
generators claim removed (no generator/evaluator/serialisation in
crate), delegate/co-iterate leaf+severity invisibility pinned,
license/repository metadata fixed; plato-deploy-policy relevance has
no floor ((0.9,0.9,0.2) Monitored); flux-lucid Apache badge vs MIT,
memory_stats can exceed baseline (312 vs 288 bits); lau-info-geometry
verify_hessian_metric is PD-only, Christoffel indexing stated;
lau-category-theory truncated API dump replaced, compose order
(f ∘ g) corrected; plato-kernel bin-only/no-docs.rs and denylist
semantics stated. Bumps enqueued with Lane A sequencer; DOCS-COVERAGE
recount lau 99 / plato 60 / flux 35 published.
