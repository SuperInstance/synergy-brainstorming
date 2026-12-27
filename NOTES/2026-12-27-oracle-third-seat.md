# Oracle as third experiment seat — 2026-12-27 overnight (lane A)

## Deficits first
- Oracle is **aarch64** (OCI Ampere, Neoverse-N1, 4 cores, 23 GiB RAM), **not x86_64** — it is an independent-architecture seat vs the ProArt, not an x86_64 CI replica. Disk 82% full (8.2 G free of 45 G) bounds target-dir retention; clones' `target/` dirs are deleted after each run.
- `cargo`/`rustc` 1.99.1 exist at `~/.cargo/bin` but are **off the default PATH** — every lane must export it or conclude (wrongly) there is no Rust.
- Resident load: ollama runner (~1 core when active), several idle zcode/mcode seats, cloudflared, three uvicorn apps (:8001-:8003). Load ~0.6-1.3 during this lane; caps held at CARGO_BUILD_JOBS=2 / OMP threads=2.
- Quilt staging `/tmp/quilt-pub` contains only `node_modules` — untouched, not published (needs Casey's same-turn tap).
- Named-crate mismatch: `palaver-math`, `qprobe`, `training-throttle`, `freecps` repos have **no root Cargo.toml** (TS/Python/research trees, no nested Cargo.toml found), and crates.io has no crate literally named `freecps` (checked 2026-12-27). `harmony-core`, `slackwater-flux-core`, `swmidi` have no same-named SuperInstance repo. Whoever publishes those owns reconciling names; this lane verified what exists.
- `eisenstein-bench` builds/clippy/docs clean but has **0 tests**.
- Ergodic sweep round 1: lazy cycle walk at n=10000 did **not** reach TV<0.01 within the 2.0M-step cap (scaling from n=1000's 420,900 steps predicts ~42M). Cap/chunk fixed for rounds 2-3; round 1 recorded as a non-convergence, not a mixing time.

## Inventory
Ubuntu, kernel 7.0.0-1013-oracle, up 84 days. gh logged in as SuperInstance. Python numpy 2.3.5 / scipy 1.18.1. Booked on agent-inbox `schedule/oracle.md` (commit 347bd77, ~8h, check-by 2026-12-27 12:15 UTC).

## Fresh-clone verification (aarch64, rustc 1.99.1, cargo test --release + clippy --all-targets + rustdoc -D warnings)
Tonight's 11 repos all pass tests (114 tests total): fuel-meter 10, spectral-gap 8, bearing-uncertainty 9, deadband-filter 11, obstruction-consensus 8, trit-algebra 28, symbolic-music-core 9, math-agent-core 11, origin-centric-frames 6, laminar-guard 7, pythagorean-exact 7. Plus ergodic-transport-rs 57 and sheaf-cohomology 81, clippy+doc clean.
- Rustdoc failures found and **fixed+pushed** (no version bump; publishing lane owns that): obstruction-consensus c1eff96, laminar-guard 3b4adbf — bracket notation (`scores[j]-scores[i]`, `E[wait]`) parsed as intra-doc links.
- Clippy warnings left for owners: symbolic-music-core 4 (manual div_ceil/checked-div, needless range loop, OR-pattern range), pythagorean-exact 1 (unnecessary >= y+1).

## Long sweeps (round 1, seed 20261227, ~/oracle-night/sweeps.log on Oracle)
- Cycle Laplacian lambda2 matches 2-2cos(2pi/n) exactly to n=4000 (2.467e-6); grid 100x100 (n=10000) lambda2=9.674e-4, lambda_max=7.992.
- Dense eigvalsh (GOE/semicircle): n=2000 in 2.97 s, edges [-1.996, 1.987] vs theory +/-2. Oracle does dense n=2000 eigensolves in ~3 s — sheaf-spectra work at that scale is cheap here.
- Ergodic lazy cycle: relaxation time 1,014 (n=100) / 101,322 (n=1000); TV<0.01 at 4,300 / 420,900 steps (~4.2x relaxation). n=10000 non-converged within cap (above).
- Wishart/Marchenko-Pastur: n=2000, c=0.25 support empirical [0.258, 2.235] vs MP [0.25, 2.25], var 0.2501 vs 0.25; c=1.0 max 3.982 vs 4.0, var 1.0035. Free-probability invariants hold at n=2000 on this seat.

## Queued overnight on Oracle
`~/oracle-night/queue.sh`: sweep rounds 2-3 at 30-min spacing (fixed ergodic chunking), logs in `~/oracle-night/sweeps.log`; verification table in `~/oracle-night/results.tsv`, per-repo logs in `~/oracle-night/logs/`. Synergy: Oracle = aarch64 proving seat + always-on sweep host; ProArt = x86_64/RTX 4050; Thor = GPU scale. A crate green on all three is architecture-portable, not just green.
