# constraint-traces — verified training trace pipeline (2026-12-26)

Repo: https://github.com/SuperInstance/constraint-traces (public, MIT)
Built/run on Thor ~/constraint-traces (CPU only).

2,400 train / 320 eval constraint-first SFT traces, 8 families x
(300+40): budget, spectral, entropy, flux-vm, tile-pipeline, ergodic,
honest-uncertainty, blowup-refusal. ~47% adversarial refusal/abstention
with bounded alternatives. Every numeric claim computed by the
published crates and re-verified by a second independent route;
discards counted in data/stats.json (97 train + 13 eval incl.
duplicate prompts). Regenerate: cargo build --release &&
./target/release/constraint-traces data 300 40 (deterministic seeds,
train 1,000,000.. / eval 9,000,000.., ~1.4 s).

Pointer + deficits: CONSTRAINT-NATIVE-QWEN.md §13.
