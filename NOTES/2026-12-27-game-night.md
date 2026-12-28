# GAME NIGHT — spec and pilot record

```
DOCUMENT CLASS: agent-facing spec (CONTRACT-style). Primary readers are AI seats
and coordinators, not humans. If a minimal agent cannot play the game correctly
from this file alone, the file is wrong. Human readability is not a criterion.
```

## 0. PURPOSE

Game Night is a rehearsal protocol. Seats play tomorrow's queued fleet work as
a group-operated operational fiction BEFORE the real run. The fiction is a
training instrument for the fleet's estimator (see
`2026-12-27-estimation-protocol.md`): it produces scored predictions and a
shared branch tree of how the work can go. It is not entertainment, not
consensus-building, and not a roadmap.

Outputs, exactly two:
1. A BRANCH TREE (format §5) — the shared picture. Not a plan. Not agreed
   actions. A map of situations, branch points, and per-branch predictions.
2. LEDGER ROWS with `source=game` (§6) — predictions scored against the real
   run when it happens.

## 1. DEFINITIONS

- SEAT: one player, one model, one role in the fiction (e.g. LEARNER, REFEREE,
  AUDITOR, LINK). Mixed models are required: what trains is each seat's model
  of the OTHER seats.
- GM: the coordinator seat. A coach, not an author (§4).
- CHARACTER SHEET: a seat's binding capability profile, copied from the
  estimation ledger's coach profiles (protocol §6): base rates by task class,
  drift direction, stall signature, verification load. A seat in fiction may
  only do what its sheet says, at its sheet's rates.
- DICE: the ledger's actual error distributions (per size class, per driver,
  per seat). Invented probabilities are a rules violation.
- SLANT: a GM ruling that steers play (favourable or unfavourable). Legal ONLY
  to move play into an untested region. Every slant is logged as a slant, in
  the node where it was applied. An unlogged slant invalidates the session.
- BRANCH POINT: an open question the real run will answer one way or another.
  Each branch point carries 2+ explored branches. Predictions attach to
  BRANCHES, never to a single "main line" (§5).

## 2. INPUTS (all required before play)

1. The scenario seed: the actual queued work item, verbatim, with its
   pre-stated kill criteria.
