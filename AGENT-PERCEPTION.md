# Agent perception — when is a dimension

Casey, 2026-12-27 01:08 AKST: *"think about what this means for the
agents pov when it comes to perception checks and understanding that
when is important."*

This note formalizes that. It is the agent-side twin of the sensor
geometry work (tilt/range drivers, snap sampling): a sensor and an agent
have the same problem. Both sample a changing world through a POV, both
pay for samples, and both can be confidently wrong in the gap between
samples. The difference is that the agent also *acts* on the sample —
so its sampling errors become world errors.

## 1. A perception check is a sample, and samples alias

An agent does not perceive the world; it perceives the world *at ticks*.
Between checks, the world is free to cross boundaries — regime flips,
budget exhaustions, a file changing under a plan, a tunnel dropping, a
queue draining. Everything the agent believes is a held sample, and
every action is taken on the held sample, not on the world.

Fixed-interval checking is sampling theory's naive case: it aliases.
A crossing just after a check is invisible for a full interval; a
crossing just before a check looks instantaneous. The agent's POV has a
Nyquist problem and doesn't know it. Worse, most fixed checks land in
the deadband — budget spent confirming the world is still itself —
while the one check that mattered was scheduled by the clock, not by
the crossing.

**The snap:** sample when the world crosses a boundary that matters,
not when the clock ticks. Finding the snap is a matter of sampling at
the right time as much as anything — for a tilt sensor, a range finder,
or an agent deciding whether its picture of the fleet is still true.

## 2. The four mechanics

### 2.1 Perception budget (conservation)

Checks cost: tokens, time, attention, API quota, the human's patience.
The budget is conserved — `spent + remaining = total` — and a check
that cannot be afforded is refused, not wished. This is
conservation-core's law (γ + H = C) pointed at attention: every check
is γ spent against the floor of what must remain for the checks that
will matter later. An agent that checks everything checks nothing
well; an agent with a budget must decide what a check is *for*.

### 2.2 Deadband (don't re-check inside tolerance)

Inside the deadband, no distinction is made: the hint moved, but not
enough to change any decision. Re-checking there buys zero information
at full price. The deadband is where fixed-interval agents burn their
budget. Naming the deadband — *this much change does not change what I
do* — is a perception decision most agents never make explicitly.

### 2.3 Tells (boundary-crossing triggers)

A tell is a cheap observable watched continuously whose crossing
triggers the expensive full check: a streamer's flutter, a file's
mtime, a queue depth, a heartbeat stopping, a price crossing a line.
The tell is not perception; it is the *timing* of perception. Its
quality is its correlation with the boundary that matters, and that
quality is measurable (reliability, false-alarm rate) — see §4.

### 2.4 Staleness bound (refusal to act on old perception)

Every held sample has an age. Past a stated bound, the sample is stale
and acting on it is refused until re-checked — or the agent falls back
to actions that do not depend on the stale perception. This is the
honest-uncertainty stance (by-bearing / which-way) applied to time:
*what cannot be known from this POV, at this age, is named, and the
bounded alternative is stated.* Confidence that does not decay with
sample age is a bug, however fluent it sounds.

### 2.5 Ledger (the geometry of when)

Record checks with timestamps and reasons. The ledger's gaps are the
windows where the world could have crossed unseen; its snaps are where
tells caught crossings. Auditing an agent's mistakes without its
perception ledger is auditing conclusions without premises. `max_gap`
— the longest unseen window — is a one-number summary of how blind the
agent was willing to be.

## 3. The decision law

At each tick, in order:

1. **No perception** → check. There is nothing to act on.
2. **Tell fired** → check now. The snap overrides politeness
   (minimum interval); it does not override the budget.
3. **Staleness deadline** → check, or refuse to act.
4. **Hint exited deadband** → check, subject to anti-thrash interval.
5. **Otherwise** → skip, and *name the tick* at which the decision
   could change. "I'll re-check at T, or sooner if the tell fires" is a
   perception plan. Silence is not.

Rule 5 is the behavioral core for a constraint-native agent: every
skip carries its own expiry. An agent that cannot say when it will look
again does not know when its picture stops being true.

## 4. Measured (agent-perception proving ground)

