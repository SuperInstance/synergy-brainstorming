# Estimation Protocol — T-Minus Thinking for Fleet Dispatches

*Casey, 2026-12-27 16:16 AKST: "The task should be estimated — how big, how long, how hard — and the guessed check-in time should be as close to the actual time as possible. Treat learning how to do this better as a first-class skill. The ability to estimate what another agent's workload is going to be is the art of a general contractor with multiple crews."*

Status: ADOPTED 2026-12-27. Applies to every subagent dispatch, lane brief, and crew assignment from this date. The ledger is `NOTES/2026-12-27-estimation-ledger.md` in this repo.

---

## 1. The dispatch header — no dispatch without an estimate

Every dispatch carries four fields, written by the dispatcher before the work starts:

| Field | What it is |
|---|---|
| **SIZE** | One of S / M / L / XL (see §2). A claim about total work, not elapsed time. |
| **PREDICTED DURATION** | Wall-clock minutes from dispatch to delivered report, at the fleet's current load. |
| **CHECK-IN AT** | An absolute local time (AKST) when the coordinator will next hear from this lane — its progress report or its completion, whichever comes first. |
| **DRIVER** | One line naming what dominates the uncertainty. "Pipe-bound: 2.7 GB at observed 0.2–0.5 MB/s" is a driver. "Might be complicated" is not. |

A dispatch missing any field is malformed. The driver is the most important field: it tells the coordinator *what evidence would change the estimate*, which is what makes revision (§3) possible instead of guesswork.

## 2. Size classes

Calibrated against the 2026-12-27 baseline (see ledger): the fleet's real work today clustered into four bands.

- **S — a scan, a check, a single read-and-report.** One box, one question, answer derivable in minutes. Today's instances: USB rescans (1–9 min), doc pushes (~2 min), adb installs (~4 min). Predict 2–10 min.
- **M — a bounded build/fix/verify with a known shape.** One box or one repo, procedure mostly known, surprises possible. Today's instances: password override (~7 min), paper-12 proposal (~2 min — undersized, see ledger lesson), S3 actualisation (~26 min). Predict 10–40 min.
- **L — a multi-part job or a cross-box job.** Several deliverables, or a route that crosses the slow pipe / a flaky hub. Today's instances: Orin cross-substrate run (~92 min), S3-on-ProArt detection (~82 min, hub-flakiness dominated), Uno Q #2 bring-up (~79 min — a *negative* result; absence takes as long to prove as presence). Predict 40–120 min.
- **XL — a programme, not a task.** Open-ended queue, multi-hour downloads, anything whose completion is "when the queue drains." Today's instances: ProArt lab lane (~5 h 26 m, pipe-dominated), Uno Q unblock + queue crate (~2 h). Predict in hours, and the check-in cadence matters more than the duration guess.

Size is about *work*; duration is about *work under today's contention*. The same M job is 10 min on an idle box and 40 min behind three other lanes on a saturated pipe. The driver field is where that difference gets said out loud.

## 3. T-minus revision — estimates move as evidence arrives

Borrowed directly from the tiny-companion work: **t-minus counts error, not motion, and the estimate is a living number.**

- The running estimate is `remaining work ÷ observed completion rate`, recomputed whenever the lane reports anything — a landed file, a passed test, a blocked step.
- When a lane's report changes the remaining-work picture, the coordinator **revises the check-in and logs the revision in the ledger** (old value struck through, new value beside it, reason in the lesson column). A silently-moved estimate is a falsified record; a logged revision is calibration data.
- A lane that passes its CHECK-IN AT with no word is **presumed stalled**, the same rule as the schedule board's CHECK-BY: the coordinator pings or re-derives state from outside evidence (process lists, file mtimes, registry state) rather than waiting politely. Today's object lesson: the Coder-Next pull reported progress that wasn't happening — a check-in regime that verifies *effects* (blob-store growth sampled twice) instead of *reports* would have caught it hours earlier.
- Long downloads and builds report **rate, not vibes**: bytes landed ÷ elapsed = the only honest ETA input. Two samples minimum before quoting an ETA to Casey.

