# Estimation prior art — scout for the fleet estimation practice (2026-12-27)

Casey's direction, 2026-12-27 16:16 AKST: scouts out on our own prior art and on
what others have done, in the area of estimating other agents' workloads —
task size / duration / difficulty, check-in timing, calibration improvement,
crew sizing and sequencing. "We don't need to reinvent the wheel." This note is
the scout report feeding the estimation protocol (sibling lane). Two
inventories, then the borrow-list.

Fleet specifics kept in view throughout Part B: our workers are LLM agents.
Their durations are heavy-tailed, their stalls are silent (a wedged seat looks
exactly like a working one), and verification is part of the task, not an
afterthought — an estimate that excludes verification estimates a different job.

---

## Part A — Ours: what the estate already has

### A1. Tiny-companion t-minus: margin ÷ error-accumulation rate (paper 11)

The countdown formula, already designed and measured at toy scale
(`NOTES/2026-12-27-tiny-companion-models.md`, `papers/11-tiny-companions/`):

    rate_c    = d(error_c)/d(step), per class, trailing window
    t-minus_c = margin_c / max(rate_c, ε)
    t-minus   = min over classes

The load-bearing finding: a countdown must count **error accumulation**, not
motion. Prototype (SuperInstance/tiny-companion, 3,000-step sim): error-counting
t-minus median relative error **0.11**, 100% of trajectories within ±25% of true
steps-to-contact; motion-counting control 0.39, 0% within ±25%. Claim C2 was
pre-stated with a kill number (motion-counting must lose by ≥1.5×; it lost by
~3.5×). Companion speech uses deadband-with-carry: warn on horizon crossings
only (measured elsewhere in the programme: deadband-with-carry writes on 12.3%
of turns at equal fidelity).

**What it gives the estimation practice:** the check-in clock. Remaining margin
÷ observed consumption rate, per task class, revised as the lane reports — an
estimate that updates itself, not a guess made once at dispatch. And the speech
rule transfers directly: check in on horizon crossings, not on a fixed beat.

### A2. Splat-weave t-minus: countdowns die at regime changes (paper 03)

Same formula in the weave pipeline (error-weighted t-minus, +3.17 dB on bursty
scenes at R=80). The honest negative is the valuable part: after a scene cut
the t-minus lane lost **−3.62 dB** to a fixed clock. A countdown calibrated on
one regime is wrong in the next, in the direction of confidence.

**What it gives:** every duration estimate needs a regime-change clause —
when the task's character changes mid-flight (new blocker class, different
substrate), the estimate is void and re-issued, not stretched.

### A3. Snap-on-time + agent-perception: when-to-check is already a crate (paper 02)

`agent-perception` (published 0.1.0) is a scheduler whose whole job is the
check-in decision: a conserved perception budget (spent + remaining = total,
always), deadbands, cheap **tells** watched for boundary crossings, a
staleness bound past which perception may not be acted on, and a decision type
that includes `Skip { reason, next_check_at }` — **a computed next check-in
time, returned as data**. Measured: a reliable tell gave 0 stale decisions in
55 checks vs 10,611 stale in 200 for fixed-interval checking; level-triggered
tells survive 30% misses, edge tells don't. Paper 02 generalises it at equal
budget across sensing/checking/rendering and cites the real prior art honestly:
event-triggered control (Åström & Bernhardsson), send-on-delta sampling,
CUSUM change detection, and anytime algorithms (Dean & Boddy 1988) — noting
anytime is the dual: it fixes *when you must stop*; snap chooses *when to
start*.

**What it gives:** the check-in scheduler doesn't need inventing. It needs
aiming at lane supervision: tells = cheap lane observables (file mtimes,
process state, token burn), staleness bound = the longest a lane may go
unobserved before we assume stall, budget = coordinator attention, conserved.

### A4. plato-timing / TensorClock: a t-minus API already shipped

`plato-timing` 0.2.1 (crates.io, published 2026-12-27): a beat clock for PLATO
room agent coordination. TensorClock counts beats, moves tempo toward a target
per energy level, marks downbeats — and exposes `schedule_tminus(beats,
downbeat)`: **schedule an event N beats before a downbeat**. Four speaking
cadences say when an agent talks and for how long. Research-grade, honestly
labelled, not independently audited; it does not synchronise machines.

**What it gives:** a shared-clock substrate with a literal t-minus scheduling
primitive and cadence discipline (who reports, when, how long) — the meeting
rhythm of a multi-crew operation, in a crate we already publish. Unmeasured
as an estimation tool; the API shape is the asset.

### A5. Anytime-valid fleet monitoring: the licence to peek (paper 05)

The e-process monitor holds a family false-alarm budget under **arbitrary
peeking**: measured fleet false-alarm 0.035 under continuous peeking vs 0.934
for a naive peeked test at the same α. It also forces three budgets to be
declared up front: false-alarm α, detection delay, and how long a fault may
run.

**What it gives:** the statistical licence for frequent check-ins. Checking
often is only ruinous if your inference punishes peeking; ours doesn't. And
the three-budget declaration is a template: every supervised lane should
declare its false-alarm budget (how often may we cry stall wrongly), its
detection delay (how long a real stall may run unseen), and its fault bound.

### A6. Seeded logic: allocation as a learnable skill (paper 10)

Seed = point in geometric constraint space; seed choice IS the policy. The
learned picker beat random/grid at equal budget (B=12) by ~25–30% (closer to
target) by seasons 4–6 in the geometry world, with **no trend in the
hash-scrambled control** (continuity r = 0.706 vs 0.024). The panel's warning
stands in the record: renamed HPO unless certificates come from coordinates
alone and seeds refuse on uncertified inputs.

**What it gives:** crew assignment ("which seat gets which task") framed as a
skill that improves with seasons of scored outcomes — provided the task space
has real geometry (task-class features that actually predict duration) and a
scrambled control keeps us honest about whether it does.

### A7. The download governor: a predicted-vs-actual ledger, already running

`~/workspace/thor-download-governor/governor.sh` + the capped-pipe skill.
Doctrine (Casey, 2026-10-24): every attempt is written to a **waste ledger**
(job, attempt, bytes at start, bytes at end, bytes kept, result); a job gets
**MAX_ATTEMPTS = 3 per day**, then the queue STOP
...[truncated 13571 chars]