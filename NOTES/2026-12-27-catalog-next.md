# 2026-12-27 — catalog stamp/contract lane (next slice, claim ea65f82)

Deficits first: stamped 173/789 parts (canonical 397; most still
unstamped, ready_for_agent:false = unknown, not failed); CONTRACT.md
present on 49 stamped parts; generic when_NOT_to_use still 265/789
(real 524, was 414/781). Not stamped this batch (known, prior lanes):
guard2mask, cargo-line-tycoon-substrate, ratatui-guardian,
tauri-app-size-guardian (huge vessel repos), constraint-theory-demo
(404). flux-bridge clone timeout >120s (JetsonClaw1-vessel monorepo);
si-conservation-enforcer no Cargo.toml matching package name in
conservation-enforcer-rs; flux-vm-v3 doctest compile fail E0425.
trit-algebra still ready without a flagship card (its own lane).

Landed:
- CONTRACT cards +10 flagship contracts/ (45 -> 55), completing the
  ready_for_agent set lacking a card: arithmetic-code,
  compress-huffman-rs, fair-shake, graph-coloring-rs,
  plato-deploy-policy, tack-and-tell, ternary-consensus, token-stream,
  tool-judge, triple-snap. Identical CONTRACT.md at each repo root;
  fair-shake 0.1.3, tack-and-tell 0.2.1, tool-judge 0.2.1,
  triple-snap 0.1.4 gained theirs this slice (pushed; bumps enqueued
  ENQUEUE-catalog-next-20261227.txt, sequencer ingested + publishing).
  All 10 examples compile-verified AND run on Thor
  (cargo run --example contract_example + cargo test --doc, 10/10).
  Each: exact signatures, Refusal/Error variants or honest none,
  invariants, when-NOT, near-miss / goes-with / help-improve.
  triple-snap when_NOT corrected (Pythagorean triple snap, not ternary).
- Maturity batch: next 36 unstamped canonical by downloads stamped on
  Thor (fresh clones, cargo test --doc, CARGO_BUILD_JOBS=2).
  Stamped 137 -> 173, ready 48 -> 52 (plato-deadband,
  plato-tile-search, ternary-replay, ternary-flux). Restamped the 4
  new-CONTRACT crates: contract_md now true.
- Real when_NOT_to_use +110 in generate_parts.py WHEN_NOT (next generic
  by downloads, sentences grounded in crates.io descriptions only;
  name-only placeholder descriptions left generic; quilt untouched).
  Generic 367/781 -> 265/789, real 414 -> 524.
- PARTS.jsonl regenerated on Oracle via committed scripts: 789 parts
  (397 canonical / 374 experimental / 18 deprecated), ready 52.
  Mirrored byte-identical flagship parts/ + scripts/ (cmp verified);
  flagship prose additive only (contracts/README append, 0 lines removed).

Next: stamp canonical below lau-agent-thermodynamics; CONTRACT for
newly ready plato-deadband/plato-tile-search/ternary-replay/
ternary-flux; when_NOT generic is now mostly experimental/placeholder.
