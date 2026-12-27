# Tiny Companion Models — CAD companions for big models (2026-12-27)

Casey's direction, 2026-12-27: tiny models designed to be CAD companions for bigger
models — not generating the work, but holding the constraints of the workspace,
checking every move against them, and thinking in t-minus innately, by architecture
rather than by prompting. This note is the design; the prototype is
`SuperInstance/tiny-companion` (toy scale, ProArt 4050) and the paper seed is
papers-programme `papers/11-tiny-companions/PROPOSAL.md`.

## The role, stated plainly

A CAD companion does not draw. It knows the drawing's rules — clearances, tolerances,
the budget of material — and it watches the cursor. The big model proposes; the
companion disposes, but only in the narrow sense a proof-carrying-decision allows:
it never gates by vibe. It refuses **by certificate** (a named constraint, a named
ledger, a computed distance), warns **by countdown** (t-minus to contact at a stated
horizon), or corrects **by snap** (the nearest feasible point, with the correction
distance stated). Everything else passes silently. A companion that talks constantly
is a linter with anxiety; deadband discipline (below) is what makes it a companion.

## State: what the companion holds

Fixed-size, declared, auditable. Four components, all bounded:

1. **Declared constraint set** — per class *c*: a predicate over the workspace state
   and a budget. Classes never compensate across each other (polyformal result:
   per-class ledgers, γ_c + H_c = C_c, no cross-class compensation). A surplus in the
   time class does not buy a violation in the safety class.
2. **Ledger per class** — γ_c (consumed), H_c (headroom), C_c (declared capacity).
   The ledger is the memory; it is also the least-audited component in any
   constraint-native system (DEEPER-WONDER warning), so ledger entries carry their
   own provenance: which proposal consumed, when, and under which certificate.
3. **Distance-to-boundary per constraint** — not binary satisfied/violated but a
   signed margin, in the constraint's own units. This is what makes t-minus
   computable: a margin and a rate give a time.
4. **T-minus estimates per active trajectory** — for each live line of work, the
   estimated steps-to-contact at the current error-accumulation rate (below), plus
   the rate itself, so a warning can say *why* the countdown moved.

State size is constant in the length of the session: the ledger law measured on
Liquid substrates (||x|| bounded where unconstrained state grew 200×) is the
design target — the companion's state must not grow with the conversation, only
with the number of declared classes.

## Consumes: proposals before they commit

The companion sits on the commit path, not the generation path. It consumes the big
model's **proposed actions** — token blocks, tool calls, file writes, allocations —
*before* they take effect, each proposal annotated by the proposer with the class
budgets it expects to consume (the proof-carrying-decision pattern: the proposal
carries its own claim; the companion verifies the claim against the ledger, it does
not re-derive the work). Verification must be orders of magnitude cheaper than
generation — measured reference: certificate verification at 0.16 µs against
generation at milliseconds. If checking costs as much as doing, the design is wrong.

## Emits: four signals, nothing else

- **Allow** — silent by default. Silence is the companion's main output.
- **Refuse-with-certificate** — the proposal would cross a declared boundary.
  Certificate = constraint name, current margin, proposed consumption, the ledger
  line that proves it. Refusals are data (below), not failures.
- **T-minus warning** — at a stated horizon (e.g. contact within 20 steps at the
  current rate), emitted once when the countdown crosses the horizon, not on every
  step inside it (deadband-with-carry: the warning budget is spent like any other).
- **Snap correction** — when a proposal is infeasible but a near neighbour is
  feasible, offer the snapped point and its distance (splat-weave result: snapping
  is a certificate — max error δ/√2, exact — not a quality heuristic).

## T-minus, innately: count error, not motion

The splat-weave ablation is the load-bearing result here: a countdown that counts
*motion* (steps elapsed, tokens emitted) loses; the countdown must count **error
accumulation** — the integral of margin consumption, weighted by how much of it is
irreversible. Concretely, per trajectory:

    rate_c  = d(error_c)/d(step), estimated over a trailing window, per class
    t-minus_c = margin_c / max(rate_c, ε)     (steps to contact, per class)
    t-minus   = min over classes

Three architectural consequences:

1. **The countdown is a state variable, not a prompt.** It is updated by the same
   ledger write that records consumption; the model never has to "remember to
   check". A companion that computes t-minus only when asked is a prompted model
   wearing a companion costume.
2. **Deadband-with-carry on speech.** The companion speaks when t-minus crosses a
   declared horizon, or when rate_c changes sign/magnitude beyond the deadband.
   Inside the deadband it accumulates the carry (measured: deadband-with-carry
   writes on 12.3% of turns at equal fidelity) — warnings stay rare enough to be
   believed.
