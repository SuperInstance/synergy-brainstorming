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

## README STANDARD — textbook chapter (2026-12-27, Casey)

A README is a textbook chapter about the thing, not a progress report on
the work. It reads the same a year later, to a stranger who was not there.
Work-in-progress language ("tonight's slice", "not yet", "coming soon",
"first cut"), hype, and unproven claims are defects, on par with a failing
test: a wrong theorem in a README is worse than a stub, because a stub
admits what it does not know. Every number is measured or cited, with the
measurement named (command, input, device, date) or the citation given.
Every theorem, invariant, and complexity claim is verified against the
code — ideally by a test that would fail if the claim were false — before
it is written down.

Required structure, in this order (sections may merge when a repo is
genuinely small, but none may be silently absent):

1. **Title + one-line thesis.** The name, then one sentence stating what
   the thing is and the claim it makes. No marketing adjectives doing the
   work of a definition.
2. **Why it exists.** The question it asks, stated as a question. The
   negative space: what it deliberately is not, what neighbouring tools
   already cover, and when a reader should use one of those instead.
   Prior art / uniqueness check belongs here, dated and sourced (registry
   searched, versions seen), not asserted from memory.
3. **Theory, with the mathematics properly stated.** Definitions first,
   then theorems/invariants, then proofs or proof sketches *where they
   are true*. State conventions exactly (signs, indexing, normalisation,
   edge cases: empty input, zero, overflow). Distinguish what is proved
   exhaustively (finite case split — say how many cases), what is tested
   on a sweep (say the range), and what is merely believed (label it, or
   delete it). Notation is defined before use; a symbol that means two
   things in two sections is a bug.
4. **Worked examples with real measured numbers.** At least one example a
   reader can check by hand, and the proving-ground numbers: deterministic
   checksums/counts identical across devices, rates labelled single-run
   with device and input size. Examples in the README compile and run —
   doctests (`#[doc = include_str!("../README.md")]` or equivalent) or an
   `examples/` file the README quotes verbatim. An example whose comment
   disagrees with its code is a failing example.
5. **API guide.** The public surface, grouped by type/module: what each
   operation does, its cost, its failure mode (panic vs `Result` vs
   `Option` — say which, and on what input), and which operations compose.
   Install snippet with the exact published name and version; the version
   in the snippet, the manifest, and the registry agree, or the README
   says plainly that the package is not yet on the registry.
6. **Honest limitations.** Complexity ceilings, missing operations,
   platform/`no_std` status, precision and overflow behaviour, security
   warnings where relevant — stated as facts about the current release,
   never as a roadmap. "X is O(n·m) schoolbook; there is no division" is
   a limitation. "Division coming soon" is WIP language: delete it.
7. **Interconnections.** Sibling repos/crates it composes with, the shared
   type or format at each handoff, and the map it belongs to (e.g.
   synergy-brainstorming `COMBINATIONS.md` / `INTERCONNECTIONS.md`).
   Cross-links are part of the deliverable, not decoration.
8. **References.** The sources the theory rests on — papers, texts,
   standards, the originals a parity claim is measured against — with
   enough detail (author, title, year, version) for a stranger to find
   them. A claim with no reference and no measurement does not ship.

Code quality is part of the same standard, because the README's claims
are only as good as the code under them:

- [ ] `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`,
  `cargo test --all-targets` (plus doctests) clean before publish.
- [ ] Rustdoc on every public item (`#![warn(missing_docs)]` or stricter);
  panics, errors, and complexity documented per function, not just in the
  README.
- [ ] No `unwrap`/`expect` in library paths; fallible operations return a
  named error type (`std::error::Error`), and error variants say what
  actually went wrong (an "empty" error for insufficient bytes is a lie
  the type system was asked to tell).
- [ ] Invariant tests pin every theorem the README states: exhaustive
  where the domain is finite, sweeps with named ranges where it is not,
  regression tests at input extremes.
- [ ] Counts and versions quoted in prose (family sizes, dependency
  counts, checksums) are re-derived at edit time, not copied from an
  older draft — stale counts are WIP language in numeric form.

First application: `trit-algebra` 0.1.1 (2026-12-27) — textbook README,
doctested examples, invariant tests for each stated theorem, `unwrap`-free
library paths, checked (`Option`-returning) vector operations alongside
the panicking ones.
## AGENT-FACING DOCUMENTATION DOCTRINE (2026-12-27, Casey)

Write for the minimal agent of the future: small context, no memory of
this conversation, literal interpretation, arrives by search with a
problem that is *close to* but maybe not exactly this component. The
README/CONTRACT/catalog entry must route that agent correctly even when
the answer is "not this one." Education is part of the deliverable:
every entry teaches where it sits in the web of components, not only
what it does in isolation. Interconnectedness is stated, never assumed
to be inferred.

Every README, CONTRACT, and catalog entry carries three routing
sections (exact headings, so a minimal agent can find them by string
match; merge into Interconnections only if the headings survive):

1. **`## Not this? Look next`** — near-miss routing. For each plausible
   wrong reason a reader arrived here, name the right component and the
   *because*: "If you need X, not Y, use [crate](link) — it does X;
   this crate refuses/does-not-do X." At least two near-misses where
   they exist; if none exist, say so and name the nearest neighbour
   anyway with the distinguishing test (input type, guarantee, cost).
   A dead end with no signpost is a defect.
