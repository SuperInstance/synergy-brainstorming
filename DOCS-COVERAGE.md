# Textbook-docs coverage

Tracking file for the programme Casey directed on 2026-12-27: READMEs
across the SuperInstance crates are to read as textbook documentation, not
work-in-progress notes, with high-quality coding everywhere. This file is
the coverage ledger. It is updated by the lane that finishes a crate, in
the same push batch as the work it records where practical.

## What "done" means

The bar is the README STANDARD in [STANDARDS.md](STANDARDS.md)
(textbook chapter structure, Casey 2026-12-27). In ledger terms:

A crate counts as done only when all of the following hold for its README:

1. It teaches the subject, not just the API: the idea in one paragraph, the
   mathematics with definitions and derivations, and at least one worked
   example with concrete numbers.
2. Every mathematical claim has been verified against the source code as
   shipped — including honest labels where the implementation is a
   heuristic, a simplification, or not the textbook construction its name
   suggests. Teaching-toy / must-not-protect-anything warnings are preserved
   verbatim, never softened.
3. It has an install snippet with the correct published crate name and
   version, a runnable usage example, an API summary, a complexity note,
   and a limits/failure-modes section.
4. The examples compile and the crate passes `cargo test --all-targets`,
   `cargo test --doc`, `cargo clippy --all-targets -- -D warnings`,
   `cargo fmt --all -- --check`, and `cargo doc --no-deps` with
   `RUSTDOCFLAGS="-D warnings"` (build jobs capped, per fleet rules).
5. If the README changed after the last publish, the crate is patch-bumped,
   published, and registry-verified (crates.io API shows the new version),
   pacing publishes to respect 429 rate limits shared with sibling lanes.

Anything short of that is "remaining", however good the draft looks.

## Coverage by family

Totals are the programme-start freeze supplied 2026-12-27 (AKST) for the
first five families; `si-`, `spectral-`, and `slackwater-` totals are
crates.io prefix counts for the SuperInstance account measured the same
morning. Families overlap (a crate can belong to two, e.g. a
conservation-spectral crate), so totals are not additive and do not sum to
the account's crate count. Sibling lanes are publishing concurrently, so
live registry counts already drift from this freeze: treat the table as
programme bookkeeping against the freeze, and recount before declaring a
family finished. Recount 2026-12-27 ~03:46 AKST (crates.io API, name
prefix + SuperInstance repository): lau- 99, plato- 60, flux- 35
published; table updated to the recount for those three families. The
plato freeze (89) evidently counted unpublished repos.

| Family | Total (freeze) | Done | Remaining |
|---|---:|---:|---:|
| ternary | 84 | 0 | 84 |
| lau | 99 | 30 | 69 |
| plato | 61 | 19 | 42 |
| flux | 35 | 16 | 19 |
| conservation | 28 | 2 | 26 |
| si- | 12 | 3 | 9 |
| spectral- | 8 | 0 | 8 |
| slackwater- | 2 | 0 | 2 |

"Done" above counts only crates verified to the standard in this file and
listed in the ledger below. Crates outside every listed family can still be
done; they are recorded in the ledger without changing the family table.

## Ledger of completed crates

| Date (AKST) | Crate | Version | Family | Lane |
|---|---|---|---|---|
| 2026-12-27 | si-homomorphic-hash | 0.2.2 | si- | slice D |
| 2026-12-27 | si-zero-knowledge | 0.2.2 | si- | slice D |
| 2026-12-27 | si-commitment-scheme | 0.2.2 | si- | slice D |
| 2026-12-27 | flux-algebra | 0.2.2 | flux | slice D |
| 2026-12-27 | conservation-sheaf-flow | 0.2.2 | conservation | slice D |
| 2026-12-27 | edge-conservation | 0.2.2 | conservation | slice D |
| 2026-12-27 | ergodic-transport | 0.1.3 | — | slice D |
| 2026-12-27 | west-african-math | 0.1.3 | — | slice D |
| 2026-12-27 | lau-category-theory | 0.2.2 | lau | textbook-lpf |
| 2026-12-27 | lau-information-geometry | 0.2.2 | lau | textbook-lpf |
| 2026-12-27 | plato-deploy-policy | 0.2.1 | plato | textbook-lpf |
| 2026-12-27 | plato-kernel | 0.3.1 | plato | textbook-lpf |
| 2026-12-27 | flux-lucid | 0.4.1 | flux | textbook-lpf |
| 2026-12-27 | flux-ast | 0.1.2 | flux | textbook-lpf |

| 2026-12-27 | lau-information-theory | 0.1.1 | lau | lane B lpf3 |
| 2026-12-27 | lau-probability-theory | 0.1.1 | lau | lane B lpf3 |
| 2026-12-27 | lau-matrix-analysis | 0.2.1 | lau | lane B lpf3 |
| 2026-12-27 | lau-chaos-theory | 0.1.1 | lau | lane B lpf3 |
| 2026-12-27 | lau-signal-processing | 0.1.1 | lau | lane B lpf3 |
| 2026-12-27 | lau-approximation-theory | 0.2.2 | lau | lane B lpf3 |
| 2026-12-27 | plato-deadband | 0.1.2 | plato | lane B lpf3 |
| 2026-12-27 | plato-trust-beacon | 0.1.1 | plato | lane B lpf3 |
| 2026-12-27 | plato-tile-validate | 0.2.1 | plato | lane B lpf3 |
| 2026-12-27 | plato-constraints | 0.2.1 | plato | lane B lpf3 |
| 2026-12-27 | plato-tile-search | 0.1.2 | plato | lane B lpf3 |
| 2026-12-27 | flux-compass | 0.1.1 | flux | lane B lpf3 |
| 2026-12-27 | flux-energy | 0.1.1 | flux | lane B lpf3 |
| 2026-12-27 | flux-trust | 0.2.1 | flux | lane B lpf3 |

