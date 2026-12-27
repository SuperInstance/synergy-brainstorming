# Interconnections — living map

Families, handoffs, and compatibilities across the fleet. Update this table when the map changes; dated detail goes in `NOTES/`.

## Proven handoffs

| From | To | Handoff | Status |
|---|---|---|---|
| conservation-sheaf-flow | edge-conservation | Diffuse in sheaf-flow, audit conservation in edge-conservation; READMEs cross-linked both ways (0.2.0, 2026-12-26) | Live |
| tile-refiner (PyPI) | tile-refiner (crates.io) | Python→Rust port, parity tests vs original, O(n²) IDF bug fixed in port | Live, 0.1.0 |
| plato-torch | tensor-spline | Shared pattern, not code: zero/lean core deps, capability behind optional extras | Pattern |
| freecps-core | freecps-cli | Lockstep versioning (both 1.0.4); CLI needs lib target for docs.rs | Live |

## Families (naming standardization candidates)

723 owned crates and counting; prefix families are how a stranger navigates. Candidates for standardization review — consistent prefix, consistent metadata, cross-linked READMEs:

| Prefix | Domain | Notes |
|---|---|---|
| `si-` | SuperInstance core utilities | si-homomorphic-hash, si-zero-knowledge, si-commitment-scheme — teaching-toy warnings kept |
| `lau-` | Mathematical structures | lau-free-probability-agents, lau-harmonic-analysis, lau-information-geometry |
| `flux-` | Flux algebra / flow | flux-algebra; collision lesson: generic names (flux-core) get taken — prefix early |
| `plato-` | PLATO rooms / engine | plato-torch (Python), plato-engine line; zero-core-deps pattern |
| `ternary-` | Ternary computing | ternary-tensor, ternary-bayesian, ternary-coordination, ternary-gauge-theory |
| `spectral-` | Spectral methods | spectral-fleet, spectral-prosody, spectral-conservation, heat-spectral |
| `conservation-` / `edge-` | Conservation laws | conservation-sheaf-flow ↔ edge-conservation handoff pair |
| `slackwater-` | Slackwater family | flux/lattice/swmidi/tempo/tminus/perception/tensor-midi; `[lib] name` pinned after renames |

## Shared patterns (logic standardization)

| Pattern | Where proven | Rule |
|---|---|---|
| Proving-ground doc | All crates published 2026-12-26 | Deterministic checksums identical cross-device; rates labelled single-run |
| Zero core deps + extras | plato-torch, tensor-spline | Core portable; GPU/heavy behind optional extras |
| Parity-tested port | tile-refiner | Rust port tested against Python behaviour; speedup curve published |
| Fresh-clone publish | Whole 2026-12-26 drive | Default branch only, registry-verify, docs.rs check |
| Rate-limit queue | Sweep of 269 new crates | Detached queue, 1/11min, 429-retry, status log |

## Open seams

- Naming: crate name ≠ repo name in several places (homomorphic-hash repo → si-homomorphic-hash crate). Standardize or document per family.
- Python ↔ Rust: survey of 1,176 Python repos ranked port candidates; tile-refiner done, jazz-voicing-engine next (its README claims a PyPI package that 404s — fix the claim or ship the package).
- Docs.rs: lib-target requirement now in STANDARDS.md; older bin-only crates may still be failing silently.


## Bridge metric (#10, snapshot 2026-12-27 ~09:52 UTC)

Owned crates 747; bridge crates **15** with the -bridge suffix (unchanged since
mining at 725) / 18 containing "bridge" = 2.0% of estate. Per-family
density: plato 7/90 (7.8%), fleet 1/17 (5.9%), flux 1/40, quilt 1/40,
ternary 1/84, lau 1/99, conservation/agent/spectral/sheaf 0. Music-ish set
(23) carries 3 bridges (13%, densest seam) — addressed by
symbolic-music-core. Shared-type cores now cover 6/10 combination families
(conservation, entropy-codec, flux-vm-core, plato-tile-core,
math-agent-core, symbolic-music-core). Plato bridges have not withered yet
despite plato-tile-core: bridge count falling is the metric, diff against
this snapshot next time. Detail: NOTES/2026-12-27-crew-b-combinations-7-8-10.md.
