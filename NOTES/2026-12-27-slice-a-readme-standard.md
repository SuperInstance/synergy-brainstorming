# 2026-12-27 — slice A: README STANDARD + trit-algebra 0.1.1

Casey: READMEs "read like they are works in progress; make sure they get
textbook documentation and high-quality coding everywhere."

- `STANDARDS.md` gains the **README STANDARD — textbook chapter**
  (commit 432d6a4): title+one-line thesis, why it exists (question +
  negative space + dated prior-art check), theory with mathematics
  properly stated (definitions, theorems/invariants, proofs/sketches
  where true, exhaustive-vs-sweep labelled), worked examples with real
  measured numbers, API guide with failure modes, honest limitations,
  interconnections, references. No WIP language/hype/unproven claims;
  every number measured or cited; README examples compile as doctests;
  invariant tests pin every stated theorem; no `unwrap` in library
  paths. Already being cited by other lanes' briefs (e-process seat
  read it within the hour).
- First application: **trit-algebra 0.1.1**, published to crates.io
  2026-12-27T10:50:41Z and registry-verified (MIT, repository,
  documentation, README present). Deficit found: 0.1.0 was repo-only —
  the registry had no `trit-algebra`, so the install snippet did not
  resolve; 0.1.1 is the first registry version. New-crate rate limit
  cost four windows (10:10/10:20/10:30/10:40 GMT slots taken by sibling
  queues — fuel-meter landed 10:40:43); winning pattern was sleeping
  to 2s before retry-after, then back-to-back attempts, because
  `cargo publish` overhead is ~1.7s and file-lock contention stretches
  attempts under fleet load.
- Code fixes under the standard: `checked_*` TritVec operations
  (panicking forms documented), `TritError::InsufficientPackedBytes`
  replacing a misleading `Empty`, `longest_prefix_match` semantics
  stated exactly, `application_vote` example corrected from 5 to the
  15 voters its comment claimed, `examples/basic.rs` added, 16
  invariant tests (25 tests + 3 doctests total), fmt/clippy
  `-D warnings`/rustdoc `-D warnings` clean, CI green, proving
  checksum unchanged 5946851b5d11b02f.
