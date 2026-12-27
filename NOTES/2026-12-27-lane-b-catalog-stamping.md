# 2026-12-27 — lane B catalog stamping + CONTRACT rollout

Deficits first: stamped 89/781 parts (canonical 381; most still
unstamped, `ready_for_agent:false` = unknown, not failed); CONTRACT.md
present on 28 stamped parts; generic `when_NOT_to_use` still 563/781
(real sentences 218, was 108). Monorepo parts not stamped this batch:
quilt-zin/topology/murmur/jepa/save/zout (quilt monorepo clone),
guard2mask, cargo-line-tycoon-substrate, ratatui-guardian,
tauri-app-size-guardian (huge vessel repos), constraint-theory-demo
(repo 404), constraint-theory-nn (repo not found), cuda-energy +
flux-tensor-midi (clone timeout >120s), plato-kernel (binary crate,
`cargo test --doc` = no library targets).

Landed:
- Maturity batch: next 44 canonical by downloads stamped on Thor
  (fresh clones, `cargo test --doc`, CARGO_BUILD_JOBS=2). Stamped
  45 -> 89, ready_for_agent 16 -> 27. New ready from batch:
  conservation-verify, ternary-cell, ternary-hash, ternary-channel,
  ternary-entropy; plus 6 from CONTRACT retrofits below.
  `maturity_stamp.py`: clone once per repo slug (monorepo parts share),
  GIT_TERMINAL_PROMPT=0, clone timeout 120s.
- CONTRACT.md rollout +8 canonical: plato-deploy-policy 0.2.2,
  ternary-consensus 0.1.2, cathedral-probe 0.3.2, ternary-types 0.3.4,
  compress-huffman-rs 0.2.2, arithmetic-code 0.2.1, token-stream 0.1.1,
  graph-coloring-rs 0.2.1. Each: exact signatures, ~5-line example
  compile-verified AND run (`cargo test --example contract_example`
  + `--doc`, 8/8), Refusal/Error variants or honest none, invariants,
  when-NOT, plus the three routing sections (Not this? Look next /
  Goes with / Help improve / expand) — `generate_contract.py` now emits
  them from meta (near_miss/goes_with/help_improve), preserved on regen.
  `#![forbid(unsafe_code)]` added to 6, deny->forbid cathedral-probe,
  already present ternary-types. Pushed to default branches (note:
  arithmetic-code, graph-coloring-rs, plato-deploy-policy,
  ternary-consensus, ternary-types default to `master`, not `main`).
  Patch publishes enqueued in the ProArt sequencer BUMPS only
  (ENQUEUE-lane-b-catalog-20261227.txt); sequencer `pending()` made
  version-aware so plato-deploy-policy 0.2.2 is not blocked by its
  published 0.2.1. No direct cargo publish.
- Real `when_NOT_to_use`: +111 hand-written sentences in
  `generate_parts.py` WHEN_NOT (top generic canonical by downloads,
  near-miss routing named). Generic 670 -> 563 of 781 (3 new parts
  from sequencer publishes joined generic: discrete-bayes-rs,
  pslq-stern-brocot, spectral-cayley).
- PARTS.jsonl regenerated on Oracle (crates.io + gh archived flags):
  781 parts (381 canonical / 382 experimental / 18 deprecated),
  ready 27. Mirrored byte-identical to flagship
  SuperInstance/superinstance `parts/` + `scripts/`; flagship
  charm/voice untouched (catalog/script files only).

Next: stamp canonical ranks below ternary-entropy; sparse-clone
monorepo parts; CONTRACT next slice (sheaf-cohomology, difftop-rs,
tda-rs, rigid-body...); when_NOT for experimental unstamped is
honest `unstamped:inspect-first` until stamped.
