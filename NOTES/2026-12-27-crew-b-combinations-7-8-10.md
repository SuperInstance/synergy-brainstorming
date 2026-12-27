# 2026-12-27 — Crew B: combinations #7, #8, #10

## #7 math-agent-core 0.1.0 — agent = runtime ∘ domain
One `AgentRuntime<D: MathDomain>`: domain supplies state/step/conservation
law, runtime supplies budget, audit, halt-without-commit on invariant drift.
Three domain modules as proof: free-probability (semicircle, Catalan moments,
R-transform additivity), information-geometry (Fisher metric, natural
gradient, Gaussian KL), optimal-transport (exact 1-D W1/W2, constant-speed
geodesic, Sinkhorn marginals). Theorems as tests: 11/11. Zero deps.
Uniqueness: name + 4 variants 404 on crates.io 2026-12-27; "math agent"
search = general agent frameworks, no domain-trait-with-audited-invariant.
Checksum d0ad923b51bda9d4 identical ProArt x86_64 / Thor aarch64.

## #8 symbolic-music-core 0.1.0 — events on a tempo map
One representation; PLR harmony, piano-roll/chroma/entropy tensor views, and
SMF MIDI wire as views. MIDI round-trip exact (events, tempo, canonical
bytes); parser handles running status + vel-0 offs. Tempo parity with
tempo-core (96 PPQ integer µs). pack8: 8-byte lossless-or-None, own layout
(byte-compat with swmidi NOT claimed). 9/9 tests, zero deps.
Uniqueness: name + variants 404; "symbolic music" search = notation/chord
crates, no unified representation with exact round-trip contract.
Checksum cfb688e553113b4c identical ProArt / Thor.

## #10 bridges metric (snapshot 2026-12-27 ~09:52 UTC, crates.io API)
Owned crates: 747 (was 725 at COMBINATIONS mining; concurrent publishers
active). Bridge crates: **15** ending `-bridge` (unchanged from mining) /
18 containing "bridge" (adds bridgekeeper, quilt-bridges,
lau-bridge-pattern-math). Bridge share: 2.0% of estate.

Per-family bridge density (bridges / family size):
plato 7/90 = 7.8% · fleet 1/17 = 5.9% · flux 1/40 = 2.5% · quilt 1/40 = 2.5%
· ternary 1/84 = 1.2% · lau 1/99 = 1.0% · conservation 0/18 · agent 0/21
· spectral 0/8 · sheaf 0/5. Music-ish set (23 crates) carries 3 bridges
(midi-flux, plato-midi, spreadsheet-plr) = 13% — densest seam, now addressed
by symbolic-music-core's shared Event type.

Shared-type coverage: families with a reinvention core publishing the shared
type — conservation (conservation-core), compression (entropy-codec), flux
(flux-vm-core), plato-tile (plato-tile-core), lau-agents (math-agent-core),
music (symbolic-music-core) = 6 of the 10 combination families. Remaining
bridge-heavy seam: plato (7 bridges) despite plato-tile-core — bridges there
predate the core and have not withered yet; count falling, not core existing,
is the metric. Next measurement should diff this snapshot.
