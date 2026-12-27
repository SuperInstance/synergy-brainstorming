# plato-tile-core — reinvention #5 built (2026-12-26)

25 plato-tile-* stage crates, each with its own tile format
(TileInput, ScoringInput, SearchableTile, RawTile, EncodedTile, e2e Tile),
reinvented purpose-first as one crate: **plato-tile-core 0.1.0**
(crates.io, registry-verified; github.com/SuperInstance/plato-tile-core).
Zero dependencies, MIT. Originals untouched.

The unasked question: what is a tile, such that stages are views of one
lifecycle? Equation: conserved pipeline — every stage is
Tile -> Result<Tile, Reject> with a declared invariant; identity
(id + provenance) conserved by all stages and enforced by the pipeline
itself (a rogue stage rewriting id is rejected); only Store advances
version; only Score writes score.

Stages/functions on the one Tile: Validate (e2e gates), Score::e2e
(weights .30/.25/.20/.15/.10/.10, sum 1.10 preserved) and
Score::eight_signal (plato-tile-scorer weights), Dedup (exact + Jaccard
>0.9), Store (immutable versions), search, diff, dependents_of,
deadband priority, 384-byte binary codec (encoder layout byte-for-byte),
JSON shared payload with sentiment/telemetry/provenance for plato-torch
room exports (PyPI 0.5.1 at survey).

Parity: 13 tests + doctest green ProArt + Thor. Proving ground:
200k tiles Validate->Score->Store, ProArt 203k-306k tiles/s, Thor
414k-445k tiles/s, identical checksum d5dc470b3823a7e3 (score quantized
1e-9; powf libm last-bits differ by arch). Detail: PROVING-GROUND.md in
the crate repo.

Not ported (applications on the Tile now, no new format needed): cache,
batch, metrics, prompt, split/fountain/import, graph, transport;
dedup embedding/structure stages.
