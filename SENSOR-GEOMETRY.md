# Sensor Geometry — tilt, range, and time as a dimension

Casey, 2026-12-27 01:06 AKST: *"think about this for drivers in tilt sensors and range finding and every other sort. even using time as a dimension so finding the snap is a matter often of sampling at the right time as much as anything."*

## Thesis

A sensor driver usually asks: *what is the value at time t?* on a fixed clock. The geometry-first driver asks a different question: *when does the trajectory pierce a constraint surface?* Put time on an axis beside value and the signal is a curve in (value, time) space. Fixed-rate sampling slices that curve with vertical lines. **Snap sampling** records where the curve pierces a lattice of horizontal constraint boundaries — level-crossing / send-on-delta sampling (Åström & Bernhardsson 2002; Miskowicz 2006), restated in our vocabulary: the lattice is the constraint, the crossing is the snap, the sample budget is a conserved currency (conservation-core: spend where invariant proximity is high), and the deadband is the hysteresis that keeps noise from chattering across a boundary.

The unasked question in the negative space of ordinary drivers: not "how fast can we sample?" but "which instants carry information?" A crossing instant carries phase, direction, and a bounded-error certificate (|error| ≤ δ/2 + h by construction) in a single event. A fixed-clock sample carries none of those guarantees.

## What was built

**`sensor-geometry` 0.1.0** — https://github.com/SuperInstance/sensor-geometry — MIT, zero dependencies, `#![no_std]`, 34 unit tests + 7 doctests, CI green incl. thumbv7em no_std check. Publish finisher armed against crates.io 429 pacing (registry verification is the finisher's exit condition).

- `orientation` — Pythagorean rational rotors (i128 Gaussian-rational, gcd-reduced, overflow-checked): exact composition of tilt increments, `TiltIntegrator` with reported-error `rebase`. Exactness horizon is finite and stated (54 compositions of the 3-4-5 rotor before overflow, state unchanged on failure).
- `snap` — lattice level-crossing sampler, hysteresis thresholds, exact budget accounting, `distance_to_boundary` + linear `next_sample_hint` (when to wake next, predicted from geometry).
- `deadband` — send-on-delta vs last-sent, exact `>=` semantics, abs/rel/combined.
- `lattice` — 1D and range-gated quantizers (max error step/2); A2/Eisenstein true-nearest quantization for planar returns (max error a/√3, MSE 5a²/36 — the optimal 2D packing doing range-return compression).

## Measured: snap vs fixed at equal sample budget

Simulation, deterministic seeds, 5 seeds, budgets 1/2/5/10 Hz against 100 Hz ground truth (code + full tables in the lane record; `sim.py` regenerates everything).

**Wins (causal reconstruction — what a driver actually feeds a controller):**
- Tilt (boat-like rocking + heel + drift + noise): snap zero-order-hold RMSE ≈ **0.6× fixed**; cell-centre hold ≈ **0.5×** (2 Hz: 0.021 vs 0.045 rad). Max error bounded ~δ/2+h by construction (0.048 vs 0.160 rad) — fixed-rate max error is unbounded between ticks.
- Range (ToF-like, steps/edges + noise + outliers): snap+confirm ZOH RMSE **1.5–5× better** than fixed (1 Hz: 0.054 vs 0.277 m). Edge latency ~14 ms vs fixed 360/235/60/35 ms across budgets. For range finding, the snap *is* the event; fixed-rate discovers it up to a full period late.
- Aliasing: 24.7 Hz tone at 50 Hz budget — snap ZOH 0.120 vs aliased fixed 0.196. Crossing intervals encode phase that the fixed grid destroys. (No beating Nyquist at equal budget; see losses.)