| 2026-12-27 | lau-algebraic-topology | 0.1.1 | lau | lane A lpf6 |
| 2026-12-27 | lau-lie-algebra | 0.1.1 | lau | lane A lpf6 |
| 2026-12-27 | lau-network-science | 0.1.1 | lau | lane A lpf6 |
| 2026-12-27 | lau-stochastic-processes | 0.1.1 | lau | lane A lpf6 |
| 2026-12-27 | lau-graph-theory | 0.1.1 | lau | lane A lpf6 |
| 2026-12-27 | lau-closure | 0.1.1 | lau | lane A lpf6 |
| 2026-12-27 | plato-tile-core | 0.1.5 | plato | lane A lpf6 |
| 2026-12-27 | plato-tile-cache | 0.1.2 | plato | lane A lpf6 |
| 2026-12-27 | plato-tile-dedup | 2.1.1 | plato | lane A lpf6 |
| 2026-12-27 | plato-tile-priority | 0.1.1 | plato | lane A lpf6 |
| 2026-12-27 | plato-threshold | 0.1.1 | plato | lane A lpf6 |
| 2026-12-27 | flux-vm-core | 0.1.5 | flux | lane A lpf6 |
| 2026-12-27 | flux-autoscale | 0.1.1 | flux | lane A lpf6 |
| 2026-12-27 | flux-ephemeral | 0.1.1 | flux | lane A lpf6 |
| 2026-12-27 | flux-keeper | 0.2.1 | flux | lane A lpf6 |

Note (2026-12-27, lane A lpf6): table recount by crates.io API (name prefix +
SuperInstance repository) at slice start: lau 99 published, plato 61, flux 35;
done before this slice lau 10 / plato 9 / flux 8 (flux-census 0.1.1 failed
sequencer publish, 413 Payload Too Large, not counted). Table above is
recount-based after this slice; earlier ledger rows for lpf2 remain in
sibling lanes' records. Errors corrected this slice are listed in
NOTES/2026-12-27-textbook-slice6-lane-a.md.

| 2026-12-27 | lau-algebraic-geometry | 0.2.2 | lau | textbook-lpf7 |
| 2026-12-27 | lau-hodge-theory | 0.2.2 | lau | textbook-lpf7 |
| 2026-12-27 | lau-morse-theory | 0.2.1 | lau | textbook-lpf7 |
| 2026-12-27 | lau-differential-topology | 0.1.1 | lau | textbook-lpf7 |
| 2026-12-27 | lau-symplectic-topology | 0.1.1 | lau | textbook-lpf7 |
| 2026-12-27 | lau-tropical-geometry | 0.1.1 | lau | textbook-lpf7 |
| 2026-12-27 | plato-tile-batch | 0.1.1 | plato | textbook-lpf7 |
| 2026-12-27 | plato-tile-cascade | 0.1.1 | plato | textbook-lpf7 |
| 2026-12-27 | plato-tile-encoder | 0.1.1 | plato | textbook-lpf7 |
| 2026-12-27 | plato-tile-split | 0.2.1 | plato | textbook-lpf7 |
| 2026-12-27 | plato-filter | 0.2.1 | plato | textbook-lpf7 |
| 2026-12-27 | flux-fracture | 0.2.2 | flux | textbook-lpf7 |
| 2026-12-27 | flux-stigmergy | 0.2.1 | flux | textbook-lpf7 |
| 2026-12-27 | flux-dream-cycle | 0.1.1 | flux | textbook-lpf7 |
| 2026-12-27 | flux-telepathy | 0.2.1 | flux | textbook-lpf7 |

| 2026-12-27 | lau-free-probability | 0.1.2 | lau | slice 8 |
| 2026-12-27 | lau-derived-topos | 0.1.1 | lau | slice 8 |
| 2026-12-27 | lau-kahler-geometry | 0.1.1 | lau | slice 8 |
| 2026-12-27 | lau-gravity-field | 0.1.1 | lau | slice 8 |
| 2026-12-27 | lau-categorical-homotopy | 0.1.1 | lau | slice 8 |
| 2026-12-27 | lau-singular-spde | 0.1.2 | lau | slice 8 |

## Method note

How a lane updates this file:

1. Pull/rebase first — sibling lanes edit this repository (including
   `STANDARDS.md`) concurrently. Never force-push, never clobber another
   lane's section; resolve by keeping both ledgers' rows.
2. For each crate finished: add a ledger row (date, crate, published
   version, family, lane), increment that family's Done, decrement its
   Remaining. If a crate belongs to two families, count it in both and say
   so in the row.
3. Only record a crate after registry verification of the published
   version. A pushed README that is not yet published is not done.
4. When a family's Remaining reaches zero, recount the family live
   (crates.io API, prefix/name query for the SuperInstance account) before
   declaring it complete, because concurrent publishing moves the total.
   Record the recount date and method in the ledger.
5. Deficits first: if a crate cannot be brought to standard (broken build,
   math that does not match the code and needs a code fix beyond docs
   scope, publish blocked by rate limit), record it under "Blocked" below
   with the reason instead of silently leaving it in Remaining.

## Blocked

- flux-census 0.1.1 (lane B lpf3): textbook upgrade pushed to GitHub and enqueued, publish rejected 413 Payload Too Large — repo has no .gitignore, so target/ is packaged. Fix is a /target gitignore (or package exclude) commit; sequencer retry then succeeds. Not recorded as done until registry-verified.