## 4. Completion logging and the calibration metric

Every completion appends one row to the ledger:

`dispatch | size | predicted duration | predicted check-in | actual duration | actual report time | signed duration error % | check-in error (min) | lesson`

- **Signed duration error %** = (actual − predicted) ÷ predicted × 100. Signed, not absolute: a fleet that always overestimates is as badly calibrated as one that always underestimates, and the fixes differ.
- **Check-in error** = actual report time − predicted check-in, in minutes. This is the number Casey feels: it is the difference between "I looked when you said" and "I looked and nothing was there."
- **Calibration goal:** the rolling median signed error per size class trends toward 0 and the spread narrows. Reviewed when the ledger passes 50 rows, then every 50. A class whose median error sits beyond ±50 % gets its §2 bands rewritten from the data, not from intuition.
- An estimate that was never stated scores as **error = unmeasurable**, and the row still gets written. The 2026-12-27 baseline (ledger) is 24 rows of exactly that: the finding is that the fleet ran a full, productive day with *zero* recorded predictions, so nothing about today's timing can be learned except by reconstruction.

## 5. Crew thinking — the general contractor's arithmetic

Estimating one lane is arithmetic. Estimating a *fleet* is crew composition: the question is never just "how long" but "who is waiting on whom."

**Span of coordination.** One coordinator can keep roughly **4–6 execution seats fed** *if* every brief is self-contained (the prospector-sync lesson: a brief that omits one fact stalls a seat for a full round-trip). Past six, the coordinator becomes the bottleneck — reports land faster than they can be read, verified, and re-tasked, and seats idle at the exact moment the system looks busiest. The symptom is a queue of *unverified completions*, not a queue of unstarted work.

**Verification is the finish crew, and it is the scarcest trade.** Builders are framing crews: fast, parallel, replaceable. Verification — re-deriving a result in a store the actor cannot write — is finish carpentry: slow, serial, and the only thing standing between "reported" and "true." Staff it deliberately:

- For every **1 coordinator**: ~4 executors, ~1–2 verifiers.
- Never let unverified completions accumulate beyond **one batch**. A second batch of unverified work is not throughput; it is debt at unknown interest. (2026-12-27 evidence: the flagship-strip, the Coder-Next false-DONE, and the fabricated prior-art sections were all caught by verification — and all were produced by builders working faster than verifiers.)
- When a lane itself spawns ≥3 children, or crosses ≥2 boxes, it needs **a coordinator of its own** — promote it, don't stretch the parent's span.

**Serialise on shared resources; parallelise everything else.** Some resources are one-crew-at-a-time no matter how many seats are idle:

- **The house pipe.** Downloads run serial, smallest-first, hash-gated (standing doctrine). Ten parallel downloads are not ten crews; they are one crew tripping over itself. Any dispatch whose driver is the pipe gets its duration from the *queue ahead of it*, not from its own size.
- **A GPU.** One heavy job per GPU; a second job doesn't halve the speed, it doubles the latency and adds contention artefacts to both measurements (the 2026-12-17 lesson: background work starving Casey's live generations).
- **A desktop session.** One driver per live desktop (the Duet rule, 2026-12-27): input injection and a human cannot share a session.
- **The sequencer.** One publisher. Enqueue, never publish in parallel.

**Grading before framing.** Site prep is cheap and parallel; framing is the constraint; finishing is scarcest. In fleet terms: *briefs and inventories* (grading) can always be fanned out ahead of need — a shelf of self-contained briefs is what lets a coordinator feed six seats without stalls. *Execution* (framing) is sized by seats and shared resources. *Verification and publication* (finishing) set the true completion rate of the whole operation — quote Casey's timelines from the finish crew's rate, never from the framers'.

