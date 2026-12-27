# Textbook slice 8 claim (2026-12-27 ~12:10 AKST)

Lane: **textbook-lpf8** (work dir `~/lane-textbook-slice8-20261227/`).

Scope: the next 6 single-crate Rust repos in the lau/plato/flux families that are
**not** in the DOCS-COVERAGE ledger and **not** already claimed by the slice 6 or
slice 7 claim notes.

## Claimed crates (all lau-, per the "prefer lau first" instruction)

| # | Crate | Registry version at claim time | GitHub repo last commit |
|---|---|---|---|
| 1 | lau-free-probability | 0.1.0 | 2026-07-12 |
| 2 | lau-kahler-geometry | 0.1.0 | 2026-07-12 |
| 3 | lau-derived-topos | 0.1.0 | 2026-07-12 |
| 4 | lau-categorical-homotopy | 0.1.0 | 2026-07-12 |
| 5 | lau-singular-spde | 0.1.0 | 2026-07-12 |
| 6 | lau-gravity-field | 0.1.0 | 2026-07-12 |

Correction at 12:20 AKST: the sixth name was switched from
`lau-sheaf-cohomology` to `lau-gravity-field`. Reason: a second lane
(lane-textbook-lpf8, work dir `~/lane-textbook-lpf8-20261227/`, active 09:51
to 12:08 AKST) is running a textbook pass over `lau-sheaf-cohomology` in that
directory, so that crate is claimed by another lane and is not taken here.
`lau-gravity-field` (Rust, 17 KB repo, last commit 2026-07-12, published
0.1.0 on crates.io) is unused by every lane and is taken instead.

Selection basis (checked before claiming):

- Registry: crates.io API, each name resolved to a published version with
  `repository = https://github.com/SuperInstance/<name>` — all six are already
  published, so each finish is a **patch bump**, not a new crate (bumps are
  rate-limit exempt; new crates are not).
- Not in DOCS-COVERAGE.md's ledger of completed crates (checked by name against
  the ledger and the blocked list).
- Not named in NOTES/2026-12-27-textbook-slice6-lane-a.md,
  NOTES/2026-12-27-textbook-slice7-claim.md, or
  NOTES/2026-12-27-textbook-slice7-lane.md.
- Grepped every file under NOTES/ for the six names: no other lane's claim
  mentions them (the only hits are the 2026-12-26 hardening notes, which are a
  different programme and predate the textbook standard).
- Repo activity: each repo's last commit is 2026-07-12, so no live lane is
  mid-edit in any of them. Crates with 2026-12-26/27 commits
  (`lau-dg-algebra`, `lau-dirichlet-space`, `lau-dynamical-algebra`,
  `lau-stochastic-geometry`, `lau-harmonic-analysis`, `lau-sheaf-spectrum`,
  `lau-supergeometry`) were **deliberately skipped** as too likely to collide
  with a lane working today.
- Each of the six clones is a single crate (one `Cargo.toml`, one
  `src/lib.rs`, no workspace members).

## Rules this lane runs under

- Textbook README pass per STANDARDS.md README STANDARD (title + thesis, why it
  exists, theory with definitions/theorems/proofs, worked examples with
  concrete numbers, API guide, honest limitations, interconnections,
  references), plus the AGENT-FACING DOCUMENTATION DOCTRINE headings
  (`## Not this? Look next`, `## Goes with`, `## Help improve / expand`)
  and a CONTRACT.md at repo root.
- Every mathematical claim verified against the shipped code; teaching-toy /
  "must not protect anything" warnings preserved verbatim.
- Gates, capped at 2 concurrent cargo jobs: `cargo test --all-targets`,
  `cargo test --doc`, `cargo clippy --all-targets -- -D warnings`,
  `cargo fmt --all -- --check`, `cargo doc --no-deps` with
  `RUSTDOCFLAGS="-D warnings"`.
- Patch-bump each finished crate, push to GitHub after a secret scan, and
  ENQUEUE the bump as a tuple line for the Lane A publish sequencer in
  `~/publish-sequencer-20261227/`. **This lane never runs `cargo publish`** —
  the sequencer is the sole publisher, is running, and must not be disturbed.
- DOCS-COVERAGE.md updated only for crates actually finished *and* enqueued;
  anything that cannot reach standard goes under "Blocked" with the reason.
- Process documented in NOTES/2026-12-27-textbook-slice8.md.

Sibling lanes: this claim covers only the six names above.