**Losses, honestly:**
- Snap loses **offline linear-interpolation** reconstruction at every budget, both signals: samples cluster at crossings and leave gaps at turning points. Snap is a causal/control win, not an archival win.
- Raw snap is an **outlier magnet**: triggered on ~all 1%-rate outliers (32–57 outlier samples vs fixed's 1–6), budget stolen. One-tick confirmation fixes most of it (+10 ms latency). Range drivers need confirm; tilt drivers mostly don't.
- **Noise chatter**: no hysteresis → σ=δ/15 already triples sample count; h=0.25δ holds to σ≈δ/6; σ≳δ/3 blows budget regardless. Deadband width is a noise-floor statement, not a tuning knob.
- **Bursts**: equal-budget snap put 92/100 samples into a 1 s burst and lost overall (0.051 vs 0.033). Needs a refractory cap — which surrenders the burst. Budget conservation needs a floor *and* a ceiling (γ+H=C with rate limits).
- **Proximity-to-boundary adaptive rate modulation lost to plain fixed** on tilt ZOH at all budgets. Boundary proximity is event information, not reconstruction information. The `next_sample_hint` is for wake scheduling, not accuracy.
- **Energy is hardware-contingent**: equal-n snap ≈ fixed cost with an analog comparator; ~9× worse if "monitoring" means 100 Hz ADC polling. Snap only saves energy when the crossing detection is cheaper than the clock.
- δ was tuned in-sample to hit budget (flatters snap); cross-seed calibration drifted up to −15%.

**Exact orientation, measured:** 10⁶ small rotations — float64 rotor error 2e-12 rad (best accuracy); float32 rotor 6e-4 rad + 0.64% norm drift (renormalization fixes norm, not angle); exact Pythagorean rotor + periodic re-quantization: −1.1e-9 rad, **zero norm drift**, max 122-bit integers. Pure exact composition overflows i128 in 9 steps for a fine triple (13.3 bits/step; 10⁶ exact steps ≈ 13.3 Mbit integers, O(N²)). Exactness buys **determinism and auditability** — bit-identical orientation on every device, forever — not raw accuracy. For a tilt driver feeding a ledger, that trade is often the right one; for a control loop, float64 wins.

## Driver guidance distilled

1. Tilt/inclination: snap-sample the angle lattice with h≈0.25δ; integrate increments exactly if the orientation must be reproducible across devices, float64 if only accuracy matters; never float32 without renormalization.
2. Range: snap + 1-tick confirm; quantize returns on A2 lattice for planar scans; budget with refractory cap.
3. IMU fusion / encoders: deadband send-on-delta vs last-sent (not last-read — drift accumulates against the wrong reference); snap-to-grid only with hysteresis wider than the noise floor.
4. Wake scheduling: `next_sample_hint` from distance-to-boundary ÷ slope — sleep until geometry says something can happen.

## Interconnections

- **Gaussian splat geometry** (sibling lane): same lattice quantization (A2) for splat positions/covariances; same exact rotors for drift-free view updates; conservation-budgeted densification mirrors budget-capped snap sampling. Sensor snap is splat culling in 1D: spend only where the constraint surface is pierced.
- **conservation-core**: sample budget as conserved quantity γ+H=C; refractory cap = floor, heartbeat = ceiling.
- **coboundary-core**: crossing events are δ of the signal chain; snap times are where the coboundary is supported.
- **entropy-codec**: crossing-interval coding; snap stream entropy vs fixed-rate stream entropy is the compression question.
- **pythagorean-exact**: rotor arithmetic shared; overflow horizon measured in both lanes agrees (54 steps 3-4-5).

## Open

- Hardware-in-loop: analog-comparator snap on a real tilt sensor (energy claim is simulation-only).
- Multi-axis snap: lattice in orientation space (which constraint surfaces in SO(3)?) — the 1D results don't automatically lift.
- Optimal δ,h under measured noise spectra rather than in-sample tuning.
- Crossing-time coding gains quantified against entropy-codec.

---
Synergy update 2026-12-27: woven with the other splat lanes in [SPLAT-WEAVE.md](SPLAT-WEAVE.md) — near-additive +2.37 dB at equal bytes/updates, snap certificate breaks under budget, t-minus score needs its sigma^2 factor.
