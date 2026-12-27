# 2026-12-27 — catalog landed upstream in SuperInstance/superinstance

Deficits first: 733/778 parts unstamped (`ready_for_agent:false` =
unknown, not failed); 7/20 contract crates not ready (6 carry deps,
edge-conservation lacks `forbid(unsafe_code)` — unsafe in tests);
CONTRACT.md present on 20/45 stamped; pointer READMEs in superinstance
keep their "landing" text with a landed section appended below
(additive-only rule), so read to the bottom. Recipes verify harness
carries the known splat-lattice full-history git-fetch stall until it
publishes. Nothing published to crates.io by this lane (sequencer sole
publisher).

Landed: superinstance commit `585aa79` — `parts/PARTS.jsonl` (778:
381 canonical, 379 experimental, 18 deprecated), `parts/PARTS-README.md`,
`parts/MATURITY.md`, `parts/maturity.json`, `scripts/generate_parts.py`,
`scripts/maturity_stamp.py`, `contracts/<part>.md` x20, `recipes/` x15 +
`INDEX.md` + `verify/` harness, README tier-1→2→3 index section appended
(0 lines removed anywhere; secret scan clean).

Maturity: stamp run fixed/completed over the 20 contract crates merged
with the prior top-20 set = 45 stamped, 16 ready_for_agent
(forbid-unsafe + zero-dep + doctest pass + not deprecated; CONTRACT.md
stamped, not gating v1). Ready: bayesopt-core, coboundary-core,
conservation-core, constraint-diffusion, e-process, entropy-codec,
evolving-state-ledger, flux-vm-core, invariant-flow, plato-tile-core,
proof-carrying-decision, sensor-geometry, spectral-gap,
spectral-gap-cert, splat-lattice, west-african-math.

Process: found PARTS bundle unpushed in ~/parts-crew-20261227 (ProArt);
a sibling crew regenerated it mid-lane (greenhorn when_NOT_to_use fix,
776 parts) — waited, then added the two missing contract bricks
(bayesopt-core, constraint-diffusion) to the generator and regenerated
(778). Contracts from ~/contract-lego-20261227 (20/20 verified there).
Landing via git plumbing (temp index, commit-tree) on the sparse clone:
full clone timed out under fleet load.

Synergy: tier-1 catalog now points at tier-2 contracts and recipes in
the flagship repo a minimal agent clones first; this repo mirrors the
identical bundle + working notes. Next: stamp canonical parts in
batches, CONTRACT.md rollout beyond 20, publish the GitHub-only bricks
(sequencer), then regenerate.
