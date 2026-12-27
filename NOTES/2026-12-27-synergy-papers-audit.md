# Synergy note — papers audit crew 2 (2026-12-27)

Full audit: `NOTES/2026-12-27-papers-audit-p04-p15.md`.

Pattern across P04/P15/P57/P59/P60: **a true kernel wrapped in an unbounded
multiplier**. Rational rotors are exact (bounded: 54 steps of 3-4-5 in i128);
event-driven ops are cheaper (10¹–10²× defensible, not proven 1000×); δ tracks
distribution shift (lagging, not leading); molt dips break static-capability
coordination (once m(t) bands are corrected); binary entropy does not reward
Δ>0.5 (novelty ratio 0.878×, not 1.8×).

Compounding move: strip the multiplier, publish the bounded measured version
as a crate/artefact (done for P04: `pythagorean-exact`), and add a shared
`papers/DEFINITIONS.md` (units included — bits vs nats caused a flipped
theorem) plus a numeric lint that evaluates every displayed equation at its
stated parameters. That lint would have caught all three 56–60 errors
mechanically. Fixes flagged in the audit doc, not pushed to the papers repo
(gated).
