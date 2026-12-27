# 2026-12-27 catalog slice2 — stamp/contract result

Deficits first: generic when_NOT_to_use still 245/794 (226 unstamped
experimental + 19 placeholder-desc; outside-role now 0); stamped
221/794, most experimental parts still unstamped (ready=false =
unknown, not failed); trit-algebra still cardless (its lane);
b-tree-rs restamp needed a seeded clone at the identical pushed HEAD
(2f613a6) because fresh shallow clone of its target/-heavy HEAD timed
out >120s on both Thor and ProArt — checks executed on that tree.
Sequencer: 10/12 bumps published+registry-verified at note time;
b-tree-rs retrying after target/ dirt cleaned, flux-ast queued.

Landed: CONTRACT cards +12 (55 -> 67 flagship cards; identical
crate-repo CONTRACT.md, example compile+run verified, refusals,
invariants, near-miss/goes-with/help-improve). Ready-but-cardless:
plato-deadband, plato-tile-search, ternary-flux, ternary-replay.
Near-ready gaining forbid(unsafe_code)+CONTRACT (now ready):
b-tree-rs, cellular-automata-rs, channel-capacity, collision-detect,
compress-lz77-rs, compress-rle-rs, flux-ast (PR #4, protected
master), line-sweep-rs. Patch bumps enqueued ENQUEUE-catalog-slice2
only, never direct publish.

Maturity: next 48 unstamped canonical stamped on Thor (cargo test
--doc, CARGO_BUILD_JOBS=2; new ready: agent-riff-v4, by-bearing,
flux-compass, flux-fracture, flux-trust), 12 contract crates
restamped on ProArt. Stamped 173 -> 221, ready 52 -> 65,
CONTRACT.md present 49 -> 61.

when_NOT: +25 real sentences in generate_parts.py WHEN_NOT (17
outside-role + 8 newly-canonical). PARTS.jsonl regenerated via
committed script: 794 parts (413 canonical / 363 experimental / 18
deprecated), ready 65. Mirrored byte-identical to flagship parts/ +
scripts/generate_parts.py; flagship prose additive only.
