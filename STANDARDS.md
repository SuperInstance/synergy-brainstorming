# Standards — growing best-practices checklist

Distilled from real work; each item earned its place by breaking or by working. Propose additions from lane notes; promote to standard when it survives contact twice.

## Crate / package metadata

- [ ] `description` — one sentence, what it does, no marketing.
- [ ] `license = "MIT"` (as permissive as possible; align siblings to the same license).
- [ ] `repository` — always. (conservation-sheaf-flow 0.1.0 shipped without it; fixed at 0.2.0.)
- [ ] `documentation = "https://docs.rs/<crate>"`.
- [ ] `homepage` — omit if identical to `repository` (newer Cargo flags it redundant).
- [ ] `readme = "README.md"` declared explicitly (flux-algebra was missing the field).
- [ ] `keywords` — max 5, **each ≤ 20 characters** (crates.io rejects longer at publish; `cargo publish --dry-run` does NOT catch this — `stationary-distribution` burned an attempt, `stationary` shipped).
- [ ] `categories` — from crates.io's fixed list only.
- [ ] Version in manifest, README snippet, and registry all agree before publishing.

## README

- [ ] Install snippet in canonical form:
  ```toml
  [dependencies]
  crate-name = "0.2"
  ```
  with the dependency name exactly as published (west-african-math's Quick Start named `west_african_math_rs` — wrong dependency, wrong import; fixed at 0.1.1).
- [ ] License line matches the manifest license exactly (README said MIT OR Apache-2.0, LICENSE said MIT — align all three).
- [ ] Cross-links to sibling crates/packages it composes with.
- [ ] Honest limits stated where they exist (teaching-toy crypto keeps its "must not protect anything" warning — never softened for optics).

## Code / docs shape

- [ ] A **lib target** exists even for CLI crates — docs.rs builds `cargo rustdoc --lib`; bin-only crates fail docs.rs (eisenstein-bench, freecps-cli both needed a lib.rs + patch release).
- [ ] `examples/basic.rs` — smallest working use, compiles against the published API.
- [ ] `examples/proving_ground.rs` + `docs/PROVING-GROUND.md` (see below).
- [ ] `cargo test`, `cargo clippy --all-targets -- -D warnings`, `cargo fmt --check` all clean before publish. Deliberate allows are crate-level, commented, and justified (e.g. `needless_range_loop` in matrix kernels).
- [ ] Zero core dependencies where feasible; heavy/optional capability behind features or extras (plato-torch: pure Python core, torch behind an extra; tensor-spline: torch-only core, Triton/CUDA/ONNX behind extras).

## Proving ground

- [ ] Measured numbers published in-repo, not just claimed: throughput, accuracy, error bounds.
- [ ] **Deterministic checksums/counts identical across devices** (x86_64 ↔ aarch64) — the cross-device equality is the proof; wall-clock rates are single-run and labelled as such.
- [ ] Honest losses reported alongside wins (benchmarks that only flatter are marketing, not evidence).

## Publishing

- [ ] Publish from a **fresh clone of the default branch** — never a PR branch, never a dirty folder.
- [ ] Skip-and-report anything that differs from spec; do not edit versions/READMEs/code to force a pass.
- [ ] Published versions are permanent — get metadata right before, not after.
- [ ] **Registry-verify every publish** (API confirms name/version/license/repository) and check the docs.rs build.
- [ ] crates.io rate limit: ~1 new crate / 10–11 min account-wide; version bumps are exempt. New crates go through a detached queue with 429-retry and a status log.
- [ ] Name collisions: rename with a family prefix and pin `[lib] name` (flux-core → slackwater-flux-core, lattice-core → slackwater-lattice-core).

## Interconnection

- [ ] Name the handoff: if crate A produces what crate B consumes, both READMEs say so, with the shared type/format named.
- [ ] Append a dated note to synergy-brainstorming `NOTES/` when a handoff, collision, or shared pattern is discovered.
- [ ] Python→Rust ports keep parity tests against the original's behaviour, and report the speedup curve, not a single number.

## Audit / hardening passes (2026-12-26, slice D)

- [ ] An audit list names its **freeze time and timezone window** — with
  queues/sibling lanes publishing concurrently, "everything published
  today" is only definitive at a stated snapshot (AKST vs UTC changes
  the set). See `PRODUCTION-AUDIT-2026-12-26.md`.
- [ ] Metadata completeness is checked from the **registry API**, not
  the manifest: description/repository/documentation/README/keywords/
  categories/license per published version. `documentation` URL is the
  most-missed field; workspace `[workspace.package]` does **not**
  supply per-crate `documentation`/`readme` — set them in each member.
- [ ] **Merge open repair PRs before patch-bumping** a crate; a green
  unmerged PR may already carry the next version bump and fixes.
- [ ] `cargo test --all-targets` (not just `--workspace`) before
  publish — it runs criterion benches in debug, where overflow panics
  on extreme inputs surface. Saturating arithmetic at input extremes;
  regression-test the extreme case.
- [ ] Version-bump publishes are **rate-limited too** (~1 update/min
  account-wide under load, 429 with retry-after; sibling lanes share
  the budget). Pace bumps and registry-verify each.
- [ ] Adding CI to a repo that never had it: run
  `cargo clippy --all-targets -- -D warnings` locally first — clippy
  lint drift otherwise makes the first CI run red for unrelated
  reasons.
- [ ] Declare `rust-version` (MSRV) — undeclared in 178/206 crates in
  the 2026-12-26 audit, so toolchain drift is invisible.
- [ ] docs.rs "built" means a documented lib target exists (coverage
  shown); bin-only crates have no docs until a `lib.rs` lands.
