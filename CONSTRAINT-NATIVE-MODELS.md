# Constraint-Native Models: LiquidAI, Liquid Dynamics, Diffusion, Decision

Casey, 2026-12-27: *"think about how liquid models and diffusion models and
decision models could also be constraint-native"* — clarified: liquid means
**LiquidAI LFM evolving-state models** (they work with quilt and exoj), *and*
liquid dynamics mathematics is its own lane. No training was done; this is
design, simulation, and crates.

The common frame, from [CONSTRAINT-NATIVE-QWEN.md](CONSTRAINT-NATIVE-QWEN.md):
declare the frame before generation — budget `C`, law `γ + H = C`, floor,
deadband, tells — and make violation structurally impossible or counted,
never merely penalised. Each model class below declares a different `H`.
What they share is that the constraint is in the construction, not the loss.

## 1. LiquidAI LFM: the evolving state is the ungoverned part

ExoJ (read first, `SuperInstance/exoj`) is an external non-collapsing hex
field: soft convex deformations, sha256-chained, refusal policy,
`γ̄ + η̄ ≤ 1` conservation, quilt as projection. Quilt Phase A gives
dirty-mark + topological stabilisation (416× on a 1,000-cell chain).

LFM2.5-24B-A2B is already constraint-native internally in 30 of 40 layers:
gated short-conv layers carry constant state (368,640 B); the 10 GQA layers
carry KV at 20,480 B/token (2.68 GB at 128k). Blow-up therefore lives in
(a) GQA KV growth and (b) the *external* evolving state — ExoJ field, quilt
cells, agent memory — which has no law. The ledger is that law:

- frame `{budget C, floor, deadband, snap, decay}`; `γ = ||x||²`, `H = C − γ`
- floor by projection, counted as refusal
- **deadband-with-carry** writes (sub-deadband deltas accumulate, not drop)
- snap-timed checks; decay as ledgered credit
- `take_dirty()` for quilt-style incremental recompute

Simulation (256-dim, 100,000 turns, biased stream): unconstrained additive
state reaches `||x|| = 200.17` — blow-up linear in turns. Ledger: `||x|| =
0.9487`, direction cosine 0.991 preserved. Dropping sub-deadband deltas
collapses cosine to 0.431; **carry** at deadband 0.02 writes on 12.3% of
turns, checks on 5.0%, cosine 0.991 intact. Decay mis-sized saturates the
ledger (98.9% of writes projected at decay 0.9995; 0% at 0.995) — sizing
is a tell, measured not guessed.

Honest deficits: no LFM weights were on the Thor (empty placeholders), so
this is a simulation of LFM-adjacent state evolution, not a live harness;
wiring to live LFM + ExoJ field is unbuilt. A Euclidean-ball budget bounds
mass, not semantics; a saturated ledger preserves direction and destroys
magnitude.

