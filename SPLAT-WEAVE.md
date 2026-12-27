# Splat weave — origin + snap + t-minus + conservation, measured together

Research note, 2026-12-27. Question (Casey): origin-centric storage,
lattice snapping, t-minus event scheduling, conservation-budget pruning —
does weaving the constraint-geometry mechanisms into one dynamic Gaussian
splat pipeline beat the sum of its parts, or do they cannibalize?

Short answer: **they compose near-additively (+2.37 dB over
opacity/global/round-robin at equal bytes and equal updates), mass
pruning is most of it, snap contributes structure not quality, and the
whole weave is paid for in latency and worst-case error.** One new
mechanism finding fell out: the t-minus score needs its σ² factor.

Companion docs: [GAUSSIAN-SPLAT-GEOMETRY.md](GAUSSIAN-SPLAT-GEOMETRY.md)
(lattice + mass pruning, the prior), [SENSOR-GEOMETRY.md](SENSOR-GEOMETRY.md)
(snap/noise geometry this reuses), [AGENT-PERCEPTION.md](AGENT-PERCEPTION.md)
(perception-side event budgets). Code: crate
[splat-lattice](https://github.com/SuperInstance/splat-lattice) 0.2.0
(weave primitives: `OriginFrame`, `SnapTrigger`/`ConfirmGate`,
`error_score`/`TokenBank`/`select_updates`).

## The four lanes (synthetic, deterministic, CPU numpy)

### Lane 0 (prior): conservation mass-budget pruning + A₂ lattice
8,000-splat alpha-compositing scene: keep 50% by mass
(opacity × projected area) **31.92 dB** vs 29.15 by opacity (+2.77);
keep 25%: +3.32 dB. Deadband culls 16% at 44.7 dB. A₂ Eisenstein
quantization: 3.77% MSE (0.167 dB) at equal density, theory-confirmed.
Detail: GAUSSIAN-SPLAT-GEOMETRY.md.

### Lane 1: origin-centric storage
8,192 splats, 64 clusters, exact compositing. Position saving
~1.0 B/splat at equal step = 22% of position bytes but only **2.7% of
a 36.5 B record** — position is not where the bytes are. Optimum
50–128 splats/origin (164 origins best clustered; 1,193 origins worse
than global). Explicit per-splat cluster ids erase the gain (implicit
sorted assignment required, which fights depth-sort order). Chain
error √L for random offsets, **∝L for correlated offsets** — snapping
correlates quantization error, so chains + snapping is the dangerous
combination; tree depth + re-anchoring required. LOD truncation
strong: 0.89 B/splat position → 25.6 dB vs flat global 14.0 dB, but
position-only LOD barely moves total bytes unless count/attributes
also LOD.

### Lane 2: snapping
220 anisotropic 2D splats, dynamic. Snap-timed updates **lose mean
PSNR at equal update budget in every regime** (−0.1…−1.0 dB normal
speeds, −9.2 dB fast movers). What snap buys: **max error = δ/√2
exactly**, speed- and budget-independent, while periodic max error
grows unboundedly (28× the bound at 30× speed). Hybrid
crossing-trigger + exact-value recovers most of the PSNR gap. Noise
blow-up starts σ≈δ/10, doubles budget by σ=δ/4 (same as
SENSOR-GEOMETRY.md); confirm-2 on consecutive *changed* frames is the
budget fix (same-cell confirm starves fast movers). Covariance
snapping is pure loss. Byte savings are mostly generic quantization,
not the lattice (~2 B of ~28 B).

### Lane 3: t-minus events
120 splats, 400 frames. Bursty motion, equal renders: **+1.45 dB at
R=40, +3.17 dB at R=80**; loses at low budget (−0.56 at R=20) and
exactly zero gain under uniform motion. Paid in latency (mean age
14.3 vs 4.5 frames at R=40). Across splats, raw displacement
countdown loses to round-robin everywhere; error-weighted countdown
amp²(1−exp(−d²/4σ²)) flips it to +0.47…0.75 dB. Conservation banking
adds +0.04…0.09 dB once the score is right, ~nothing before.
**Scene cut is the killer**: −3.62 dB post-cut vs fixed clock;
watchdog fix costs +34% renders. Correlated change breaks t-minus,
iid prediction noise mostly averages out.

### Lane 4: the weave (this note's new measurement)
One pipeline: mass pruning (keep 1800/2400) + origin-relative storage
(16 implicit origins, ~112 splats/origin, 12 B/origin overhead charged
against position bits; step 0.00525 vs global 0.01562) + hybrid
snap-trigger (δ=0.008, exact values) + error-weighted t-minus
((amp·σ)²(1−exp(−d²/4σ²)), token bank cap 3u, overflow force-spend).
64×64 additive render, T=220 bursty frames, 3 seeds. **Equal bytes**
(9,900 B storage, every variant) and **equal update allowance**
(90/frame; actual 19,530–19,800, full spends 1.4% less than baseline).

| variant | PSNR | Δ vs full | mean age (f) | max age | max err | p99.9 err |
|---|---|---|---|---|---|---|
| **full weave** | **21.16** | — | 15.7 | 81 | 0.505 | 0.116 |
| −mass (opacity) | 19.54 | −1.62 | 15.4 | 40 | 0.509 | 0.111 |
| −origin (global) | 20.81 | −0.35 | 16.3 | 97 | 0.495 | 0.121 |
| −snap (all eligible) | 21.16 | −0.00 | 17.3 | 85 | 0.506 | 0.117 |
| −tminus (snap-FIFO) | 20.76 | −0.40 | 11.8 | 41 | 0.387 | 0.072 |
| mass-only | 20.29 | −0.87 | 9.2 | 20 | 0.404 | 0.086 |
| baseline (opacity+global+RR) | 18.79 | −2.37 | 9.2 | 20 | 0.408 | 0.085 |

## Honest deficits

1. **Mean up, tail down.** Full weave max error 0.51 vs baseline
   0.41, mean age 15.7 vs 9.2 frames (~262 vs 153 ms at 60 fps).
   The snap δ/√2 certificate **does not survive weaving**: under a
   hard update budget crossed splats queue, and the bound was a
   property of unbudgeted snap. Anyone needing the certificate must
   serve every crossing (budget be damned) or cap queue age and pay
   the watchdog price from lane 3.
2. **Snap = 0.00 dB in the weave.** Its contribution is fully
   redundant with t-minus scoring for mean quality; it remains as
   zero-state candidate generation and the (unbudgeted) certificate.
   A mass + t-minus two-component pipeline keeps ~85% of the gain
   with no format constraints (no implicit-sort, no lattice).
3. **Mass magnitude is regime-made.** Additive peak-amplitude
   rendering makes energy ∝ opacity·σ², exactly what mass ranks.
   Direction trustworthy (lane 0 alpha compositing agrees), 1.62 dB
   not portable. At 50% kept (pilot) the pruning floor swamped all
   other components; keep-all at equal bytes is infeasible at this
   budget (payload floor) — pruning is what makes the budget
   feasible, part of its real value.
4. **Origin is small and bounded** (+0.35 dB here, 2.7% of record in
   lane 1) and imposes implicit-sorted storage. Worth it only if the
   format already sorts/clusters for other reasons.
5. **Inherited failure modes, untested in weave**: scene cut
   (−3.62 dB, lane 3), sensor noise σ≳δ/10 budget blow-up (lane 2),
   correlated-offset chain error ∝L (lane 1), uniform motion (zero
   t-minus gain), low budget (t-minus loses). No occlusion, camera
   motion, SH/attribute coding, entropy coding, or real scenes
   anywhere in the four lanes. Synthetic mechanism proof, not
   product proof.

## New mechanism finding: the σ² in the score

Lane 3's score amp²(1−exp(−d²/4σ²)) was derived in a constant-σ
scene. In the weave (σ varies), that score **lost to snap-FIFO by
0.66 dB** in pilot — bright small splats over-served. The MSE of a
displaced Gaussian is ∝ amp²σ²(1−exp(−d²/4σ²)); restoring σ² flipped
t-minus to +0.40 dB over FIFO. General form: the countdown must count
*predicted error energy in the units the renderer actually sums* —
every factor the scene holds constant is a factor the score can
silently drop. Same lesson as sensor-geometry's amplitude weighting,
one level down.

## Synergy note (2026-12-27)

The four mechanisms attack four different error terms — which splats
exist (conservation), position precision (origin), update eligibility
(snap), update priority (t-minus) — and minus-one losses sum to the
full gain (2.37 dB) almost exactly. Near-additivity is the synergy:
these are orthogonal budget axes, not competing heuristics, so each
lane's measured win survives composition. The two non-obvious
couplings are both negative and both now priced: budget breaks snap's
certificate, and constant-σ assumptions break the t-minus score.
Cross-links: SENSOR-GEOMETRY.md predicted the snap noise blow-up
before lane 2 measured it in splats; AGENT-PERCEPTION.md's event
budgets are the same conservation token bank pointed at perception;
GAUSSIAN-SPLAT-GEOMETRY.md's mass ranking is the weave's load-bearing
component. Next experiments that would change the verdict: real-scene
(gsplat/Mip-NeRF 360) mass+t-minus at equal bytes; latency-capped
weave (age ceiling priced in dB); scene-cut watchdog inside the weave
at equal budget; E₈ lattice VQ on SH (where the bytes actually are).
