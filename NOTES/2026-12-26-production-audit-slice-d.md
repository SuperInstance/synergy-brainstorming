# 2026-12-26 — production audit + remainder hardening (slice D)

Casey: "work towards production grade with everything." Slice D owned
the audit infrastructure plus the remainder crates not covered by
slices A/B/C. Full table: `PRODUCTION-AUDIT-2026-12-26.md` (repo root).

- **Audit scope is a freeze, not a live list.** 206 crates had a
  registry `updated_at` in the AKST calendar day at the 23:00 AKST
  freeze; the publish queue (269 new crates, ~1/11 min) and sibling
  slices were still landing, so any "definitive list" must name its
  freeze time and window (UTC vs AKST changes the set — the
  slackwater set is 2026-12-27 in UTC, 2026-12-26 in AKST).
- **Metadata completeness is measurable from the registry API** and
  was 100/206 by the STANDARDS bar. Biggest gap: `documentation` URL
  (100 missing), then categories (57), keywords (55), repository (8),
  non-MIT license (6). READMEs were present on crates.io for all 206.
  docs.rs built 203; the 3 without documented docs are bin-only
  (eisenstein-tools, fleet-dedup, fleet-warden).
- **Workspace metadata does not inherit per-crate.** slackwater-rust's
  `[workspace.package]` carried license/repository, but none of its 8
  crates had `documentation`/`readme` fields — those must be set in
  each member manifest.
- **Merge open repair PRs before patch-bumping.** palaver-math,
  qprobe, training-throttle and harmony-core each had a green,
  unmerged repair PR carrying a 0.2.0 bump; bumping from main would
  have collided. harmony-core's PR conflicted (CHANGELOG/Cargo.lock/
  version/LICENSE) and was resolved in the merge commit.
- **`cargo test --all-targets` runs criterion benches in debug**, and
  that found a real panic: slackwater-lattice-core `from_cartesian`
  overflowed on bench-scale coordinates (`a_floor + 1` at i32
  saturation) and `norm()` overflowed i64 at extremes. Fixed with
  saturating arithmetic + a regression test. CI's plain
  `cargo test --workspace` had not surfaced it.
- **Version-bump publishing is rate-limited too.** After 3 quick
  updates, crates.io returned 429 "too many updates to existing
  crates" with a retry-after; sibling slices publishing bumps
  concurrently share the same budget. Pace bumps (~1/min) and retry
  on the registry's retry-after, registry-verifying each.
- **Adding CI to a repo that never had it surfaces clippy drift**
  (eisenstein-bench: `unnecessary_cast`, `manual_is_multiple_of`
  under current clippy with `-D warnings`). Run clippy locally before
  the first CI push, or the first run is red for unrelated reasons.
- Remainder fixes: per-crate install snippet + `examples/basic.rs`
  (all run, not just compiled) + Limitations + sibling cross-links;
  eisenstein-bench gained CI; qprobe dropped `homepage` duplicating
  `repository`. Published versions are listed in the audit file.