3. **Aspect rule** (polyformal, Russian tradition): no irreversible action inside
   the deadband. When t-minus is small, the companion's refusal threshold tightens
   for irreversible classes specifically; reversible proposals still pass.

## Substrate mapping: looped, liquid, decision

The three substrates are not competitors for the companion role; they are its three
organs.

| Organ | Substrate | Why | Where it runs |
|---|---|---|---|
| Margin estimation | **Liquid** (fixed-size state, LFM-style) | The ledger law is native: constant state, bounded norm, no KV blow-up. Margin/rate estimation is a continuous signal-tracking job — exactly what evolving-state layers do in 30/40 layers already. | ProArt 4050 — tiny, always-on, latency-critical; 6 GB is plenty and the discipline is the point. |
| Deliberation on hard proposals | **Looped** (Dory-style elastic recurrence) | A hard proposal deserves more loops, an easy one deserves one. Loop count = the companion's own compute deadband: k scales with how close the margin is. Depth distillation maps to season distillation — expensive deliberations teach cheap ones. | Thor — burst deliberation, shared with the big model it shadows. |
| The verdict | **Decision model** (ternary abstain, Snap-shaped) | Allow / refuse / abstain-and-escalate is a ternary decision with probabilities, not a generation. Measured: ternary abstention cut error 0.286 → 0.167 at 0.509 coverage; holonomy disagreement detects what vote margin misses (1.000 vs 0.472). | Either box; the verdict head is small enough for the 4050, escalation goes to Thor. |

Cross-substrate rule (Casey, 2026-12-27): every companion result must be run on
both boxes before it is believed. A result that holds only on the Thor is a Thor
fact; the 4050's small-VRAM discipline exposes state growth the Thor's 122 GB hides.

## Training: the refusal stream is the curriculum

Panel result R1: the refusal stream is a signal, not bookkeeping. The companion
learns a workspace's constraints three ways, in order of trust:

1. **Declared first.** Constraints the workspace declares are compiled in, never
   learned away. Learning may tighten, never loosen, a declared constraint
   (refusal-accreted floors, polyformal Arabic tradition).
2. **Refusal history.** Every refusal — the companion's own and the big model's
   (retries, rephrasings, workaround loops within 72 h, per DEEPER-WONDER) — is a
   labelled example of where the boundary actually is. Workaround loops are the
   richest signal: a refused request rephrased three ways maps the boundary's
   shape better than the original refusal did.
3. **Seizure census.** A random sample of *allowed* proposals gets full inspection
   (Relam lane). Without it, the companion only ever learns from what it caught,
   and its false-accept rate is unmeasured — the UFC problem. The census budget is
   declared like any other class.

Uncertified memory warning, applied to itself: the companion's learned boundary
estimates carry their own e-values and half-lives; past a threshold they may
inform, never trigger (evidential gating). A learned constraint that has never
refused anything is not a constraint (polyformal convergence) — learned boundaries
must be probed, read-only, before they are trusted with refusals.

## Pre-stated claims, with kill numbers

- **C1 (the design claim).** Companion-in-the-loop cuts committed constraint
  violations by ≥80% versus the same big model unshadowed, at equal big-model
  budget, with ≤5% added wall-clock latency. Below 50% violation reduction, the
  companion is overhead, not architecture — kill.
- **C2 (t-minus quality).** Error-counting countdown predicts contact within
  ±25% of true steps-to-contact on ≥70% of trajectories; a motion-counting
  countdown must lose to it by ≥1.5× on the same trajectories or the
  error-not-motion claim is unsupported at companion scale.
- **C3 (speech discipline).** Deadband-with-carry keeps companion emissions
  ≤15% of steps while catching ≥90% of eventual violations before contact.
  Emissions above 30% of steps = the companion is noise — kill the deadband
  parameters, not the idea, once; twice = kill the idea.
- **C4 (state law).** Companion state stays within its declared bound over a
  100k-step session (no growth term in session length). Any unbounded growth
  found is a design defect, not a tuning issue.
- **C5 (substrate split).** The liquid margin estimator on the 4050 must reach
  ≥90% of the Thor looped deliberator's refusal precision on easy proposals, or
  the split is wrong and deliberation belongs on one box.

## Prototype (2026-12-27)

Toy companion shadowing a greedy proposer on the constraint-governor simulation:
per-class ledgers, error-counting t-minus, deadband warnings, refuse-with-
certificate, snap correction. Code + measured results:
`SuperInstance/tiny-companion`. Headline numbers in the paper seed and the repo
README; the design above is what the prototype is a toy *of*, not the reverse.
