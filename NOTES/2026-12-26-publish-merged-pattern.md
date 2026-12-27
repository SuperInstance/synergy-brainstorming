# 2026-12-26 — publish_merged pattern (best practice)

Claude publish run, Casey-approved 2026-12-26. Pattern worth reusing for bulk crates.io publishing:

- Merged-only: publish only from the already-merged branch in each repo; never merge, never edit code/README/versions in the publish pass.
- Manifest gate: verify manifest name+version matches the publish list before doing anything; mismatch = skip with reason.
- Test-first: cargo test for the exact package before cargo publish; test failure = failed row, move on.
- Skip-existing: check crates.io index first; already-published versions are skipped, so the run is safe to stop and restart.
- Rate-limit patience: on 429, sleep 5 minutes and retry the same crate.
- TSV ledger: publish_results.tsv rewritten after every crate (name, version, state, reason); failures get one retry pass at the end (dependency ordering).
- Caps: CARGO_BUILD_JOBS=2 on shared WSL; sweep queue paused (SWEEP-HOLD) for the duration, resumed by a finisher script on completion.

Run: 207 crates, publish_merged.py on ProArt, started 2026-12-26 21:22 AKST.
