# Greenhorn doc-hole fixes — 2026-12-27

Deficits first: PARTS bundle + synergy RECIPES mirror remain STAGED here,
not pushed (gate: Casey's plain yes). 670/776 when_NOT_to_use lines are
still generic codes. ready_for_agent still only 3 (new recipe bricks
unstamped, honest false). deadband-primitive 0.1.2 / spectral-gap-cert
0.1.2 publish queued in sequencer NEW (first publish carries CONTRACT);
spectral-gap 0.1.1 + e-process 0.1.1 already published registry-OK.
RECIPES/verify/Cargo.lock hand-edited for the dep swap (cargo update
killed: it contended the sequencer's publish lock); recipe 06 code
compile+run verified verbatim in a scratch crate instead.

## Landed
- PARTS.jsonl regenerated fresh (scripts/generate_parts.py patched):
  776 parts, 381 canonical / 377 experimental / 18 deprecated.
  Audit: 14/24 recipe bricks were missing, now 24/24 present
  (EXTRA_REPOS recipe bricks; several since published to crates.io).
  flux-vm-core manual canonical (cluster wrongly deprecated it vs
  flux-vm-v3, a different VM). Real when_NOT_to_use sentences: 106 lines
  (top-60 canonical by downloads + all recipe bricks + stiff/autograd
  neighbours numerics-ode/constraint-dynamics/lau-control-theory-agents/
  constraint-hamiltonian/finite-difference-pde; deprecated duplicates
  say "do not pick, use X"). PARTS-README schema updated. STAGED.
- SuperInstance/superinstance via GitHub API: RECIPES/README index 06
  certified-spectral-gap -> spectral-gap-cert (e8af580), recipe 06 body
  swapped to spectral-gap-cert certify/verify (91ba4ad, scratch-verified:
  certified=true lambda2 in [0.048943,0.048943] cheeger=0.100),
  GREENHORN.md recipes/ -> RECIPES/ case fix + landed note (7786e29).
  Synergy RECIPES mirror edited identically incl. verify harness, STAGED.
- CONTRACT.md + examples/contract_example.rs (compile+run verified,
  doctests pass) pushed to crate repos, patch-bumped:
  deadband-primitive 0.1.2 (4f8ebe5), spectral-gap 0.1.1 (c301c4f,
  published), spectral-gap-cert 0.1.2 (1b4f9ef), e-process 0.1.1
  (16cc84e, published). Sequencer enqueued/restarted between publishes
  (ENQUEUE-greenhorn-20261227.txt), pacing preserved.
