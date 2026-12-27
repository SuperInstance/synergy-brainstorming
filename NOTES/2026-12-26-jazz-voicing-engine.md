# 2026-12-26 — PyPI→Rust #2: jazz-voicing-engine

Lane A, second build from `pypi-to-rust/SURVEY.md` (#1 tile-refiner done).

## Shipped

- Repo: https://github.com/SuperInstance/jazz-voicing-engine-rs (public, MIT)
- Crate: `jazz-voicing-engine` 0.1.0, zero dependencies — publish hit crates.io new-crate 429 twice (concurrent lanes), then ProArt (only crates.io login) went unreachable ~22:40 AKST; published + registry-verified 2026-12-26 23:00 AKST after ProArt recovery
- Full port of the Python original (1,103 LOC): chord parsing, drop-2 /
  rootless / quartal / shell / guide-tone voicings, voice leading,
  comping (Evans/Kelly/Hancock/Garland/Green/Flanagan), walking bass,
  MIDI events + dependency-free SMF export (Python needed optional mido).

## Findings worth keeping

- **The Python package was never on PyPI.** README says
  `pip install jazz-voicing-engine`; PyPI 404s (verified 2026-12-26).
  The crate is the engine's first registry release anywhere. The README
  quick-start pitches and its `generate_voicing()` call also never
  matched the shipped code — both fixed/documented in the Rust README.
- **Seeded-RNG parity is portable.** Comping + walking bass seed
  CPython `random.Random(42)`. Reimplementing MT19937 with Python's
  `init_by_array` seeding (~120 LOC, no deps) makes Rust output
  bit-identical to Python, velocity jitter and approach notes included.
  Verified against CPython's known seed-42 sequence
  (0.6394267984578837…, randint(1,100)=82). This pattern applies to any
  future port whose Python original seeds `random`.
- Faithful quirks kept + tested: bare `m` = min7, `Am9` = dominant 7+9,
  `C9` = maj7+9, guide tones return the shell label. README comping
  aliases (`kelly` etc., which Python rejects) accepted as extension.
- One output-identical speedup: nearest-pitch lookup steps pitch-class
  candidates arithmetically instead of scanning the register —
  voice-lead 32 chords 29 µs → 8 µs on Thor.

## Measured (release, CARGO_BUILD_JOBS=2, 2026-12-26)

| workload | Thor (AGX, aarch64) | ProArt (WSL2, x86_64) |
|---|---|---|
| parse 12 symbols | 0.9 µs | 0.3 µs |
| voice-lead 32 chords (rootless) | 8.1 µs | 9.3 µs |
| comp 32 chords/32 bars | 27.7 µs | 26.4 µs |
| walk 32 chords/32 bars | 10.1 µs | 7.7 µs |

~0.25 µs per voice-led chord; a 32-bar comp+bass arrangement in <50 µs.
Pairs with swmidi / tensor-midi: re-voice inside a real-time MIDI
pipeline, no interpreter, no GIL. 20 tests green on both boxes
(18 parity + RNG + doctest).

## Survey queue next

- #3 eisenstein-triples: repo exists, crate name + `-rs` repo free,
  PyPI 404; still needs dedup check vs existing eisenstein crates.
- #4 regime-detection: `conservation-regime` crate 0.1.0 already exists
  (repo SuperInstance/conservation-regime, updated 2026-05-29) — check
  whether that already covers the Python package before building.
- crates.io new-crate rate limit bit during this publish (429 until
  07:30 GMT); concurrent publish lanes need pacing, not racing.
