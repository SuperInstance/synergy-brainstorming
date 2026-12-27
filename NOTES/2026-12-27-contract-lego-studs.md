# CONTRACT.md + Lego studs — canonical 20 (2026-12-27)

Greenhorn blueprint items 2+3. Standards appended to `STANDARDS.md`
(CONTRACT standard + LEGO STUDS) and mirrored as new files in
SuperInstance/superinstance (`STANDARDS.md`, `scripts/generate_contract.py`;
additive only, no existing lines touched there). Generator:
`scripts/generate_contract.py` here — extracts exact pub signatures / impl
methods / trait methods / pub fields / Refusal+Error variants from `src/`,
preserves hand sections, writes the example to
`examples/contract_example.rs` so `cargo test` compile-verifies it.

## Result

- CONTRACT.md: 20/20 canonical crates (12 tonight + 8 fixups), each with
  ~5-line example, exact signatures, refusals/errors, invariants,
  when-NOT-to-use. Examples compile-verified AND run: 20/20.
- `cargo test --all-targets`, `cargo clippy --all-targets -- -D warnings`,
  `cargo fmt --check`: clean 20/20 after retrofits (invariant-flow needed
  two documented crate-level clippy allows: needless_range_loop index
  kernels, neg_cmp_op NaN guards; one useless_vec test fix).
- Retrofits (additive): `#![forbid(unsafe_code)]` added to 15 crates
  (4 already had it; edge-conservation skipped, see flags);
  `max_constraint_error` added to 15 crates; `A2Quantizer::try_new`
  (splat-lattice) as the refusal-style constructor pattern.
- Patch bump on all 20; publish queued behind the running finishers
  (registry pacing + cargo package-cache lock contention), tonight's 12
  first, 429-retry finisher with registry verification per crate.

Process notes / deficits: CONTRACT prose is ~250 tokens but exact
signature lists push signature-heavy crates past it (west-african-math
765 words, sensor-geometry 571, plato-tile-core 557) — exactness won.
`cargo fmt` churn in evolving-state-ledger (143 lines) and splat-lattice
(45) is mechanical fmt-only. Verify ran with a private CARGO_HOME
(symlinked registry) because publish finishers held the package-cache
lock; publish itself uses the real CARGO_HOME in the finisher.

## Audit table (lib paths, pre-retrofit; assert counts include doc examples)

| crate | Refusal/Error | assert/unwrap | &[f64] seam | retrofit | flagged |
|---|---|---|---|---|---|
| conservation-core | LedgerError | 6/1 | yes | forbid, max_err | asserting constructors -> try_* |
| entropy-codec | CodecError | 2/15 | yes | forbid, max_err (Kraft) | 15 internal unwrap: audit each |
| coboundary-core | none | 6/0 | yes | forbid, max_err | no Refusal; length-mismatch panics |
| flux-vm-core | Error | 1/1 | partial | max_err (violations) | — |
| plato-tile-core | Reject (stage) | 1/1 | n/a tiles | forbid, max_err | no numeric seam (domain types) |
| invariant-flow | Refusal | 0/0 | yes, exemplary | max_err | clippy allows (documented) |
| evolving-state-ledger | Error | 0/0 | yes | forbid, max_err | fmt churn |
| constraint-diffusion | Refusal | 0/2 | yes | max_err | 2 unwrap audit |
| proof-carrying-decision | Spec/CertError | 1/5 | yes | forbid, max_err | 5 unwrap audit |
| sensor-geometry | Error (module) | 6/1 | n/a exact ints | max_err alias | asserting quantizer ctors -> try_* |
| splat-lattice | none | 6/0 | partial | forbid, max_err, try_new | remaining asserting ctors |
| bayesopt-core | none | 2/1 | yes + Vec<Vec<f64>> | forbid, max_err | GP fit seam -> flat slice+scratch (breaking) |
| si-homomorphic-hash | none (bool) | 0/0 | n/a bytes | forbid | max_err n/a; verify() is the hook |
| si-zero-knowledge | RangeProofUnsupported | 0/0 | n/a | forbid | max_err n/a; teaching toy |
| si-commitment-scheme | RandomnessError | 0/0 | n/a | forbid | max_err n/a; teaching toy |
| flux-algebra | none | 0/0 | partial | forbid | max_err n/a (exact algebra) |
| conservation-sheaf-flow | SheafError | 0/0 | yes | forbid | max_err needs scalar-total semantics design |
| edge-conservation | none (report) | 0/0 | yes | max_err | forbid skipped: tests use unsafe (env) |
| ergodic-transport | none (Option) | 2/0 | yes | forbid, max_err | no Refusal; Option is the refusal |
| west-african-math | none (Option) | 0/0 | yes | forbid, max_err | no Refusal enum |

## Flagged breaking / expensive (not done, by design)

1. Refusal-returning constructors where `new` asserts (coboundary,
   sensor-geometry, splat-lattice remainder, bayesopt, conservation):
   additive `try_*` per crate is cheap but each needs its refusal
   vocabulary designed; splat `try_new` is the pattern. Next minor.
2. bayesopt `Gp::fit(Vec<Vec<f64>>)` -> flat `&[f64]` + scratch: breaking.
3. conservation-sheaf-flow `max_constraint_error`: needs a defined scalar
   (per-component total deviation) exposed from FlowState; design first.
4. edge-conservation `forbid(unsafe_code)`: blocked by unsafe in tests;
   cfg-gate the allow to tests or move env tests out.
5. entropy-codec internal `unwrap` x15: classify validated-internal vs
   caller-reachable before touching.

Synergy: CONTRACT.md is the seam document COMBINATIONS.md handoffs can
now cite instead of source; `max_constraint_error` gives every
constraint crate the same scalar for pipeline gating/logging, and
Refusal variants name the failing field across invariant-flow /
constraint-diffusion — the two exemplary studs to copy.