Crate: [`evolving-state-ledger`](https://github.com/SuperInstance/evolving-state-ledger)
— MIT, zero deps, 8 tests incl. 100k-turn invariant, CI green.

## 2. Liquid dynamics: the integrator is half the design

Continuous-time dynamics with arbitrary liquid `τ(x,u)`: declare `γ + H = C`
first, build the field so `dH/dt = 0` — tangent projection `P_x g` on the
sphere budget `H = ||x||²/2`, symmetrised skew `S A S x` (naive `diag(r)Ax`
does not conserve), floored-simplex multiplicative flow. Spend only via a
declared radial channel, ledgered as γ; the tangent/radial split is
pythagorean-exact.

A constrained field with a naive integrator still blows up: constrained
Euler inflates H 429× over 100k steps. Measured drift (n=16, h=0.05, 100k
steps, equal steps): unconstrained max|H−C| 13.9; constrained RK4 0.055;
RK4+projection 7e-15; **Cayley midpoint 2.4e-13 at 200k evals**; implicit
midpoint 7.4e-12 at 1099k evals. Deadband δ=1e-3 on bursty input: 3.0×
fewer evals at 1.9× error.

Honest losses: snap-by-quantum is 10× worse than deadband at equal evals
(shipped only for boundary-landing); projected RK4 beats Cayley ~1000× on
endpoint error — Cayley's case is unmasked drift accounting at half the
evals. Projection changes equilibria (g radial, not g=0); whether a
constrained LTC can *learn* as well is untested.

Crate: [`invariant-flow`](https://github.com/SuperInstance/invariant-flow)
— MIT, zero deps, 8 tests incl. 100k-step norm preservation.

## 3. Diffusion: project the estimate, never the iterate

Frame before sampling: budget `C`, law `Σx = C`, floors `fᵢ`, deadband,
tells. Refusal-by-construction: `Σf > C`, negative, or non-finite frames
return a typed `Refusal` naming the field — no sample attempted (5/5
adversarial frames refused). Exact sort-based Euclidean projection onto the
floored simplex, O(d log d). Tangent noise (ε mean-removed) makes
`Σxₜ = αₜC` exact at every noise level. Sheaf link: `L = δᵀδ` heat flow
conserves mass exactly; projection restores mass/floors once noise enters.

Measured (exact-score DDIM, 50 steps, d=8, n=4000 paired): unconstrained
violation 100%, mean |Σ−C| 0.0443. Projected/tangent: violation **0**,
|Σ−C| ~6e-17, energy distance 0.00183 vs 0.00146 (slight projection bias),
mean error slightly *better* than unconstrained. Tangent law-error en route
1.6e-16 vs 1.43 final-only — trajectory law at identical endpoint quality.
Sheaf: noisy unprojected mass drift 2.17; noisy+projected 0.

Honest losses: projecting the noisy *iterate* each step is catastrophic
(diversity std ratio 0.007) — included in the crate labelled do-not-use.
Per-step x̂₀ projection ≈ final-only. Projection ≠ conditioning: when the
mode sits on the floor, projected samples are feasible but wrong-mixture
(mean-err 0.124). Deadband stopping is a poor trade (13.4% steps saved at
3.7× energy distance) and must be armed (α≥0.6) or it fires on the
shrinkage plateau.

Crate: [`constraint-diffusion`](https://github.com/SuperInstance/constraint-diffusion)
— MIT, std-only, 11 tests, textbook README with measured tables.

## 4. Decision: advisor, never the gate

JEV/Jacquard framing holds throughout: decisions are advisor readings,
approval enqueues and never stalls a lane. Constraint-native form:
decisions as budget allocation under law/floor, feasible by construction —
`Allocation` is only constructible via capped water-filling or KKT clamp;
infeasible laws are rejected when the `BudgetSpec` is built, not penalised
after. Snap timing: deadband deferral, snap on boundary crossing or
deadline, reason recorded. Honest uncertainty: winner-not-identified is
reported as an identified *set*, not a point answer. Proof-carrying: an
independent O(n) certificate checker (0.16 µs at n=8) verifies
feasibility/accounting — explicitly not optimality or interval honesty.

Simulation (4,000 rounds, drifting values + shocks): constrained policies
violation **0.000** at regret 0.88–1.00 vs feasible oracle; unconstrained
spend-100 gains payoff only by violating (rate 1.000, magnitude 30.98).
The law costs ~6% payoff. Snap deadband's worst-regret across regimes
0.075 vs immediate 0.154, fixed-5 0.172.

Honest losses: penalty λ=1.0 nearly matches feasibility with slightly
better regret — construction wins on guarantee, not always on score.
Deadband loses to tuned fixed delay when delay cost is known. Payoff bounds
are conservative to near-uselessness at high noise (136% relative width,
99.7% coverage at nominal 90%). Prior art exists for proof-carrying
decision kernels; differentiation is budget-typed feasibility + snap +
partial identification + advisor-only.

Crate: `proof-carrying-decision` — MIT, zero deps, 7 tests + doctest,
staged on ProArt; GitHub repo created, push/publish awaiting Casey's yes
after an execution-risk notice on that clone.

## The pattern

Four model classes, one move: **declare the budget, build the feasible set
into the construction, count every refusal, and let deadband/snap decide
when to act.** LiquidAI's internal state already does this in 30/40 layers;
the work is governing everything around it — external state, integration,
sampling, deciding. Certificates and honesty are the empty cells; these
crates are picks and shovels for them.