2. **`## Goes with`** — companions and recipes. "What also goes with
   this": upstream producers of its inputs, downstream consumers of
   its outputs, and at least one concrete recipe (A → this → B) with
   the shared type/format named at each handoff. Name exact types,
   not vibes: `Vec<f64>` in, `Result<_, Error>` out, file format, units.
3. **`## Help improve / expand`** — invitations sized for a minimal
   agent. Open problems, extension points, and contribution hooks,
   each scoped so one small agent can finish it in one sitting:
   the file/function to touch, the invariant a test must pin, what
   "done" looks like (command + expected result). An invitation that
   needs the whole system in context is not an invitation.

Words chosen for minimal-agent interpretation:

- [ ] **Negative constraints first-class**: what it does NOT do, what
  inputs it refuses, what guarantees it does NOT make — stated as
  plainly as capabilities. A minimal agent over-generalises from
  positive claims; the fence is the documentation.
- [ ] **Exact signatures**: public functions/types quoted verbatim
  (name, argument types, return type), units, indexing, sign and
  normalisation conventions. No paraphrase of a signature.
- [ ] **Refusal/error variants enumerated**: every `Err`/`None`/panic
  path with the input condition that triggers it. "Returns an error
  on bad input" is not documentation; the variant list is.
- [ ] **No hype, no metaphor doing a definition's work.** Adjectives
  like "powerful/fast/elegant" are deleted or replaced by a number.
  Metaphor may follow a definition, never substitute for one.
- [ ] **Every claim measured or cited**: command, input, device, date
  for measurements; author/title/year for citations. Unmeasured
  claims are labelled believed/unverified or deleted.
- [ ] **Self-contained**: no "as discussed", no lane names, no dates
  that only make sense tonight, no reference to a conversation the
  reader cannot read. Links go to durable places (repo, registry,
  docs.rs), never to chat.
- [ ] **Routing is reciprocal**: if A says "not this, look at B",
  B's entry acknowledges the traffic ("arriving from A because you
  need X? start here"). One-way signposts rot; check the pair.
- [ ] **Catalog mirrors it**: `INTERCONNECTIONS.md` carries near-miss
  edges (A ⇢ B: "close but wrong when…") alongside handoff edges,
  so the map answers "where next?" not only "what connects?".

Test before shipping: hand the README alone to a cold reader (or a
minimal agent) with a near-miss problem. Pass = it routes to the
right component, or uses this one correctly, without asking a human.

## CONTRACT.md standard (2026-12-27, Casey greenhorn blueprint #2)

Every canonical crate ships a `CONTRACT.md` at repo root: the whole deal on
one screen (~250 tokens of prose; the signature list is as long as the API
is). A greenhorn — human or agent — reads it instead of the source.

Required, in order:

1. **Example** — ~5 lines, copy-paste, and compile-verified: the identical
   code lives in `examples/contract_example.rs`, so `cargo test` proves it.
   An example that does not compile is a defect, not documentation.
2. **Public signatures** — exact, extracted from `src/` (pub items, impl
   methods, trait methods, pub fields), never paraphrased from memory.
3. **Refusals / errors** — every `Refusal`/`Error` variant named; if there is
   no such enum, say so and state the `Option`/`Result`/panic behaviour.
4. **Invariants guaranteed** — only what tests pin; unproven claims labelled
   or deleted (README standard applies).
5. **When NOT to use** — the neighbouring tool that wins, named. A contract
   that cannot say no is marketing.

Generate with `scripts/generate_contract.py <crate-dir> --meta meta.json
--write --example-file`; hand sections (example/invariants/when-not) come
from the meta file or are preserved from the existing CONTRACT.md on
regeneration. Regenerate + re-verify the example on every API change;
a stale contract is worse than none.

## LEGO STUDS standard (2026-12-27, Casey greenhorn blueprint #3)

Crates compose like bricks only if the studs match. The studs:

- **Refusal over panic.** Fallible operations return
  `Result<T, Refusal>` (or the crate's named `Error`) whose variants name
  the failing field — never silently repair, never `panic!`/`assert!`/
  `unwrap` on caller input in library paths. Panics are for programmer
  errors inside the crate, documented as such. Where a panicking
  constructor already ships, add an additive `try_*`/`Result` variant;
  do not break the old signature to fix it.
- **Flat slices.** Numeric kernels take `&[f64]` in, `&mut [f64]` out,
  plus caller-owned scratch where workspace is needed — no hidden
  allocation in the hot path, no `Vec<Vec<f64>>` matrices at the seam.
  Length mismatch is a `Refusal`, not an index panic.
- **Verify hook.** Every constraint-bearing crate exposes
  `max_constraint_error(...) -> f64` (0.0 = invariant holds; infinity =
  refused/malformed input) and/or
  `verify_invariants() -> Result<Report, Refusal>`. One scalar a caller
  can assert on in a pipeline, log, or gate — the same name everywhere.
- **`#![forbid(unsafe_code)]`** unless unsafe is the point; then it is
  isolated, commented, and the exception is named in CONTRACT.md.

Retrofit rule: additive only (new variants, new hooks, the forbid attr).
Anything breaking or expensive is flagged in a synergy note table with
the cost named, not smuggled into a patch release.
