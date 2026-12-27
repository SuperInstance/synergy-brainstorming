# 2026-12-26 — Hardening slice A checklist results

Scope: conservation-core, entropy-codec, coboundary-core, flux-vm-core,
plato-tile-core, tile-refiner (Python), jazz-voicing-engine, by-bearing,
which-way, brownian-motion, undisguise. All audited against STANDARDS.md;
all 10 Rust crates were already published at 0.1.0 with docs.rs builds green
and tests passing. Every crate below shipped 0.1.1 (tile-refiner: repo +
wheel verified, PyPI upload pending credentials — see gaps).

## Per-crate

| crate | gaps found | fixed in 0.1.1 |
|---|---|---|
| conservation-core | no CI, no cross-links, `partial_cmp().unwrap()` in eigenvalue sort | CI added, Related links, NaN-safe sort |
| entropy-codec | no CI, no cross-links | CI added, Related link. Internal unwraps audited: heap pops + fixed-size `try_into` behind length guards — invariant, left as-is |
| coboundary-core | missing documentation/readme metadata, no install snippet, no CI, fmt+clippy fail (needless_range_loop), NaN-unsafe sort | all fixed; apply_laplacian rewritten with chunk iterators |
| flux-vm-core | missing documentation metadata, no CI, clippy manual_is_multiple_of | metadata, CI incl. `--no-default-features` build, cross-links; clippy allow with justification (is_multiple_of would silently raise MSRV to 1.87) |
| plato-tile-core | missing documentation/readme metadata, no install snippet, no CI, fmt+clippy fail (derivable Default, from_str) | all fixed; Default derived, from_str allow justified (infallible-by-design, not FromStr) |
| jazz-voicing-engine | clippy fail x3, no limitations section, CI lacked fmt/clippy | all fixed; honest Limitations added |
| by-bearing | missing documentation/readme metadata, README install was git-only | metadata + crates.io snippet |
| which-way | same as by-bearing | same fix |
| undisguise | same + no cross-link | same fix + Related |
| brownian-motion | **GBM bug: missing exp()** — price collapsed to ~0 in one step; dual-license with placeholder MIT copyright; no install snippet; no examples/; clippy items_after_test_module | exp() fixed + regression test (mean log-return), Box-Muller u1=0 guard, MIT aligned with real LICENSE, snippet, examples/basic.rs, test module moved |
| tile-refiner (Python) | **IDF bug: plain log(n/count) = 0 for one-doc corpus**, zeroing every confidence so refine() returned [] (2 tests failing on main); tokenizer dropped alphanumeric terms (doc1); pyproject missing license/keywords/classifiers/urls; no CI; no limitations | smoothed IDF log((1+n)/(1+count))+1, confidence clamped, tokenizer `[a-z][a-z0-9]*`, metadata, CI (3.10/3.12), Limitations + Related; 17/17 tests pass |

## Verification

- Local per crate: `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`,
  `cargo test` (incl. doctests + examples) — all clean; flux-vm-core also
  builds `--no-default-features`.
- CI green on GitHub for all 11 repos after push.
- crates.io registry-verified 0.1.1 for all 10 Rust crates; docs.rs builds
  checked after publish.
- Publishes paced ~65s apart, coordinated around publish-queue (269-crate
  sweep) and publish_merged re-run; no crate raced (only overlap,
  brownian-motion, was already published by the queue at 0.1.0).

## Process notes / new standard candidates

- **A green test suite can still ship a broken core formula.** brownian-motion
  GBM and tile-refiner IDF both passed their published tests while being
  wrong on the main path; both were caught by reading the math during
  hardening, and both now have regression tests that pin the *quantity*
  (mean log-return; non-empty artifacts from a one-tile corpus), not just
  shape. Candidate standard: every simulation/scoring crate carries at
  least one test asserting a known analytic value.
- **pyproject table ordering bites**: inserting `[project.urls]` mid-`[project]`
  silently re-homes following keys (`dependencies` became a URL). CI caught
  it; local pytest with PYTHONPATH did not. Candidate standard: Python
  packages verify with a real wheel build (`pip wheel .`), not just tests.
- conservation-core had no `.gitignore`; a blanket `git add -A` committed
  `target/`. Removed + `.gitignore` added same session. Check `.gitignore`
  exists before any fleet `add -A`.
- README install snippets pointing at git for already-published crates
  (by-bearing, which-way, undisguise) — snippet audit should compare
  against the registry, not just presence.

## Remaining gaps

- tile-refiner 0.1.1 not on PyPI: no PyPI credentials/twine on the ProArt.
  Repo is pushed, CI green, wheel builds; needs a credentialed upload.
- homepage fields left as-is where identical to repository (STANDARDS says
  omit-if-redundant; not churned in a patch release).
- entropy-codec / jazz-voicing-engine internal invariant unwraps remain
  (audited, unreachable on user input); converting them is a refactor, not
  a patch.
