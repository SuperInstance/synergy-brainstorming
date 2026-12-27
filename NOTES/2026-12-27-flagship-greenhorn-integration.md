# 2026-12-27 — Flagship integration: greenhorn blueprint backs into SuperInstance

Casey: the greenhorn blueprint "really is part of the
superinstance/superinstance ideal and could be backed into what
that repo can offer"; and "don't lose the sentiment of the current
documentation in the superinstance repo. it's part of the charm.
we are adding."

## The ideal, as the flagship states it

"The spreadsheet that thinks": intelligence where work already
happens, built from small verified parts that compose like cells;
new crew become useful through participation, not training;
build useful once → reproducible → portable → composable → others
build on top; carry evidence, not verdicts. The greenhorn system
is that ideal turned on the fleet itself: the catalog is the
spreadsheet of parts, contracts are the cell contract per part,
recipes are worked examples, maturity is the receipt.

## What landed in SuperInstance/SuperInstance (additive only)

- `GREENHORN.md` — entry doc a minimal agent loads first
  (~760 tokens): tier-1 catalog → tier-2 contract → tier-3 source,
  studs summary, recipe pointer, maturity meaning, seed-agent
  story, honest proven/landing/planned split.
- `parts/README.md`, `contracts/README.md`, `recipes/README.md` —
  scaffolding pointers, clearly marked "landing", naming the
  mirror paths sibling artifacts will occupy:
  `parts/PARTS.jsonl`, `contracts/CONTRACT.md` +
  `contracts/<part>.md`, `recipes/<kit>/` indexed in
  `recipes/README.md`.
- One appended README section linking GREENHORN.md. Existing text
  verbatim; verified by diff (additions only, zero deletions).

## Awaiting sibling artifacts

PARTS.jsonl + maturity stamp + regeneration (crew a), CONTRACT
standard + studs + 20 canonical contracts (crew b), RECIPES kits
(crew c) — none had landed in either repo at push time, so nothing
was duplicated; pointers hold their places. When they mirror in,
GREENHORN.md needs no rewrite, only the "landing" wording retired.
Greenhorn test (fresh minimal agent, entry doc only, measured)
still pending — until it runs, the entry doc is a chart, not a
guarantee, and says so.
