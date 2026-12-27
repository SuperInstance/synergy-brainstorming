# 2026-12-26 — Batch-1 math crates: proving-ground parity as a publish gate

Twelve stale math crates prepared for crates.io (lau-free-probability-agents
0.2.0, lau-harmonic-analysis 0.2.1, lau-information-geometry 0.2.0,
witness-topology 0.2.0, difftop-rs 0.3.0, ternary-tensor 0.2.0,
simulated-anneal 0.2.0, line-sweep-rs 0.2.0, topo-merge 0.2.0,
convex-rs 0.1.1, huffman-entropy 0.2.0, heat-spectral 0.2.0): metadata
completed (homepage/docs.rs/readme/keywords/categories), MIT verified,
README install snippet, deterministic `examples/proving_ground.rs`, and
`docs/THOR-PROVING-GROUND.md` with measured numbers.

Synergy: the same proving-ground example ran on ProArt (x86_64) and the
Jetson AGX Thor (aarch64) — 916 tests, test+clippy -D warnings+fmt clean
on both, and all 12 deterministic checksum lines MATCH across architectures.
That turns the Thor from "big box" into a cross-arch parity oracle for the
crate fleet: any future crate can ship the same example shape and get a
two-arch receipt before publish. Candidate reinvention: a shared
`proving-ground` harness crate that emits the checksum line + doc table
automatically, so the other ~269 unpublished math crates inherit the gate
instead of hand-rolling it.

Collision found: all 12 also sit in publish_merged's 207-crate list at the
same versions, so pushes are held until that run completes; a detached
finisher then pushes, patch-bumps if the version already shipped (so the
metadata/example actually land on crates.io), publishes with 429 pacing,
registry-verifies, and cleans the clones. Pattern: when two publish lanes
overlap on versions, the second lane should bump-and-ship its delta, not
skip as "already published" and silently drop its improvements.
