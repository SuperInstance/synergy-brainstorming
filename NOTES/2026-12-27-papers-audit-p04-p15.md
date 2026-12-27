# Papers audit crew 2 — P04, P15, P56–60, P43/P44 (2026-12-27)

External-critique pass over `SuperInstance/SuperInstance-papers` (read-only;
no code from that repo was executed). Deficits first. Every number below was
re-derived independently; corrected arithmetic is given so fixes can be
applied to the papers repo later (gated — nothing pushed there).

## Verdict table

| Paper | Claim | Verdict |
|---|---|---|
| P04 | Exact arithmetic for Pythagorean angles | **SURVIVES, narrowly** — true of the rational representation; **false of the shipped f32 implementations**; bounded in fixed width (54 steps of 3-4-5 in i128) |
| P04 Thm 2.1 | Basis tensors Frobenius-orthogonal | **REFUTED** (paper's own text derives the contradiction; abstract/README still claim it) |
| P15 T1 | ≥1000× neuromorphic energy efficiency, proven | **REFUTED as stated/proven** — double-counting, inverted sparsity, arithmetic slips; defensible ratio from the paper's own components is ~6–183× depending on baseline, not a theorem |
| P57 Thm 2(c) | δ leads σ (early warning) | **REFUTED** — sign inversion; causal low-pass lags, cannot lead |
| P59 Def 1 | Molt function m(t) satisfies M1–M4 + phase bands | **REFUTED** — m(0)=0.200≠0.3, m(dip)=0.145≠0.2, GREEN band wrong by 1.28τ |
| P60 Thm 3 | Novelty 1.8×, usability 0.6× | **REFUTED** — bits/nats mixed; corrected novelty ratio 0.878×, usability ratio 13.5× (both directions flip) |
| P43/P44 | (task said molecular/quantum; in-repo P43=LLM distillation, P44=fog-of-war; molecular≈P45 cellular, quantum=P40) | **UNFALSIFIABLE-AS-STATED** for the headline multipliers (no defined baseline/metric/dataset); P40 at least lists falsification criteria, all unchecked |

---

## P04 Pythagorean Geometric Tensors

**Exact claim** (abstract, Thm 7.1): rational cos/sin (4/5, 3/5) "enables
exact arithmetic throughout geometric computations"; validation claims
0.0 accumulated error over 10⁶ rotations vs 2.3×10⁻⁹ traditional.

**Built to test it:** crate **`pythagorean-exact`** (MIT, no deps) — i128
Gaussian-rational rotors `(re+im·i)/den`, checked overflow, exact
nearest-slope snap, no float anywhere in the exact path (one-way `to_f64`
for display only). 7/7 tests pass on ProArt.

**Measured** (`cargo run --release --example drift`, ProArt):

| chain k (3-4-5 rotations) | exact i128 | f32 \|z\|−1 / ang err | f64 \|z\|−1 / ang err |
|---|---|---|---|
| 54 | **0 exactly** (den=5⁵⁴, 126 bits) | +1.30e-6 / +3.89e-7 rad | +1.33e-15 / −3.55e-15 |
| 1,000 | overflow → `None` | +2.68e-5 / +1.12e-5 | +2.42e-14 / −8.66e-14 |
| 100,000 | — | +2.53e-3 / +1.11e-3 | +2.35e-12 / −5.03e-12 |
| 10,000,000 | — | **+2.66e-1 / +1.09e-1 rad** | +2.35e-10 / −5.61e-10 |

Cost: exact compose ≈ **161 ns/op** (incl. gcd reduction) vs f64 ≈ 1.4 ns/op
— exactness costs ~100× per op at i128 width, before big-int growth.

**Findings:**
1. **f32 criticism CONFIRMED.** Ch. 4's WebGPU shader (`theta/cos/sin: f32`),
   `Float32Array` snap tables, C++ `float`, Python `theta: float = arctan`
   are ordinary float approximations. The theorem cannot be claimed for
   them; at 10⁷ compositions the f32 rotor is 27% off unit magnitude.
   Only the `ExactSnapOperator` sketch is integer-based — and its metric
   is wrong (next point).
2. **Exactness is bounded, not O(1).** `(4+3i)^k/5^k` is in lowest terms
   (components coprime), so bit-length grows log₂5 ≈ 2.32 bits/step.
   i128 holds **exactly 54** compositions of 3-4-5; the 55th overflows.
   Unbounded exact chains need big integers at O(k²) total bit-cost.
   "O(1) tensor contractions" and "0.0 error over 10⁶ rotations" cannot
   both hold in any fixed width.
3. **Snap metric bug.** Minimising unnormalised `|p·b − q·a|` biases to
   small `b`; it is not nearest-slope/angle (slope 1.0: 20/21 and 3/4 tie
   at |·|=1, true distances 0.048 vs 0.25). Correct: compare
   `|p·b − q·a|/b` by cross-multiplication — implemented in the crate.
4. **Thm 2.1 false, still advertised.** ⟨T,T′⟩_F = 2(bb′+aa′)/(cc′) > 0 for
   positive legs (3-4-5 vs 5-12-13: 126/65 ≈ 1.938). Ch. 3 derives this
   and "revises" to rational independence of angles — also false:
   atan(3/4) doubled is atan(24/7) (7-24-25), ratio exactly 2.
   Abstract/README still say "proven orthogonality (Theorem 2.1)".
5. **Thm 8.1 false formula.** tan(θ/3) ≠ a/(2b+c): for 3-4-5,
   tan(θ/3)=0.21785, a/(2b+c)=3/13=0.23077. (a/(b+c) is tan(θ/2).)
6. **Thm 4.3 overclaims.** Rational centres/radii give y=√(rational),
   generally irrational; "for Pythagorean configurations guaranteed" is
   circular without a definition.
7. **Strawman baselines.** Perpendicular construction is O(1) traditionally
   (swap+negate), not O(n³); "1000× speedup" compares against a method
   nobody uses. Snap density (Lemma 1.1) is true but the proof skips the
   step that triple slopes are dense (fixable via t=n/m, slope=(1−t²)/2t).

**Verdict:** publishable core = "rational rotors compose exactly, with
linearly growing bit-length; here is the measured cost and the fixed-width
bound." That is what the crate ships.

## P15 Neuromorphic circuits — 1000× bound

**Claim** (T1): E_digital/E_neuro ≥ 1000 for equivalent computation.

**Arithmetic slips:** README proof: (1000/0.001)·0.05·32 = **1,600,000**, not
1,600. Ch. 3: 85·32·10·2·2 = **108,800**, not 10,880 (then ×0.1 haircut
gives their 1,088). Abstract vs ch. 3 component energies disagree by
100× (spike 0.001 pJ vs 0.1 pJ; op energy 1 nJ vs MAC 205 pJ).

**Structural errors:**
1. **Double/triple counting.** The 205 pJ digital MAC already includes
   200 pJ of SRAM read+write (97.6%). Multiplying afterwards by
   "communication 32×" and "memory locality 10×" counts the same memory
   energy again. "Precision 2×" and "clock 2×" are asserted multipliers
   with no model; a 90% haircut on an asserted product is not a bound.
2. **Sparsity inverted.** E_eff = E_op/s penalises sparsity; and Cor. 1.1
   (ratio ∝ 1/s) contradicts the formula used (ratio ∝ s). For
   *equivalent* computation sparsity cancels — sparse digital also skips
   zeros. Sparsity is a workload property, not a hardware theorem.
3. **Non-equivalent ops.** 1 spike (1 bit) ≠ 1 FP32 MAC. Rate/temporal
   coding needs many timesteps per value; latency is admitted 10× worse
   and static/leakage energy over that time is omitted. Weight fetch per
   spike is omitted from the 0.12 pJ (abstract itself prices local SRAM
   read at 1 pJ).
4. **Strawman baseline + mixed nodes.** 100 pJ SRAM read *and* write per
   MAC assumes no register reuse; 45 nm digital vs subthreshold neuro
   compares different processes/voltages. A "≥" theorem cannot rest on
   "≈ typical values".

**Re-derived from the paper's own components (equivalent-op basis):**

| Baseline | Ratio |
|---|---|
| Paper's 205 pJ vs 0.12 pJ, no double-count | 1,708× |
| + weight read 1 pJ on neuro side (205 / 1.12) | **183×** |
| Compute-only both sides (4.6 / 0.12) | 38× |
| Digital with local operands (6.6 / 1.12) | **5.9×** |
| Dense-digital vs sparse-neuro, s=0.05 (non-equivalent) | 34,167× |

**Verdict: REFUTED as a proven ≥1000× bound.** 1000× is reachable only by
stacking a memory-bound dense baseline against a sparse, weight-fetch-free
neuro accounting. Honest claim: order 10¹–10²× energy/op advantage in
sparse event-driven workloads vs naive FP32, workload-dependent, to be
measured on named hardware — not a theorem.

## Papers 56–60 — three named errors, verified + corrected

### 1. Phase-lag sign inversion — P57 Thm 2(c), Cor. 2.1
H(ω)=μγ*/(iω+λ_sys) has phase −arctan(ω/λ) — that is a **lag**: δ(t)
responds *after* σ(t). The paper reads the negative sign as "δ leads σ"
and claims advance warning τ\*=arctan(ω/λ)/ω. Corrected: group delay
**+arctan(ω/λ_sys)/ω**; cross-correlation R_δσ(τ)=E[δ(t+τ)σ(t)] peaks at
τ>0. A causal LTI system cannot warn of "impending" shifts (Thm 2(b)
precursors likewise impossible as stated). δ is a lagging indicator.
*Adjacent:* Thm 1(a) limit is finite — denominator δ₀+ε(σ), ε>0 fixed σ,
so E[T]→1/(ακ·ε(σ)) ≠ ∞. Thm 3's stated δ\*→1 as λ→∞, not 1/4;
correct minimiser δ\*=min(1/4, max(0, √(λK(1+ε))−ε)) (e.g. λK=0.1,
ε=0.01: stated 0.233, correct capped 0.25; λK=1: stated 0.495 — already
above the paper's own 1/4 maximum).

### 2. Function contradicting its axioms — P59 Def. 1 molt function
m(t)=1−0.8e^(−t/τ)−0.2·exp(−(t−0.2τ)²/(2·0.05²τ²)):
- M1: m(0)=**0.1999**, claimed ≈0.3. ✗
- M2: m(0.2τ)=**0.1450** (true min 0.1423 at 0.192τ), claimed ≈0.2. ✗
- §3.2 bands: m(0.1τ)=0.249 (YELLOW claimed ≥0.3 from 0.1τ; actual
  crossing 0.265τ); m(0.8τ)=**0.641** (GREEN claimed ≥0.9 after 0.8τ;
  actual crossing **2.079τ** — the paper's own Lemma 1 says T_<0.9≈2.08τ,
  contradicting §3.2). ✗
- Thm 1 numbers: T_<0.5=0.470τ, T_<0.4=0.313τ (exact, dip included),
  T_<0.65=0.827τ. Claimed CTF 0.73 and 0.41 are neither these nor
  derivable by the stated "+0.1τ dip correction" (dip lies inside the
  window; 0.470+0.1=0.57≠0.73).
- Thm 2: statement Δδ=(1−m)γ+(1−m)²η gives peak 0.64γ+0.64η at m=0.2,
  printed as 0.64γ+0.04η; proof derives (1−m)γ+(1−m²)η = **0.8γ+0.96η**.
  Three different answers; also δ_peak then exceeds P01's δ≤1/4 bound —
  definitions collide.
Fix options: renormalise coefficients to meet M1/M2 (e.g. solve for
amplitudes with m(0)=0.3, m(0.2τ)=0.2), and move GREEN to t>2.08τ or
rescale τ. M3/M4 do hold.

### 3. Mixed entropy units — P60 Thm 3
Binary entropy peaks at Δ=0.5 and *decreases* after — so under the paper's
own model H_dream < H_wake, contradicting Thm 1's monotonicity claim too.
Printed H̄_wake=0.671 (≈nats), H̄_dream=0.856 (≈bits): units mixed.
Corrected (uniform Δ over each zone):

| | bits | nats |
|---|---|---|
| H̄ wake [0.4,0.6] | 0.9903 | 0.6865 |
| H̄ dream [0.6,0.8] | 0.8697 | 0.6029 |
| novelty ratio | **0.878×** (claimed 1.8×) | 0.878× |
| I= H_max−H ratio dream/wake | **13.49×** (claimed 0.6×) | 13.49× |

Temperature patch also mis-multiplies: 1.28·1.42/1.12=1.62≠1.8 (and with
λ=0.3, T_wake≡1: factor is 1.42/1.30, giving ≈1.39 even on mixed units).
*Adjacent:* Thm 2 condition is β<4α, not β>α/2 (proof derives this and
keeps the wrong statement); Δ\*=2/3 is put in by hand via α=1,β=2.
Thm 4: B(f) is linear in f, so B″=0 (not −2(δ+γ)) and the optimum is a
boundary f∈{0,1}; f\*=δ/(δ+γ_stable) is not derived. P56 likewise states
the crystallization ODE with (1+βT) in §1.3 and 1/(1+βT) in Thm 1 —
opposite temperature dependence; P58's "commutative monoid" combination
is randomised + renormalised, so identity/associativity are never shown.

## P43/P44 (+P45/P40) — falsifiability

Numbering drift flagged: task's "molecular agents, quantum" do not match
in-repo P43 (LLM distillation into geometric determinants) / P44
(asymmetric understanding / fog-of-war); nearest are P45 (cellular agents)
and P40 (quantum superposition). All four: headline multipliers
(10–100× efficiency, 100× blast-radius, 10,000 agents/99.9%/1.3B decisions,
>50% ambiguity) come with **no named baseline system, dataset, metric
definition, or raw data** — P44's 100× is just n/k arithmetic restated as
a security result; P43's accuracy table has no tasks or n. Verdict:
**UNFALSIFIABLE-AS-STATED** (P40 is the exception in form — explicit
falsification criteria exist, every box unchecked, zero results).
Minimum fix per claim: baseline + dataset + metric + n + raw artefact.

## Synergy note

- The salvageable pattern across all four audits is the same: **a true
  kernel wrapped in an unbounded multiplier**. Rational rotors really are
  exact (bounded); event-driven ops really are cheaper (10¹–10²×, not
  proven 1000×); δ really does track shift (lagging, not leading);
  capability dips really do break static-capability coordination (with
  corrected m(t) bands). Stripping the multiplier and publishing the
  bounded, measured version — as `pythagorean-exact` does for P04 — turns
  each from critique-bait into a citable artefact.
- Cross-paper constants (δ≤1/4, zones [0.4,0.6]/[0.6,0.8], τ_molt) are
  load-bearing in P56–60 but defined inconsistently between papers;
  a single shared definitions file with units (bits vs nats!) would have
  caught errors 1–3 mechanically. Recommend a `papers/DEFINITIONS.md`
  + a numeric lint (evaluate every displayed equation at its stated
  parameters) before any of 56–60 is cited downstream.
- Fixes are **flagged, not pushed** to SuperInstance-papers (gated).
  Corrected arithmetic above is ready to apply verbatim.