## 6. The Coach's Model — what distils, and what never will

*Casey, 2026-12-27 16:17 AKST: the estimation skill is only partly distillable from the agents themselves — "almost a P≠NP-type problem": the distilled part will never fully capture the capability. What CAN be built is an ever-better inter-model understanding of intra-agent capabilities — "from a coach's point of view."*

This section is the protocol's long-term shape, and it is deliberately two-sided.

**The honest limit first.** Knowing a seat's full history does not collapse into knowing what it will do on a *novel* task, any more than a scouting report collapses into the game. Verification is cheap relative to generation in exactly the way that matters here: we can *check* an estimate against the ledger in seconds, but *producing* a good estimate for a task class nobody has run yet is judgement — about which past class the new task is secretly an instance of, which driver will dominate this time, which seat is quietly the wrong pick. That judgement is the capability. The profiles below feed it; they do not replace it, and this protocol does not pretend otherwise. A future reader who finds the profiles complete and the judgement gone has inherited the scouting report of a team whose coach left.

**What IS distillable — the scouting report.** The ledger (§4) accumulates, per seat and per lane type, facts that transfer:

- **Base rates by task class and seat** — median actual duration for (seat × size class × driver class): who is actually fast at cross-box pushes, at on-device bring-up, at adversarial review.
- **Estimate-drift direction per seat** — some seats' self-reports run optimistic (the Coder-Next signature: progress reported, bytes not moving), some run conservative; the ledger measures the sign and size of each seat's drift so a coordinator can correct a report the way a coach corrects for a player's known tell.
- **Stall signatures** — the observable shape of each seat going stuck: silence past check-in, repeated identical progress claims, tool-error loops. Named per seat as they are observed, so a stall is recognised in minutes instead of discovered at the deadline.
- **Verification load per lane type** — how much finish-crew time a lane's output historically consumes (fabrication-prone drafting lanes cost more verification per deliverable than measurement lanes; the 2026-12-27 textbook-slice prior-art fabrications are the type specimen). This feeds crew composition (§5): a lane type with a high verification load gets its verifier assigned at dispatch, not after delivery.
- **Driver reliabilities** — which named drivers actually dominated (pipe, hub flakiness, gate round-trips, human-in-loop waits), per route and per box, so §1's driver field gets written from base rates instead of hope.

Profiles live as a maintained section appended to the ledger once it passes 50 rows, updated at each calibration review, and cited in dispatches the way a coach cites a matchup: "seat X on task class Y, base rate Z, drift +W %."

**What is NOT distillable — the game-sense.** Novel-task judgement: recognising that today's never-before-run task is really three known tasks in a trench coat; smelling that a driver's base rate won't apply because the room changed (a new board, a moved cable, a saturated pipe that wasn't in the profile); deciding a lane is *wrong* before its stall signature fully forms. This stays with the coordinator, is exercised live, and is only improvable by doing it against the ledger's feedback — the profiles make the coach's reps countable, they do not take the reps for him.

**The loop.** Ledger → profiles (distilled, at review cadence) → better dispatch headers and crew composition → completions logged against those headers → ledger. The distilled layer improves monotonically; the judgement layer improves by practice under measurement. Both are the skill Casey named; the protocol tracks them separately so neither is mistaken for the other.

## 7. What this protocol is not

- Not a promise to Casey. Estimates are calibration instruments; the number quoted to Casey is the check-in, and the check-in is kept or revised *out loud*.
- Not a per-agent scorecard. Errors are attributed to size classes and drivers, not to seats — the goal is a fleet that estimates better, not agents that estimate defensively (padding is just negative error with better PR).
- Not retroactive. The baseline rows are marked RECONSTRUCTED and never edited; the ledger's honest era starts with the first dispatch that carries §1's header.

---

*Process record: written 2026-12-27 by the estimation lane, from Casey's 16:16 AKST direction and the same day's dispatch record. Baseline method and caveats are in the ledger's preamble.*