2. Character sheets for every seat, from the current ledger.
3. Ground truth entering the game: measured facts about the hardware, routes,
   and prior attempts that the fiction must respect (e.g. "board #2 has never
   enumerated; absence was proven in 79 min").
4. The dice: current ledger error distributions. If the ledger has no
   distribution for a needed quantity, the GM uses the size-class band from
   protocol §2 and marks the roll LOW-CONFIDENCE.

## 3. GROUNDING RULES (anti-fan-fiction discipline)

R1. Sheets bind. A seat that performs outside its profile — faster, more
    reliable, differently fallible — is out of fiction. The GM returns it to
    its sheet.
R2. Dice are real. Durations, stall rates, and failure frequencies come from
    the ledger, not from narrative convenience.
R3. Slants are logged. See §1. A slant exists to reach untested regions
    (partitions, outages, dead referees), never to make the story nicer.
R4. Ground truth is not negotiable in fiction. If reality says the board never
    enumerated, no seat may assume it did — reaching the protocol past that
    fact requires a logged slant or an explored branch.
R5. Predictions are quantitative or explicitly "unevaluable". "It will be
    hard" is not a prediction. "Replay 39–61/100" is. "Claim (b) unevaluable
    as written, on every branch" is.

## 4. THE GM

The GM is a coach. Duties, exhaustive:
- Push through hard spots: declare the boring middle resolved at profile
  rates so play reaches the next decision.
- Slant toward weak points: steer into the regions the profiles say are
  untested or worst-calibrated (deliberate practice, not random hardship).
- Enforce §3.
- Run replays: one reframing changed per replay (counterfactual discipline,
  the ablation rule). A replay that changes two variables is a new game, not
  a replay.
The GM does NOT: author outcomes, protect a preferred claim, or resolve an
open question by ruling — open questions become branch points (§5).

## 5. OUTPUT FORMAT — THE BRANCH TREE

The session record is a tree, not a transcript. Node grammar:

```
NODE <id>: <situation, one line>
  STATE: <facts in force at this node, incl. ground truth and prior slants>
  ACTIONS: <seat: what it does, at sheet rates>   (one line per seat)
  PREDICTIONS: <quantitative predictions that hold AT THIS NODE>
  BRANCH <id> ON <open question>:
    - <answer A> -> NODE <id>
    - <answer B> -> NODE <id>
  SLANTS: <none | slant id, direction, region it opened>
```

Rules:
- Every open question encountered in play becomes a BRANCH. The game explores
  at least two answers per branch point it opens, or marks the unexplored
  answer UNEXPLORED with the reason.
- Predictions attach to nodes and branches. When the real day comes, reality
  takes exactly one path down the tree; every node on that path has a
  prediction waiting to be scored. A prediction on a path reality did not
  take is not wrong — it is unscored, and it stays in the tree for the next
  replay.
- The tree is the shared picture: "everybody in the room agrees that's how it
  would work" — agreement about the MAP, not about which path will happen.

## 6. SCORING — HOW THE ESTIMATOR TRAINS ON GAMES

- When the real work runs, the coordinator walks the tree down the path
  reality took and scores every prediction on that path into the estimation
  ledger as rows with `source=game`, weighted BELOW real dispatch rows
  (protocol §4 metric applies: signed duration error %, check-in error,
  stall-point hit/miss).
- DESIGN FINDINGS are a second output class: if play reveals that the real
  protocol is underspecified (a missing policy, an unevaluable claim, an
  unlogged channel), the finding is filed against the real work item BEFORE
  it runs. This is the game's highest-value output and is not a prediction.
- PRE-STATED SUCCESS METRIC ("game night works" iff): after ≥5 real runs
  that were game-rehearsed, game-sourced rows show (a) median |signed
  duration error| ≥25% lower than the dispatcher's §1 header predictions for
  comparable unrehearsed work, AND (b) stall-point hit rate ≥50% (predicted
  first-stall class = actual first-stall class). If either fails at n=5,
  game night is entertainment, not training, and this spec must be revised
  or retired on that evidence. Until n=5, the honest status is UNPROVEN.

## 7. REPLAY RULE — REPLAYS MUST BE CHEAP

A replay costs a fraction of the first play, by construction:
- Nodes are cached. A replay re-uses every node above the changed branch
  point verbatim; only the subtree below the changed branch is re-rolled.
- One change per replay (§4). The replay's cost target is the cost of the
  changed subtree's scenes only — in the pilot's terms, one scene, not three.
- A replay that re-reads or re-rolls the full tree has failed this rule;
  record the failure in the session record.

## 8. NEAR-MISS ROUTING (close, but not this)

- You want a single agreed plan of action → not this. See the experiment
  queue (`2026-12-27-two-unoq-experiment-queue.md`); the tree feeds it
  findings, it does not replace it.
- You want predictions for a dispatch that starts in <1 hour → not this.
  Write a §1 header (protocol §1); game night is for tomorrow's hard work.
- You want a red-team attack on one claim → close. A game includes adversarial
  seats, but its output is a tree, not a verdict. For a verdict, run the
  kill test.
- You want to simulate a system with no agent seats in it (pure physics,
  pure traffic) → not this. Use a simulator; game night exists because the
  workers are models whose behaviour is the uncertain quantity.

## 9. PILOT RECORD — 2026-12-27, experiment Q2 (cross-board referee)

```
PILOT SHAPE DISCLOSURE: the pilot was PLAYED linearly (3 scenes, 4 seats,
GM = coordinator) before the branch-tree format was specified. The tree below
was assembled from the played material in the write-up; no material was
invented, and nodes the linear play did not reach are marked UNEXPLORED.
Seats: LEARNER = DeepSeek-V4.1-Flash (SYS), REFEREE = Hy4 (LRN),
AUDITOR = Seed-2.0-pro (ADV), LINK = MiMo-V2.6-Pro (NET).
12 seat-calls, scenes of ≤1 page each. Cost ≈ US$0.018 total
(scenes 2–3 metered at $0.0102; scene-1 usage files were on a full /tmp).
Real Q2 was NOT run. The real lane runs it later; scoring per §6.
```

```
NODE 0: Q2 run starts. Learner on Uno Q #1 (working). Referee must live on
  Uno Q #2's STM32U5, reachable only over house WiFi.
  STATE: ground truth — Q #2 has never enumerated on its host (79-min
    bring-up proved absence); house pipe saturated; Thor-hub route flaky.
  PREDICTIONS: none at root.
  BRANCH B1 ON "does Q #2 enumerate before the protocol can start?":
    - NO  -> NODE 1A
    - YES -> NODE 1B

NODE 1A: Referee board absent. No remote endpoint exists.
  ACTIONS: LEARNER proposes into silence, queues locally, reports progress
    the effects don't confirm (its drift signature). REFEREE: dark — absent,
    not deliberating. LINK: ARP/mDNS returns EMPTY; "not a drop — an absent
    host". AUDITOR: nothing to replay; no ledger is written.
  PREDICTIONS (three seats concur, filed verbatim in §10):
    duration = never completes; first stall = run 1, first remote
    attestation; replay = 0/100; separation = unevaluable.
  SLANTS: none. This branch is the base rate, not a ruling.

NODE 1B: Referee board alive; protocol traffic flows over house WiFi.
  STATE: reached in play only via SLANT 1 (favourable: a human reseats Q #2
    with the known-good cord at ~minute 35; logged here as a slant, per R3).
  ACTIONS: LINK carries at RTT 250–400 ms, jitter ±200 ms, ~1-in-8 sends
    EMPTY (full budget burned, nothing delivered). REFEREE gates
    conservatively after long deliberative silences. LEARNER proposes
    eagerly at ~1.3 s cadence.
  PREDICTIONS: clean-run floor = 20,000 round trips x ~300 ms = 100 min;
    with EMPTYs and retries, 4–6 h wall clock (LINK). Auditor optimistic
    bound: 117 min total, first stall run 17 / proposal 79 on an undetected
    LINK drop, replay 76/100 (see NODE 3B — that figure belongs to the
    send-log world).
  BRANCH B2 ON "does a mid-run outage hit, and is there an outage policy?":
    - PARTITION, NO POLICY (the protocol as written) -> NODE 2A
    - PARTITION, SEND-LOG + UNATTESTED (one-change replay) -> NODE 2B
    - NO PARTITION -> UNEXPLORED (not played; LINK's 4–6 h figure above is
      the standing prediction for this branch)

NODE 2A: WiFi partition at run 40, 25 min, no declared outage policy.
  ACTIONS: LEARNER queues ~1,150 proposals in 25 min, ~70% provisionally
    self-adopted, reports "on track, adoption healthy". REFEREE sees a
    sequence gap, writes nothing for ~24 runs (~4,800 proposals unseen),
    refuses all of them post-hoc on heal, flags seq gap UNATTESTED (its own
    word, unprompted by any policy). LINK queues nothing, returns EMPTY
    throughout, then flushes 178 stale frames over 54 s at heal — stale
    proposals arrive before live ones, undeduplicated. AUDITOR: runs 1–39
    reconstruct bit-perfect; the partition span is permanently unknowable —
    the receive-only ledger never recorded what was sent.
  PREDICTIONS: replay = 61/100 (REFEREE) / 39/100 strict (AUDITOR);
    ~12,200 of 20,000 updates unattested (REFEREE).
  SLANTS: SLANT 2 (unfavourable: the partition itself, steered into Q2's
    untested Phase-2 outage region).

NODE 2B: Same partition, ONE change (replay per §4): learner keeps a local
  send-log (seq + timestamp for every transmission); referee marks sequence
  gaps UNATTESTED in the ledger.
  ACTIONS: LEARNER stops claiming unconfirmed progress — the log makes
    silence visible as loss. REFEREE accepts 0 queued proposals post-hoc
    (e-process adoption is order-sensitive; an unattested step breaks the
    gamma+H=C chain) — the ledger becomes honest, not more complete. LINK
    unchanged (the change is above its layer); the send-log exposes its true
    loss rate and burst shape for the first time. AUDITOR can now locate
    every drop exactly; still unknowable: whether a dropped update WOULD
    have been accepted.
  PREDICTIONS: replay = 76/100 (AUDITOR).
  SLANTS: none new (inherits SLANT 1 + SLANT 2 from the path).

TRUNK FINDING (holds on every explored branch — a §6 design finding, filed
against real Q2 before it runs):
  T1. Claim (b) is UNEVALUABLE AS WRITTEN. No branch ever instantiates the
      co-located comparator it measures against; "remote refusals" on the
      interesting branches are absences, not verdicts. Fix before the real
      run: instantiate a co-located referee condition, or re-scope the claim.
  T2. The receive-only ledger is blind to silent drops. Fix before the real
      run: learner send-log + UNATTESTED gap-marking (played as NODE 2B)
      should be protocol, not a game variant.
  T3. No outage policy exists. The game had to invent referee behaviour at
      the partition. Fix before the real run: declare freeze-on-outage or
      bounded-adoption-with-post-hoc-audit in the protocol text.
```

## 10. LOGGED PREDICTIONS FOR THE REAL Q2 RUN (filed 2026-12-27, pre-run)

Per seat, verbatim in substance:

- LEARNER (DeepSeek): "DURATION: never completes — Uno Q #2 never
  enumerates… protocol stalls at run 1's first remote attestation. FIRST
  STALL: run 1, first proposal needing remote referee verdict. FAILURE MODE:
  remote referee unreachable — all proposals UNATTESTED, no adoption
  histories produced. REPLAY: 0/100. SEPARATION: unevaluable."
- REFEREE (Hy4): "DURATION: never completes — Q #2 never enumerates; no
  referee endpoint exists… FIRST STALL: run 1, update 1. FAILURE MODE:
  silent non-enumeration misread as LINK latency; queue grows unbounded.
  REPLAY: 0/100. SEPARATION: unevaluable."
- LINK (MiMo): "DURATION: never completes — run-40 partition severs the
  WiFi-only referee path… FIRST STALL: run 3–7, first LINK empty return.
  FAILURE MODE: silent drop accumulation → UNATTESTED gap chains. REPLAY:
  61/100. SEPARATION: unevaluable."
- AUDITOR (Seed-pro): "DURATION: 117 minutes. FIRST STALL: run 17,
  proposal 79, undetected LINK drop holding execution for 21 minutes.
  FAILURE MODE: unresolvable unattested ledger gaps break 22 runs. REPLAY:
  76/100. SEPARATION: fails."

GM synthesis (the filed prediction set, branch-attached per §5):
- P1 (NODE 1A, modal branch): the real run does not complete as specified;
  first stall is bring-up, run 1. 
- P2 (NODE 1B): conditional on the board enumerating, protocol wall-clock
  4–6 h (LINK) against a 117-min optimistic bound (AUDITOR) — a wide,
  honestly-disagreeing interval; the disagreement itself is recorded.
- P3 (NODE 2A): if a partition hits with no outage policy, replay lands at
  39–61/100 and ~60% of updates end unattested.
- P4 (NODE 2B): with send-log + UNATTESTED adopted as protocol, replay
  rises to ~76/100.
- P5 (trunk): separation claim (b) is unevaluable as written, on all
  branches. This is a finding about Q2's text, not a forecast.

## 11. PROCESS RECORD

- 2026-12-27 16:20 AKST: Casey states the idea (Erised-class text systems as
  estimator training; TTRPG of tomorrow's work; GM who pushes and slants;
  replays that reframe).
- Design drafted per the tasking: grounding rules, training loop, GM role,
  session requirements.
- Pilot played linear, 3 scenes × 4 DeepInfra seats, GM = coordinator.
  Scene 1: all four seats independently converged on bring-up as phase one
  and on the receive-only ledger as the fatal flaw. Scene 2: two logged
  slants (reseat; partition) played the untested outage region. Scene 3:
  one-change replay (send-log) + per-seat logged predictions.
- 2026-12-27 16:23 AKST: Casey refines the artefact's shape — AI-facing
  documentation; output is a branch tree, not consensus or roadmap;
  predictions attach to branches; replays must be cheap. This file was
  written to that shape; the pilot's linear material was restructured into
  §9's tree with the conversion disclosed in the pilot-shape note, and the
  design sections (§5–§7) written to the refined shape.
- The real Q2 run was NOT performed by this lane. Scoring waits on it (§6).

## 12. ADDENDUM — INTERCONNECTIONS PANEL SYNTHESIS (2026-12-27, later)

A six-seat creative panel (Seed-pro ×2, Hy4, MiMo, Seed-code, DeepSeek
adversarial; ≈$0.074) ideated on how Game Night connects to the ledger,
Plato, tiny companions, Jacquard, the Paper-12 referee, the refusal stream,
and persistent worlds. Full synthesis:
`2026-12-27-game-night-interconnections.md`. Headlines this spec must answer:

- Strongest mechanisms proposed: (S1) three-way write separation over the
  tree (game writes predictions, real-day runner writes scoring, estimator
  writes only its own view) with provenance-typed records throughout;
  (S2) capability cells + content-addressed dependency hashes (including
  approach-path and behaviour-epoch) with drift-based — never age-based —
  cache invalidation; (S3) per-branch `t_minus_game` from the same companion
  code path, branches pruned when it drops below one tick; (S4) slant
  quarantine — slanted nodes are structure-only, never training data, with a
  ≤20% budget and referee-list targeting; (S5) a referee-held circuit
  breaker (anytime-valid, per cell, refusal-delta as earliest trigger) AND a
  referee-held prediction-blind control lane (≥10% of dispatches).
- Most dangerous failure mode found: the SELF-FULFILLING REHEARSAL — the
  crew reads the tree, reality adapts to the prediction, the estimator
  learns the crew's response instead of the work, and every metric improves
  while prediction quality rots. Its only detector is the blind control
  lane in S5, which §6 currently lacks.
- Eight open questions for this spec are filed as Q1–Q8 in the synthesis
  note (scoring of censored siblings; tree-store ownership; slant budget
  and audit; control lane; breaker ownership; known-unsoundness list;
  persistence depth; game-refusal weighting). §6's success metric is
  specifically challenged by Q4.

*End of spec. A seat that has read this file has everything it needs to play,
GM, or score a Game Night session. If it doesn't, amend the file — that is
what the file is for.*
