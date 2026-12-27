# 2026-12-27 — Greenhorn REJECT short-circuit + 9 missing recipe bricks (claim + result)

Claim (this lane): REJECT-in-code for the recipe selector, and closing the
9-brick prompt-catalog hole. Papers programme untouched.

Deficits first:
1. **Flagship tree stripped by a sibling lane**: SuperInstance/superinstance
   main went 109 → 3 top-level entries at 5110d42 ("lane A2 catalog …
   mirror"); GREENHORN.md, RECIPES/, README.md are absent at daad980
   (compare b96fbf1...daad980: 264+ files removed). Not restored here —
   catalog lanes are actively pushing on that tree; restoration needs the
   owning lane / Casey call so catalog additions (contracts 55, stamp 173)
   survive it. This lane only added `selector/` additively.
2. REJECT threshold false-withholds real matches (H04/H06); band fix
   proposed, not adopted (needs fresh held-out set).
3. 8 of the 9 bricks lack CONTRACT.md (only spectral-gap-cert has one).

## The 9 bricks: already built + published, hole was the catalog

escrow-crdt, seqe-guard, harmonic-entropy, spectral-gap-cert,
gaussian-eisenstein, entropy-estimators, bearing-uncertainty,
agent-perception, obstruction-consensus — the bricks 9/15 recipes ship
that were absent from the 24-brick greenhorn prompt catalog, so faithful
recipe-copying scored as "invented". Verified 2026-12-27: all 9 repos
public under SuperInstance, all 9 crates live on crates.io (sequencer
already drained them; nothing re-enqueued for their current versions).
No duplicates rebuilt. Fix shipped: `selector/prompt-catalog.jsonl`
(24 + 9 = 33, every recipe brick covered, test-asserted) +
`selector/PARTS-minimal-additions.jsonl` (the 9 alone, ready_for_agent
carried honestly; flipping it is an owner call).

## REJECT short-circuit (shipped)

`selector/` in superinstance (canonical) + synergy-brainstorming
(byte-identical mirror, diff-verified): `run_task` refuses in code on
REJECT — zero model invocations, no prompt built — because fence text
measured 0/4 refusals at 0.6B (5–13 invented bricks). Matched tasks:
exactly one model call, recipe + routed near-miss hint, no PARTIAL fence
(PARTIAL logged/escalated only). Tests prove zero-call refusal on the 4
held-out no-match tasks and unchanged matched behaviour; green locally
and on Thor. Selector accepts both catalog schemas (name/does, id/role).

CONTRACT.md gap closed same lane: added to the 8 bricks without one
(escrow-crdt 0.1.2, seqe-guard 0.1.1, harmonic-entropy 0.1.1,
gaussian-eisenstein 0.1.2, entropy-estimators 0.1.2,
bearing-uncertainty 0.1.1, agent-perception 0.1.1,
obstruction-consensus 0.1.1; spectral-gap-cert already had one),
cargo test+clippy green on ProArt (fmt fixed in gaussian-eisenstein +
entropy-estimators, retested), escrow-crdt + obstruction-consensus also
cargo-test green on Thor aarch64, all pushed public, bumps ENQUEUEd via
ENQUEUE-greenhorn-reject-20261227.txt (sequencer ingested all 8,
2026-12-27T17:35Z; no direct publish). Selector pushed: superinstance
b422403, synergy 0bafc7a.
Remaining: flagship tree restoration (owning lane); threshold band
held-out test; ready_for_agent flip decision (owner).
