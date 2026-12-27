# How constraint geometry could improve Gaussian splatting, especially real-time

Research note, 2026-12-27. Question (Casey): can the exact/geometric line —
Pythagorean-exact rotors, Eisenstein lattice, constraint geometry — greatly
improve Gaussian splatting, especially in real time?

Short answer: **the biggest lever is conservation-budget pruning (+2.8–3.3 dB
over opacity ranking at equal count, measured); the lattice lever is real,
free, and small (0.167 dB); exact rotors are a dynamic-scene concern, not a
static real-time one.** None of it touches the two dominant real-time costs
(depth sorting and rasterization overdraw) directly — it attacks bytes and
count, which is what makes sorting and rasterization cheaper downstream.

## Where real-time 3DGS actually spends

- **Sorting**: depth order changes every frame; identified as the major
  bottleneck on constrained devices due to memory bandwidth (Neo, ASPLOS'26:
  reuse-and-update sorting cuts DRAM traffic 94.5%). Tile duplication
  multiplies the sort payload.
- **Rasterization**: fragment overdraw — every splat touching a tile is
  blended per pixel; redundancy in shared terms is large (axis-oriented
  rasterization cuts MACs up to 63%).
- **Memory bandwidth generally**: 59 f32/splat = 236 B, ~80% of it degree-3
  spherical harmonics. Training and rendering are bandwidth-bound, not
  compute-bound (Faster-GS).
- **Densification bloat**: uncontrolled splitting produces millions of
  splats, >33% at opacity <0.1 in reported statistics; compact methods
  (Compact-3DGS, GS², POP, memory-bounded) cut count 40–90% at ≤0.5 dB
  *with training in the loop*.

## Ideas ranked

### 1. Conservation-budget pruning / densification — biggest measured win
Rank splats by opacity mass `opacity × projected area` (share of the image
opacity budget, γ+H=C thinking) instead of opacity alone. Synthetic
8,000-splat exact-compositing scene, PSNR vs full render:

| keep | opacity | mass | random |
|---|---|---|---|
| 50% | 29.15 | **31.92** | 22.35 |
| 25% | 22.11 | **25.43** | 17.70 |

Deadband on mass: drop 16% of splats at 44.7 dB (free), 7.7% at 52.9 dB.
Production form: mass-budgeted densification during training (split only
where mass gradient demands, hard budget N_max as a conservation law, not a
heuristic), deadband cull per frame at negligible cost. This is the
constraint-theory contribution with teeth: the budget is the invariant,
count is a reading.

### 2. Eisenstein A₂ lattice quantization — free 0.167 dB, storage-side
Optimal 2D quantizer at equal density: G(A₂)=0.080188 vs G(ℤ²)=0.083333.
Measured MSE reduction 3.7% (theory 3.77%) over 1M points; render PSNR gain
+0.03…+0.39 dB (noisy, sign consistent). A₂×ℤ in 3D: −2.6% MSE (0.11 dB);
true optimum A₃* would give 0.257 dB. Applies to position pairs and
log-scale pairs; codes are Eisenstein integers. Honest cost: brute-force
nearest-point encode measured 26× scalar rounding on Thor GPU (4.80 vs
0.18 ms/1M, contended) — encode once, decode at load, never per frame.
Shipped as crate `splat-lattice` 0.1.0 (repo public; publish queued behind
crates.io rate limit at write time).

Where it could matter more: **integer Eisenstein coordinates as the native
representation** — tile assignment, spatial hashing, and Morton-style sort
keys computed in integer lattice arithmetic, hexagonal tiles matching the
Voronoi cell (fewer boundary splats duplicated across tiles than square
tiles at equal area — unmeasured, next experiment), and SH coefficient pairs
quantized on A₂/E₈ (E₈ gain 0.65 dB over scalar at 8D — SH is 80% of bytes,
so lattice VQ there is where geometry could actually move bandwidth).

### 3. Exact Pythagorean rotors — dynamic/4D only
Float32 rotation composed 10⁶ times: orthogonality error 0.0056, det 1.004,
angle error 3.2×10⁻⁴ rad. Static scenes never compose rotations per frame
(camera matrix is recomputed, splat quaternions are stored), so this does
not help static real-time. It matters for 4D/dynamic splats, articulated
splat rigs, and long-horizon simulation where covariance orientation is
integrated. Exact rational rotors overflow i128 after ~21 compositions at
denominator 65 — bounded exactness, needs periodic exact reset. Honest
verdict: niche, later.

### 4. Spectral/sheaf smoothing over splat graphs — unmeasured
Covariance/color regularization via L=δᵀδ on the splat kNN graph
(coboundary-core) during training; plausible quality-per-splat gain,
no numbers yet. GS²'s graph redistribution (12.5% count, higher PSNR)
suggests graph structure is where compaction headroom lives.

### 5. Integer-exact projection — mostly a mirage
Projection error is not the bottleneck; float32 EWA splatting error is
already below visual threshold at production resolutions. Skip.

## What production would take

1. Mass-budget densification inside a real trainer (gsplat/splatfacto fork),
   evaluated on Mip-NeRF 360 vs Compact-3DGS/GS² at equal count.
2. A₂/E₈ lattice VQ for SH + positions in an .spz-style format, decode in
   the loader, bytes/splat at equal PSNR on real scenes (target: beat
   scalar-quantized baseline by the theoretical margin, no more).
3. Hexagonal tile rasterization experiment: boundary-duplication count vs
   square tiles at equal area.
4. Real-scene validation of everything above — synthetic scene numbers are
   mechanism proof, not product proof.

## Sources
Kerbl et al. 2023 (3DGS); Neo (arXiv:2511.12930); axis-oriented rasterization
(arXiv:2506.07069); NSVQ compression (arXiv:2504.03059, 45× at ~0 dB);
Faster-GS; Compact-3DGS / GS² / POP / memory-bounded 3DGS surveys;
Conway & Sloane lattice second moments (G(A₂)=5/(36√3)).

---
Synergy update 2026-12-27: woven with the other splat lanes in [SPLAT-WEAVE.md](SPLAT-WEAVE.md) — near-additive +2.37 dB at equal bytes/updates, snap certificate breaks under budget, t-minus score needs its sigma^2 factor.