Simulated regime-flipping world, mean flip gap 2,000 ticks, horizon
100,000, 50 flips, equal budget cap (200 checks). Stale-action rate =
fraction of ticks acting on the wrong regime. Identical on ProArt
x86_64 and Thor aarch64, checksum `10611031888`:

| policy | checks | stale rate |
|---|---:|---:|
| fixed every 500 | 200 | 0.1061 |
| snap, reliable tell, deadline 5000 | 55 | 0.0000 |
| snap, tell rel 0.8, deadline 5000 | 46 | 0.1570 |
| snap, tell rel 0.8, deadline 1000 | 121 | 0.0596 |
| snap, rel 0.8 + false alarms, d 1000 | 188 | 0.0553 |
| snap, rel 0.5 + false alarms, d 1000 | 183 | 0.0848 |
| no tell, deadline 1000 | 100 | 0.2009 |

Three lessons, all of which generalize past the simulation:

- **A reliable tell is worth ~4× the budget.** 55 well-timed checks
  beat 200 clock-timed ones outright.
- **A lazy deadline is worse than no snap at all.** Missed tells plus a
  deadline longer than the world's flip timescale (0.1570) loses to
  dumb fixed-interval (0.1061). The deadline is a bet on how fast the
  world changes; an unstated bet is still a bet.
- **Without a tell there is no snap.** Deadline-only checking is
  fixed-interval with extra steps. The mechanism is the boundary
  observable; everything else is bookkeeping around it.

## 5. What this means for agent POV, concretely

- **Every belief carries a timestamp and an expiry.** "The queue is
  draining" is incomplete; "the queue was draining at T, stale after
  T+d, re-check on tell X" is a perception.
- **Checking is spending.** An agent that re-reads state inside its
  deadband is burning the budget it will need at the crossing. The
  conservation question — *what does this check buy that the held
  sample doesn't already say?* — precedes the check.
- **Stale action is the default failure mode of fluent agents.** The
  world crossed; the sample didn't; the action was well-formed and
  wrong. Refusal-to-act-on-stale, with a bounded alternative, is a
  capability, not a limitation.
- **When is a dimension of the geometry, not metadata.** Two agents
  with identical sensors and different sampling times inhabit different
  worlds. Coordinating agents must coordinate *when* they look, or
  their ledgers will disagree about what was ever true.
- **The negative space is the gap.** Each check asks *what is the
  state?* The unasked question — *when is the state worth asking
  about?* — is approximated by the shadows of all the checks that
  landed in the deadband and all the crossings nobody sampled. The
  higher-structure equation is the scheduler: budget, deadband, tell,
  deadline, one law.

## 6. Trained behavior (constraint-native Qwen)

Perception timing belongs in the constraint frame, not in vibes. The
frame gains a `[PERCEPTION]` line: last checked at, staleness bound,
tell being watched, next check at-or-on. Traces in the `perception`
family of constraint-traces train exactly this: state when you will
re-check and why; refuse to act on perception past its bound; spend
checks at snaps, not inside deadbands. See CONSTRAINT-NATIVE-QWEN.md §14.

## 7. Built

- **`agent-perception` 0.1.0** (crates.io, MIT, zero deps, `no_std`
  core): `PerceptionBudget`, `Deadband`, `Tell`, `StalenessBound`,
  `Scheduler`, `Ledger<N>`. Proving ground in-repo, numbers above.
- **`perception` trace family** in constraint-traces: verified
  perception-timing traces, same re-verification bar as the other
  families.

## Deficits, named

- One scalar value per scheduler; multi-dimensional POV composes by
  running schedulers per dimension under shared budget discipline —
  the composition law is stated, not yet mechanized.
- Tell quality (reliability/false-alarm) is measured in simulation,
  not yet estimated online by the crate. An adaptive deadline — bet
  updated from observed flip rate — is the obvious next mechanism.
- The simulation's world flips regimes; real worlds drift, trend, and
  lie. The mechanics transfer; the exact numbers do not.

---
Synergy update 2026-12-27: woven with the other splat lanes in [SPLAT-WEAVE.md](SPLAT-WEAVE.md) — near-additive +2.37 dB at equal bytes/updates, snap certificate breaks under budget, t-minus score needs its sigma^2 factor.
