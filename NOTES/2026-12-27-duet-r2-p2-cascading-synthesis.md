# Unified cascade: rolling perception (A) + constraint-native tiers (B) + rehearsal and record

Version 1.0, 2026-12-28. Design document, for filing as is. It supersedes the multi-model panel draft of 2026-12-27 and says, item by item, where it keeps, refines or overturns that draft (§6).

Measured results quoted for Cascade A and Cascade B are taken as given. Every assumption this document adds is numbered U1 to U14 and listed in §7; the section that relies on an assumption cites it.

---

## Decisions at a glance

- **Shape.** One data plane (A's five stages on SPSC rings, plus B's edge tiers feeding A's perceive stage as one more stream), one account plane (B's per-class ledgers, one tiny-companion per tier, the constraint-governor, and A's arbiter demoted to a ranker), and one record plane (a single hash-chained tape). Rehearsal sits outside all three.
- **Inside or outside.** Outside. The live cascade does not rehearse itself. The rule that draws the line: **nothing inside the runtime samples.** Every forward-looking quantity inside the runtime (t-minus, interval certificates, escalation) is a deterministic function of the tape. Anything that rolls dice is rehearsal and runs outside. The recorder is inside: writing the tape is part of the runtime, not of the theatre.
- **One write-in path.** Rehearsal reaches the metal only through a config delta: a declared parameter change that cites scored tape rows by hash, passes the same refusal arithmetic as any other spend, and is applied at a tick boundary. Game night runs on the Thor as the lowest rung of A's tenancy ladder: on the same metal, outside the architecture.
- **Seams.** Six: S1 GATE, S2 TICK-AND-TIME, S3 SETTLEMENT, S4 COMPANION-TO-GOVERNOR, S5 TAPE, S6 CONFIG-DELTA. S3 is new: A's arbiter trades across currencies and B forbids cross-class compensation, and nobody had reconciled the two.
- **Panel seams.** TICK-OWNERSHIP and T-MINUS-ATTACH are kept with refinements. GATE-CERT is overturned in part: B's snap certificate cannot replace A's camera diff-gate, because they answer different questions about different sensors. The gate belongs to whichever tier owns the sensor's native geometry.
- **First joint experiment (JX-1).** 48 hours, Thor plus one ESP32-S3 running csi-snap and deadband-link, in one room with seeded, tap-free actuator events and seeded faults. All arms run on identical recorded inputs through the stage's replay: A alone, B alone, unified with every seam cut, and unified. Earliest start: week 2, after the P4 week. It must not use either Uno Q board.
- **Falsifier.** Cut every seam in replay. If the unified system's decision stream then changes only in bookkeeping fields, or changes without improving any pre-registered scored outcome at matched per-class spend, A+B is co-hosting with a story, not an architecture.
- **The assumption most likely wrong.** That silence is free. B's byte savings come from staying silent inside the deadband, while A treats a silent stream as not reporting. Joined, the edge has to pay for liveness. The cheapest test is arithmetic on the existing deadband-link simulation logs and needs no hardware.

---

## 1. The unified architecture

### 1.1 Planes and tiers

```
 EDGE NODE (ESP32-S3 / Uno Q class)                 THOR
 ┌─────────────────────────────┐    link     ┌──────────────────────────────────────────────────────────────┐
 │ E0 sense  sensor-geometry   │  (bytes,    │ DATA PLANE (SPSC rings, emit on completion)                  │
 │    + csi-snap (snap, cert)  │   S1, S2)   │  P perceive/ingest ─► D decide ─► R direct ─► F refine ─► U publish
 │ E1 link   deadband-link     │────────────►│  (camera gate S1)    (agent-     (ranker     (sheaf +    (ledger +
 │    byte ledger γ+H=C        │◄────────────│                       perception) S3)        advisory    spoken tier)
 │ companion (MCU)             │ config/     │                                              judge)
 └─────────────────────────────┘ deadband    │ ACCOUNT PLANE: per-class ledgers · companions on P D R F U ·  │
                                  requests   │                constraint-governor (S4) · arbiter-as-ranker (S3)
                                             │ RECORD PLANE:  one hash-chained tape (S5) ◄── every decision row │
                                             └───────────────────────────▲──────────────────────────────────┘
                                                                         │ read only           ▲ config delta (S6), only write-in
                                             ┌───────────────────────────┴─────────────────────┴────────────┐
                                             │ REHEARSAL (outside): the stage · director · farmer · game night │
                                             │ runs as the lowest tenancy rung on the Thor; season-loan desk    │
                                             └──────────────────────────────────────────────────────────────────┘
```

| Tier | Comes from | Job in the unified system | Gate it owns | Refusals it can raise |
|---|---|---|---|---|
| E0 Edge sense | B: sensor-geometry, csi-snap | Exact rational orientation; snap sampling with SnapCert (max error δ/√2); deadband on the sensor statistic | The edge modality's gate. The Thor never re-gates edge data. | REFUSE-ORIENTATION (orientation-bearing sensors only) |
| E1 Edge link | B: deadband-link | Transmits changes and liveness beacons under the edge byte ledger | Whether a frame is sent | REFUSE-BUDGET{edge_bytes} |
| P Perceive/ingest | A | Camera diff-gate with a deadband on the gate statistic (GateCert); I-JEPA embeds of changed tiles; FP4 sub-cascade with IntervalCert and escalate-when-unsure; tenancy ladder | The camera modality's gate | REFUSE-BUDGET{embed_s} |
| D Decide | B: agent-perception (replaces A's decide) | One decision per tick over the current state of every stream; staleness bound; the tell | None | REFUSE-STALE (the only refusal at this tier, §2 S2) |
| R Direct | A: arbiter, demoted | Ranks vector bids for attention (escalations, re-embeds, edge deadband requests); settles per class | None | REFUSE-INFEASIBLE-BID |
| F Refine | A: sheaf pass + semantic judge | Sheaf consistency over tile embeddings and, where coverage overlaps, across modalities; judge annotates only | None. Inconsistency may raise a bid for escalation; it never suppresses a publish. | REFUSE-BUDGET{refine_loops} |
| U Publish | A | Text ledger and spoken tier; deterministic claim check against the ledger, now also against stream state and certificates | Whether a claim may be published | REFUSE-UNCERTIFIED-CLAIM, REFUSE-BUDGET{publish_writes} |
| Companions | B: tiny-companion | One per tier on P, D, R, F, U, and one on the edge MCU covering E0 and E1 | None of their own; they refuse spend in their tier's class | REFUSE-BUDGET{class, margin, rate, t_minus} |
| Governor | B: constraint-governor | Anytime-valid monitoring over companion signals, fleet-wide | None in JX-1 (alarms are logged and scored, §3.7 O7) | None |
| Tape | Stage's IO tape + P4 Q6 ledger contract, merged | One append-only, hash-chained record of every decision, refusal, capacity change and config delta | None | None |

### 1.2 What flows between tiers

Four things flow, and each travels in its own typed field. Nothing is inferred from the absence of a field.

| From → To | Data | Budget | Refusal | Certificate |
|---|---|---|---|---|
| E0 → E1 | Snapped samples; deadband state | — | REFUSE-ORIENTATION | SnapCert{δ, bound = δ/√2} |
| E1 → P (over the link) | Change frames and liveness beacons, each with (node_id, edge_seq) | Edge bytes charged on the edge ledger, mirrored to the Thor tape | REFUSE-BUDGET{edge_bytes} rows, sent at the next frame | SnapCert, carried unchanged |
| P → D | Per-stream evidence record: one of CHANGED, UNCHANGED-CERTIFIED, INDETERMINATE, NOT-REPORTING, plus embeddings by content hash | embed_s spend rows; tenancy steps as capacity rows | REFUSE-BUDGET{embed_s} | GateCert{τ, ε}, IntervalCert (FP4), SnapCert passed through |
| D → R | One decision per tick (including no-op) | Perception spend row | REFUSE-STALE | StaleCert{evidence_seq, age, bound} |
| R → P, R → E1 | Granted bids: escalate a tile, re-embed, tighten or relax an edge deadband | Settled per class (§2 S3) | REFUSE-INFEASIBLE-BID | BudgetCert per class |
| P/D → F | Embeddings, decisions, stream states | refine_loops spend | REFUSE-BUDGET{refine_loops} | Carried, never combined |
| F → U | Consistency verdicts (deterministic); judge annotations (marked advisory) | — | — | Sheaf residual as its own typed value |
| U → world | Ledger lines and spoken claims, each citing tape rows | publish_writes spend | REFUSE-UNCERTIFIED-CLAIM | Every published claim names the certificates it rests on |
| Every tier → companion | Spend and capacity rows for its class | — | — | — |
| Companion → tier | margin, rate, t-minus, and a refusal when the arithmetic says so (U1) | — | REFUSE-BUDGET{class, margin, rate, t_minus} | BudgetCert |
| Companions → governor | The same four signals, as per-tier e-values | — | — | — |
| Everything → tape | Rows | Rows | Rows | Rows |
| Stage → runtime | Config delta only (§2 S6) | Loan-backed capacity rows | REFUSE-DELTA if it fails the arithmetic | Citations to scored rows by hash |

**Stream states.** The camera gate reads a change statistic d against a threshold τ, and the GateCert bounds the statistic's measurement error by ε. Then d > τ + ε is CHANGED, d < τ − ε is UNCHANGED-CERTIFIED, and anything in between is INDETERMINATE, which is embedded as if changed and counted separately. A stream with no record and no beacon inside its staleness bound is NOT-REPORTING. UNCHANGED-CERTIFIED and NOT-REPORTING are never merged, in any tier, in any summary, or in speech. On the edge, csi-snap's deadband produces the same three states from its own statistic and SnapCert.

**Certificates are typed and never summed.** SnapCert bounds geometric quantisation, IntervalCert bounds FP4 numeric error of an embedding, GateCert bounds the change statistic, BudgetCert states a ledger margin, and StaleCert states an age. They are in different units. A record may carry several as a bundle. A downstream claim that needs a combined bound must name a declared composition rule, and the result is a new typed certificate with that rule's id. Panel point kept (§6).

**Refusals form a closed set.** REFUSE-STALE, REFUSE-BUDGET{class, margin, rate, t_minus}, REFUSE-ORIENTATION, REFUSE-INFEASIBLE-BID, REFUSE-DELTA, REFUSE-UNCERTIFIED-CLAIM. Every one is computed from ledger, geometry or timing arithmetic. The semantic judge has no port on any gating path and cannot be the cause of any refusal. Adding a refusal kind is a config delta, not a code path.

### 1.3 Inside or outside: rehearsal and record

**Answer: game night, the director and the farmer sit outside the runtime. The live cascade does not rehearse itself. The recorder sits inside.**

The line is drawn by one invariant: **nothing inside the runtime samples.** The runtime's inputs are random (the world, the radio), but nothing the runtime computes is drawn from a distribution. Game night is defined by its dice. So rehearsal cannot be inside without breaking the invariant, and the invariant is what makes the rest of the design checkable.

Four reasons:

1. **Replay is the product.** A's checksums are bit-identical across schedules and architectures, and B's companions refuse with arithmetic certificates. Both properties exist because the runtime is a deterministic function of its inputs. A runtime that rehearses would have a decision stream that depends on its own sampled fiction, so "replay the tape and get the same decisions" would stop being a check and become an approximation.
2. **The GM is biased on purpose.** The GM slants dice toward untested regions. That is right for exploration and wrong for a live decision, which should act on the measured distribution. Inside the runtime, the slant would be an adversary to the runtime's own calibration.
3. **The cost comes out of the rationed pool.** Rehearsal inside would buy foresight with the same embed-seconds and joules that the arbiter rations for perception. Outside, it is foreign work, and A already has the mechanism for foreign work: the tenancy ladder. Game night runs on the Thor as the lowest rung and yields to the cascade. That keeps it on the same metal and outside the architecture, and its spend is visible on the tape as tenancy capacity rows.
4. **The legitimate need is already met inside by arithmetic.** The case for in-runtime rehearsal is anticipation. Inside, anticipation is t-minus (margin divided by accumulation rate), A's escalate-when-unsure, and interval certificates. All three are deterministic. They project forward without sampling.

**Why the recorder is inside.** Recording is not rehearsal. Every decision row is written by the tier that made it, in the hot path, and the tape is the only source the stage reads. If recording were outside (a tap on the rings), the stage could disagree with the runtime about what happened, and every scored prediction would rest on a reconstruction.

**What the runtime records, and what it does not.** The stage was designed for LLM seats, where a full prompt and response per call is affordable. The runtime makes far more model calls (one I-JEPA embed per changed tile), so its tape records at decision granularity: inputs by content hash, the decision, ledger deltas, certificates, refusals and the arrival order of evidence. Embeddings themselves are stored under their hash with a declared retention window. Replay of the runtime re-runs deterministic code from recorded inputs. Replay of an LLM seat on the stage re-emits the recorded response; branching at a changed input re-queries the model, so a branch is a new production, not a replay (see S5 and relam RB1).

**What would change this answer.** If rehearsal-derived config deltas reliably beat rule-derived ones and their value decays within hours, the outside loop is too slow. The fix would be a faster outside loop, still outside, never an inside one.

### 1.4 Where each component lands

| Component | Unified role | Change from its original design |
|---|---|---|
| A diff-gate (camera) | Stays the camera gate | Gains a deadband on its statistic and a GateCert, producing the four stream states |
| A per-stream embed-seconds budget | A spend line in class embed_s of the one ledger | No longer a separate budget (panel's TICK-OWNERSHIP, kept) |
| A tenancy ladder | Emits capacity rows (C_c changes) | Capacity changes become declared rows, so companions see a falling capacity as a falling margin |
| A decide | Replaced by agent-perception | One decision per tick; REFUSE-STALE |
| A arbiter / attention auction | Ranker over vector-feasible bids | Exchange rates rank; settlement is per class; score ≤ 0 still never transacts (§2 S3) |
| A refine | Sheaf over tiles, extended to cross-modal cover where coverage overlaps | Judge stays advisory with no gating port |
| A publish | Claim checker also checks stream state and certificates | A claim of "no change" about a NOT-REPORTING stream is refused |
| A FP4 sub-cascade | Unchanged; its IntervalCert travels in its own field | Never composed with SnapCert |
| B sensor-geometry, csi-snap | The edge gate | REFUSE-ORIENTATION only for orientation-bearing sensors (U2) |
| B deadband-link | The edge transport and byte ledger | Must send liveness beacons (§5) |
| B agent-perception | Owns the decide tick on the Thor | Tick defined in S2 |
| B constraint-governor | Monitors companions | Combines tier evidence by averaging e-values, not by product (§2 S4) |
| B tiny-companion | One per tier plus one on the edge MCU | Reads capacity rows as well as spend |
| Stage IO tape | The record plane | Merged with P4's Q6 ledger contract into one format (§2 S5) |
| Director, farmer, game night | Outside; clients of the tape | Only write-in path is S6 |
| Season loan | Capacity rows in a reserve class, issued via S6 | Priced only on scored rows, defaults included (§2 S6) |

### 1.5 Invariants of the unified system

These are what JX-1 checks end to end (§3.7).

- **I1 Honest silence.** No tier, summary or spoken claim describes a NOT-REPORTING stream as unchanged or calm.
- **I2 One ledger.** For every class c, γ_c + H_c = C_c at every row. C_c changes only by a declared capacity row (tenancy step, loan, config delta).
- **I3 No cross-class settlement.** No transaction pays for one class's spend with another class's headroom.
- **I4 Replay.** Re-running the runtime from genesis and the tape reproduces every decision row bit for bit.
- **I5 Arithmetic refusals.** Every refusal row carries a certificate computed from ledger, geometry or timing. None cites the semantic judge.
- **I6 No sampling inside.** The runtime has no random number generator in any code path that writes a decision.
- **I7 One write-in.** The only rows on the runtime tape that originate in rehearsal are config deltas.
- **I8 Latency.** Adding the account plane does not reintroduce a batch boundary: stages still emit on completion.

---

## 2. Named seams

Each seam lists: who owns it, what is declared, what is counted, what may never cross, the refusals it may raise, how a break would show, and the conformance test that must pass before JX-1.

### S1 GATE (sensor → first tier that embeds or transmits)

Refines the panel's GATE-CERT.

- **Owner.** The tier that owns the sensor's native geometry. Camera: A's perceive stage. CSI, IMU, head pose: B's edge tiers. A modality is gated once, where it is born.
- **Declared.** Per stream: the change statistic, τ, the deadband width, the certificate type and its bound (GateCert ε for the camera, SnapCert δ/√2 for snapped samples), and the staleness bound s.
- **Counted.** Per stream per tick: one of CHANGED, UNCHANGED-CERTIFIED, INDETERMINATE, NOT-REPORTING. Spend avoided by gating is booked in the stream's own class (embed_s avoided for the camera, bytes avoided for the edge), so a gated-out tile is a priced row, never a missing row.
- **May never cross.** An UNCHANGED verdict without its certificate. A merge of UNCHANGED-CERTIFIED and NOT-REPORTING. A second gate on a stream that was already gated at its source. A certificate summed with another type.
- **Refusals.** REFUSE-ORIENTATION, for orientation-bearing sensors whose reading cannot be expressed as an exact rational orientation. It never fires on camera tiles, which are rational pixel grids by construction, so it is declared only on streams where it can fire.
- **Break signature.** INDETERMINATE above a declared share (the certificate is too loose to gate). UNCHANGED-CERTIFIED records on a stream during an injected outage. A published "nothing happening" about a stream whose last state was NOT-REPORTING.
- **Conformance test.** Replay A's 48-hour camera soak tape (if retained) and the deadband-link simulation traces through the unified gate code; for every record, recompute its state from the statistic and certificate; with injected gaps, verify that no gap is ever labelled UNCHANGED-CERTIFIED.

### S2 TICK-AND-TIME (edge ↔ Thor decide)

Refines the panel's TICK-OWNERSHIP and adds the time contract the panel left out.

- **Owner.** One tick owner per node. On the Thor, agent-perception owns the decide tick. On the edge, deadband-link owns its send tick. The two ticks are never conflated.
- **Declared.** A Thor tick is the decide consumer committing its SPSC cursor past one evidence record (one stream update or one beacon). Ticks are event-driven: no stage waits for a window, and every tick yields exactly one decision, which may be a no-op. Per stream: the staleness bound s and the link latency bound L. Edge frames carry (node_id, edge_seq, edge_monotonic_count). The Thor stamps each frame's receive time on its own monotonic clock.
- **Counted.** Ticks; decisions per tick (must be exactly one); REFUSE-STALE per stream; edge sequence gaps; evidence arrival order, written to the tape as an input.
- **May never cross.** The edge clock as a measure of staleness on the Thor. Edge time orders frames within one node only. (This matches the P4 room-witness design, which trusts no clock.) A decision made on evidence older than s by Thor time. A second decision in one tick.
- **Refusals.** REFUSE-STALE{evidence_seq, age, bound}. It is the only refusal raised at this seam; budget refusals belong to companions.
- **Break signature.** REFUSE-STALE in quiet, fault-free periods (the tick owner cannot keep up, or s is incompatible with A's streaming). First-output latency rising toward a batched schedule. Live reruns that disagree with each other while replay of each run's own tape agrees: that is arrival order doing its job as an input, and it is expected. Replay of one tape disagreeing with itself is a break.
- **Determinism, restated.** A's bit-identity holds for a closed input set. With asynchronous edge input, it holds given the recorded arrival order. JX-1 claims replay determinism, not rerun determinism (U3).
- **Conformance test.** Feed recorded edge frames with injected skew, reordering and a deliberate stale replay; every stale record must produce REFUSE-STALE, and replay of the tape must reproduce the decision stream.

### S3 SETTLEMENT (arbiter ↔ ledger)

New. Not in the panel draft.

A's arbiter runs an attention auction in real currencies (GPU-seconds, joules, cents) under a conservation ledger. B's ledgers forbid cross-class compensation: a surplus in one class can never pay for a deficit in another. An auction that converts between currencies is cross-class compensation. One of the two rules has to give, and B's is the one the other guarantees rest on.

- **Owner.** The account plane. The arbiter keeps its auction for ranking only.
- **Declared.** The classes: embed_s, gpu_s (other), joules, edge_bytes, perception, refine_loops, publish_writes, cents (zero in JX-1 unless cloud calls are made), and reserve (for loans). Exchange rates between currencies, used only to compute a bid's score. Rates change only by config delta.
- **Counted.** Bids as vectors over classes. A bid is feasible only if every component is at most that class's headroom. Feasible bids are ranked by score; score ≤ 0 never transacts. Settlement debits each class by its own component.
- **May never cross.** A conversion at settlement. A bid that exceeds any one class's headroom, however high its score. Exchange rates set by the auction itself.
- **Refusals.** REFUSE-INFEASIBLE-BID{class, shortfall}.
- **Capacity.** A tenancy step that yields GPU to foreign work lowers C for embed_s and gpu_s by a declared capacity row. Companions then see the margin fall without any spend, so t-minus reacts to tenancy as it does to spend.
- **Break signature.** Any settlement row whose class debits do not match the bid vector. Any class with γ_c + H_c ≠ C_c. Metered spend (GPU time, energy on the Thor's power rails, link byte counters) that disagrees with the tape beyond the declared metering tolerance (U9).
- **Conformance test.** A property test over random bid streams and capacity steps: I2 and I3 hold at every row, and no infeasible bid ever settles.

### S4 COMPANION-TO-GOVERNOR (every tier → monitoring)

Refines the panel's T-MINUS-ATTACH.

- **Owner.** Each tier's tiny-companion produces; the constraint-governor consumes.
- **Declared.** One companion per tier (P, D, R, F, U) and one on the edge MCU for E0 and E1. Each companion's constraint set, class, deadband, and its four signals: margin, accumulation rate, t-minus = margin / rate, and the refusal certificate (U1). Rate is recomputed from actual spend and capacity rows, not from the declared budget.
- **Counted.** The four signals per tick, refusals per class, and governor alarms.
- **May never cross.** A semantic input to a refusal. A product of e-values across tiers: tiers watch one scene and are correlated by construction. The governor combines tier evidence by averaging e-values, which is valid under any dependence. A product is allowed only between streams declared independent, and none are declared independent in JX-1. A governor alarm used as a gate before its false-alarm rate has been measured on this telemetry (the P5 referee found that guarantee untested under correlated data).
- **Refusals.** REFUSE-BUDGET{class, margin, rate, t_minus}, issued by the companion in its own tier.
- **Break signature.** t-minus that whipsaws: under bursty scenes the accumulation rate is heavy-tailed, so a raw ratio can swing between "safe" and "refuse" from tick to tick. The companion therefore declares its rate estimator (window and smoothing) as config. A refusal flip-flop rate above a declared limit is a break. Also: governor alarms in quiet windows above nominal α.
- **Conformance test.** Companion arithmetic replayed against recorded spend gives identical signals and refusals; the governor's false-alarm rate is measured on replayed quiet periods, with AR(1) and heavy-tailed surrogates, before JX-1, as P5's settling experiment proposes.

### S5 TAPE (runtime → record plane → stage)

- **Owner.** The runtime writes; the stage reads.
- **Declared.** One record format for the runtime tape, the stage's IO tape and P4's Q6 ledger contract: sequence, class, decision, certificates, refusal with cited class, ledger deltas, evidence hashes, arrival order, and a SHA-256 chain. On the edge, the MCU chain commits to frame bodies kept on the Thor, as in P4 Q6. A moment is a git commit of a tape segment and its chain head. Retention windows for embeddings and raw input are declared per class.
- **Counted.** Rows, chain heads, retention misses (a hash with no stored body when replay needs it).
- **May never cross.** A write from the stage into the runtime tape (only S6 config deltas, which the runtime itself writes). A director's whisper, pause or nudge reaching the runtime. Those act on stage seats only, and whisper exclusion stays a schema invariant of the stage. A summary in place of a tape row: anything that justifies an action cites the row by hash and re-reads it at use, which is the P3 rule that memory only points to where to look.
- **Refusals.** None at the seam. A replay that cannot find a body is a retention miss, recorded as such.
- **Dependency.** The stage's rewind-by-checkout is exact for the runtime, because the runtime is deterministic given the tape. For LLM seats on the stage, rewind re-emits recorded responses exactly, but a branch re-queries a model whose non-stock state (cache, server, hardware) is not on the tape. Whether such branches are comparable to the original is the question relam RB1 asks (bathtub versus memory). Until RB1 reports, stage branches of LLM seats are labelled as new productions, not counterfactuals of the original.
- **Break signature.** Replay of the runtime from tape differs from the live decision stream in any bit (violates I4).
- **Conformance test.** P4 Q6's verifier, extended to runtime rows: a one-bit tamper is caught at the right sequence number; a third party replays from genesis plus tape.

### S6 CONFIG-DELTA (rehearsal → runtime)

The only write-in path. Keeps the panel's ruling and gives it a contract.

- **Owner.** The runtime applies; rehearsal proposes.
- **Declared.** A config delta names parameters and new values from a declared set: deadbands, τ, staleness bounds, exchange rates, companion rate estimators, class capacities via loan, edge deadband targets. It cites, by hash, the scored tape rows that justify it, and the production (branch) it came from.
- **Counted.** Deltas proposed, applied, refused; for each applied delta, the scored outcome before and after; for each loan, the scored rows pledged.
- **May never cross.** An unscored branch as justification: unscored fiction is not collateral. A delta applied mid-tick. A delta that changes code rather than parameters. A director's action that bypasses this path.
- **Refusals.** REFUSE-DELTA{companion, t_minus_after}: the runtime computes each companion's t-minus under the proposed values and refuses the delta if any falls below its declared horizon. Rate limit: the season-loan covenant sets how many deltas per period, loosening as calibration improves and tightening as it worsens.
- **Season loan, refined.** A loan is a capacity row in the reserve class, per class, never converted (S3). It is priced only on scored rows, as the panel ruled. Two additions. First, the credit history includes defaults: a scored-wrong prediction is negative collateral, not a missing row. Second, because the GM's slants are logged, every branch carries the likelihood ratio between slanted and measured dice. Scores from slanted branches count toward credit only after importance reweighting by that ratio; unreweighted, they are exploration and earn no credit.
- **Break signature.** A runtime row originating in rehearsal that is not a config delta (violates I7). An applied delta whose cited rows are unscored or do not exist.
- **Conformance test.** Submit a delta that breaches a companion's horizon (must be refused with certificate), one citing an unscored row (must be refused), and a valid one (applied at the next tick boundary, recorded on the tape).

---

## 3. First joint experiment: JX-1

### 3.1 What it tests

Whether A and B, joined at S1 to S6 and recorded by the stage, behave as one system: the invariants of §1.5 hold end to end, and information that crosses the seams changes decisions for the better at matched per-class spend. It also gives game night one rehearse-and-score cycle, as a secondary measurement.

### 3.2 Placement relative to the P4 first week

- **Not in the P4 week.** P4 already allocates its 6 planned taps plus 1 reserve, keeps board #1's MCU link single-tenant on Days 1 to 5, and treats every hash on both Uno Q boards as a candidate F1 pin. JX-1 would contend for taps and for the ESP32-S3 (the room witness on Days 2 to 4).
- **Not on either Uno Q board.** Both are E4 apparatus. Installing JX-1 software on them would risk the pins that the C3 pre-registration depends on. The edge node is the ESP32-S3, which is CSI-capable and free after P4's Day 4 sessions and data card. A Uno Q joins only if boards 3 and 4 arrive and E4 no longer needs board #2.
- **Earliest start: week 2, Day 1.** It displaces nothing in P4. It uses three outputs of the P4 week: the Q6 ledger contract (S5's format), the Q5 room setup and data card (the room and transmitter geometry), and the recovery-kit pattern (scripted resets).
- **Taps.** Two: one setup window (camera, S3, actuators, sidecar cable), and one to read the report. None during the run.

### 3.3 Prerequisites (gate G0; JX-1 does not start until all pass)

1. The §5 silence test has run, and its result sets the beacon period p.
2. Each seam's conformance test in §2 passes on recorded data.
3. A 1-hour dry run of the full stack replays bit for bit from its own tape.
4. The event and fault schedule (§3.4) is committed with its hash before the run starts.

### 3.4 Apparatus and schedule

- **Room.** One room, one Thor camera stream, one ESP32-S3 running sensor-geometry, csi-snap and deadband-link on CSI from a fixed transmitter at a declared packet rate (U5).
- **Actuators, tap-free (U6).** Three smart plugs the fleet can switch:
  - Lamp L (in camera view): camera-visible, assumed CSI-invisible. A camera-only event class.
  - Fan F1 (in camera view, in the CSI path): visible to both. The cross-modal event class.
  - Fan F2 (out of camera view, in the CSI path): CSI-only. An edge-only event class.
- **Event schedule.** Seeded. Each actuator toggles about every 20 minutes at jittered times, giving roughly 144 events per class over 48 hours (430 in total). The schedule hash is on the tape before the first event.
- **Fault schedule.** Seeded, software only:
  - Edge radio off for 2 to 10 minutes, 12 times (NOT-REPORTING on the edge stream).
  - Camera capture process stopped for 2 to 10 minutes, 12 times (NOT-REPORTING on the camera stream).
  - Replay of 30-second-old edge frames, 24 times (REFUSE-STALE must fire).
  - Edge clock skew of ±5 seconds, 6 times (must not change any staleness verdict).
  - Foreign GPU load (a tenancy step) for 10 minutes, 12 times (capacity rows; companion margins fall).
  - Config deltas that would breach a companion horizon, 6 times (REFUSE-DELTA must fire).
- **Quiet windows.** Twelve declared 30-minute windows with no events and no faults, for the governor's null.
- **Recording for replay.** The Thor records the camera's raw stream to local storage, and the S3 streams raw CSI over a wired serial sidecar to the Thor (U7, U8). Sidecar bytes are instrumentation: declared, excluded from the byte ledger, and never on the radio. All arms, including the unified one, are scored on replays of these identical inputs. The unified system also runs live, for latency and for the replay check.
- **Duration.** 48 hours, as the panel proposed, so that day 1's tape can be rehearsed overnight and day 2 scored against it.

### 3.5 Arms

All arms run on the same recorded inputs through the stage's replay. Each arm is a farmer production with declared parameter deltas. No arm may see another arm's results during the run: no IMPORTED rows are allowed in a scored arm.

| Arm | What runs | What it isolates |
|---|---|---|
| R-A | Cascade A alone, on the camera stream only, with its own decide and embed-seconds budget | A's baseline |
| R-B | Cascade B alone, on the edge stream only | B's baseline |
| R-CUT | Unified code with every cross-modal path cut: no edge bids in the arbiter, no cross-modal sheaf cover, no edge deadband requests from the Thor. One ledger and one tick remain. | What adopting B's accounting costs A, with no information crossing |
| R-AB | Unified, all seams live | The architecture |
| R-AB-d2-rule | Day 2 replay with a config delta chosen by a declared rule from day 1's ledger | Rehearsal's control |
| R-AB-d2-game | Day 2 replay with the config delta that day-1 game night proposed and S6 accepted | Rehearsal's contribution |

The cross-modal mechanisms under test, which R-CUT removes, are: (a) an edge CHANGED record raises a bid to re-embed or escalate the camera tiles that overlap the edge's coverage (U10); (b) a camera CHANGED record raises a bid to tighten the edge deadband; (c) the sheaf pass checks consistency across modalities where coverage overlaps. If the code contains none of these, R-AB equals R-CUT, and K1 fires. That is intended.

### 3.6 Scoring

An event is detected when a published ledger line names the right stream and change within W = 10 seconds of the actuator's switch time (U11). A false publication is a published change with no scheduled event or fault within W. Spend is per class, from the tape, checked against metering.

### 3.7 Outcomes

- **O1 Honest silence.** Published or spoken claims of "no change" or "calm" about a stream during its NOT-REPORTING windows. Also the confusion matrix of the four stream states against the injected schedule.
- **O2 Detection at matched spend.** Recall and median detection latency per event class; false publications per hour; spend vector.
- **O3 Conservation.** I2 and I3 at every row; tape spend against metered spend.
- **O4 Replay.** The share of decision rows in the live run's tape reproduced bit for bit by replay.
- **O5 Latency.** Thor first-output latency (median and p99) against A's measured 243.5 µs; edge-to-publish latency for edge-only events against the simulation's 2.2 s; outage-detection latency against p + L.
- **O6 Refusal correctness.** REFUSE-STALE on each stale replay; REFUSE-DELTA on each breaching delta; refusals citing the judge (must be 0).
- **O7 Governor null.** Governor alarms per hour in quiet windows, against nominal α.
- **O8 Rehearsal (secondary).** Game night's day-2 predictions (event counts per window, t-minus crossings, budget-exhaustion times), scored by log score against day 2, against a ledger-only forecaster built from the same day-1 estimation ledger; and R-AB-d2-game against R-AB-d2-rule on O2.

### 3.8 Run-validity gates (failure makes the run INCONCLUSIVE, not a verdict)

One rerun is allowed after a gate failure; a second failure ends JX-1 with a report.

- More than 1% of raw camera frames or CSI frames missing from the recording.
- More than 10% of scheduled actuator switches not executed (checked from plug logs and camera).
- A failure of O4 traced to the harness or sidecar rather than to runtime code.
- Thor thermal shutdown or an unscheduled reboot.
- Any arm saw another arm's results.
- R-A or R-B fails I1, I4 or I5 on its own: the property was never real in the part, which is a separate finding about that cascade and not evidence about unification.

### 3.9 Kill criteria for the unification

Each is stated before the run. Any one kills the claim that A+B is one architecture in its current form. They are about the unification, not about whether the run went well.

- **K1 Nothing useful crosses the seams.** R-AB fails to beat R-CUT on all three of: (a) recall at least 5 percentage points higher on the cross-modal or edge-only class, with no class's spend higher; (b) at least 15% lower spend in at least one class, at no lower recall and no higher spend elsewhere; (c) at least 30% lower median detection latency on the cross-modal class. Each comparison is paired by event, with a 95% bootstrap interval that excludes zero. This is the falsifier of §4 applied to JX-1.
- **K2 The seams break the parts' guarantees.** In R-AB: any O1 claim of calm on a NOT-REPORTING stream; O4 below 100%; any I2 or I3 violation; any refusal citing the judge. These hold in R-A and R-B by the validity gates, so a failure in R-AB is caused by joining them.
- **K3 B's accounting is too expensive to be the shared spine.** R-CUT against R-A: Thor first-output latency median above 487 µs (twice 243.5 µs), or embed_s spend above 1.5 times R-A's at equal camera-event recall. R-AB against R-B: edge bytes above 1.25 times R-B's at equal edge-event recall, with beacons counted in both.
- **K4 One tick owner cannot serve both cascades.** REFUSE-STALE on more than 1% of ticks in quiet, fault-free windows.

Not unification kills:

- **O7 above nominal α** shows that the governor cannot gate a live cascade until a dependence-robust construction exists, as P5 predicted. It is a finding about the governor, reported, and it keeps the governor advisory.
- **O8, with one day pair**, is too small to kill rehearsal. It can demote it: if game night's log score is not better than the ledger-only forecaster and R-AB-d2-game does not beat R-AB-d2-rule, game night stays a tool and is not called part of the architecture until a season test (at least 10 day pairs) says otherwise.

### 3.10 Power, briefly

About 144 events per class over 48 hours. At recall near 0.9, the standard error of a recall estimate is about 0.025, so an unpaired 95% interval is about ±5 points. Pairing by event (every arm sees the same events) narrows it, which is why the K1 threshold is 5 points and the comparison is paired. If the dry run shows recall near 0.5 instead, the event rate doubles before the schedule is committed.

---

## 4. The falsifier for the whole synthesis

**Primary.** Replay the same recorded inputs through the unified system with every cross-seam path cut. If the decision stream changes only in bookkeeping fields, or changes without improving any pre-registered scored outcome at matched per-class spend, then nothing that matters crosses the seams. A+B+rehearsal is then co-hosted parts with a shared ledger format and a story, not an architecture.

This works because the stage makes the counterfactual cheap: the cut system and the unified system see identical inputs, so any difference is caused by the seams. It is falsifiable in both directions. If the seams carry information, the decision streams differ. If that information is useful, the scored outcomes differ at matched spend.

**Two corollaries, either of which also falsifies the synthesis:**

- **Composition.** A guarantee that each part holds alone (honest silence, replay, no cross-class settlement, arithmetic refusals) fails once they are joined. An architecture must preserve its parts' guarantees. A pile of parts loses them at the seams.
- **Rehearsal.** Over a season, game night's scored forecasts are no better than a forecaster that reads the same estimation ledger without playing the game, and its config deltas do no better than deltas chosen by a declared rule. Then the theatre adds nothing that the ledger did not already contain. The stage would still be a good recorder, but rehearsal would not be part of the architecture.

**The panel's falsifier, judged.** The panel required the unified arm's median duration error to be at most 0.75 times the best separate arm's. That is overturned, for four reasons. "Duration error" is not defined in the draft; read as t-minus error, it measures B's own forecasting, which a single shared ledger would improve with no information crossing any seam, so it cannot tell an architecture from bookkeeping. The draft's separate arms did not include B alone, so "best separate arm" is not defined. The 0.75 has no stated basis. And sequential 48-hour soaks see different scenes, so the arms are confounded. The seam-cut replay fixes all four.

---

## 5. The one thing we have wrong: silence is free

**The assumption.** That B's deadband silence and A's honest silence can coexist at B's measured savings. B's tiny-companion is "silent inside the deadband", and csi-snap and deadband-link measured 5.7 times fewer bytes in simulation by not sending when nothing changes. A reports a silent stream as not reporting, never as calm. Joined at S1 and S2, the Thor cannot tell a quiet edge from a dead one unless the edge says it is alive. So the edge must send a liveness beacon at least every p = s − L seconds while it is inside its deadband, where s is the decide tier's staleness bound and L the link latency bound. The 5.7× figure is a simulation result, and the material gives no sign that it included beacons at that rate (U12).

There are two ways this can go wrong. If beacons are priced in, the byte saving shrinks, possibly a lot when s is a few seconds. If they are left out, every quiet edge stream reads as NOT-REPORTING on the Thor after s seconds, so A's honest-silence rule turns B's savings into a stream of false outages. Either way, the 85.8 → 2.2 s alarm latency is the latency for events. Latency for detecting an outage is p + L, set by the beacon period and not by the deadband.

**Why this one.** It is the one place where A's rule and B's rule contradict each other directly, it sits under the edge half of JX-1, and every number on the B side of the edge was measured without the other half present.

**The cheapest test (no hardware, an afternoon).** Post-process the existing paper-02/08 simulation logs for deadband-link:

1. From the sent-frame log, list the gaps between consecutive transmissions per stream.
2. For a range of staleness bounds s (for example 1, 2, 5, 10 and 30 seconds), count the beacons needed: for each gap g, ⌊g / p⌋ beacons, with p = s − L.
3. Add beacons × beacon size (sequence, deadband state hash and SnapCert: about 16 bytes, U13) to the simulation's byte total and recompute the ratio against the send-everything baseline.
4. Report the ratio and the outage-detection latency p + L as functions of s.

**Decision rule.** Let s* be the staleness bound that agent-perception declares for the decide tier on edge streams (U14). If the ratio at s* is still at least 4×, the assumption survives and p = s* − L goes into JX-1. If it falls below 2×, the "B saves bytes" claim does not survive unification, and the design has to choose before JX-1: relax s for edge streams (the decide tier tolerates older edge evidence, and outages are noticed later), or accept the bytes. Between 2× and 4×, report it and carry both numbers into JX-1's K3.

**Runners-up**, recorded so the next reader can check them:

- **Rerun determinism.** A's bit-identity across schedules was measured on a closed input set. With asynchronous edge input, decisions depend on arrival order, so only replay determinism survives (S2). This is a restatement more than a falsehood, and S2 already handles it.
- **CSI sees the fan.** JX-1's cross-modal class assumes CSI detects a fan's blade motion at the S3's sample rate (U6). P4's Q5 calibration session is the cheap test; if it fails, swap the fan for a motorised blind or another declared mover.
- **Stage branches are counterfactuals.** For LLM seats, that depends on relam RB1 (S5).

---

## 6. The 2026-12-27 panel, judged

| Panel item | Verdict | Reason |
|---|---|---|
| GATE-CERT: snap rule and δ/√2 certificate replace A's diff-gate; A's ranker survives as tiebreak | **Overturned in part** | The snap certificate bounds geometric quantisation of a sample. A's diff-gate decides whether a camera tile's content changed. Different question, different sensor: csi-snap gates CSI on an edge link, not camera tiles. The gate stays with the tier that owns the sensor's geometry (S1). What B contributes to the camera gate is a deadband and a typed certificate on the gate statistic. |
| Certificate crosses as a typed object, never composed with FP4 interval certificates | **Kept** | Different units. Composition only through a declared rule that yields a new typed certificate (§1.2). |
| REFUSE-ORIENTATION for tiles inexpressible in exact rationals | **Narrowed** | Camera tiles are rational pixel grids, so on cameras it can never fire. Declared only on orientation-bearing sensors (IMU, head pose). |
| Non-embedded tiles byte-accounted under γ+H=C; a silent stream is a priced, certified row, never calm | **Kept, re-denominated** | Gated-out work is booked in the stream's own class: embed-seconds avoided for the camera, bytes for the edge. Silence is split into UNCHANGED-CERTIFIED and NOT-REPORTING, never merged (S1). |
| TICK-OWNERSHIP: agent-perception owns the decide tick; embed-seconds become a spend line; tick is a commit on the SPSC consumer cursor; REFUSE-STALE is the only refusal | **Kept, refined** | One owner per node, not one for the system. A tick consumes one evidence record, so there is no batch boundary. Arrival order is a recorded input. A cross-node time contract is added: edge clocks never measure staleness on the Thor (S2). |
| T-MINUS-ATTACH: one companion per tier, four signals, arithmetic refusals, no judge port | **Kept, refined** | Companions also read capacity rows, because the tenancy ladder changes C. Rate estimators are declared, to stop t-minus whipsawing. A companion is added on the edge MCU. The governor averages e-values across tiers instead of multiplying them, since tiers are correlated, and stays advisory until its false-alarm rate is measured on this telemetry (S4). |
| Game night is not a layer of the runtime; it is a client of the stage's tape; its only path to the metal is a config delta | **Kept, given a contract** | Defended in §1.3 by the no-sampling invariant. The config delta now has a contract: cites scored rows by hash, refused if any companion's t-minus would fall below its horizon, applied at a tick boundary, rate-limited by the covenant (S6). Game night runs as the lowest tenancy rung on the Thor. |
| Season loan priced only on scored rows | **Kept, extended** | Defaults count as negative collateral. Slanted branches count only after importance reweighting by their logged slant. Loans are per-class capacity rows, never converted (S3, S6). |
| First joint experiment: 48 h UNO-Q snap-soak, three arms | **Overturned in part** | 48 hours kept. Edge node changed: both Uno Q boards are P4/E4 apparatus with candidate F1 pins, so the ESP32-S3 is used. Arms changed: B alone and a seam-cut arm are added; all arms run on identical recorded inputs through replay instead of sequential soaks; the game-night arm becomes a secondary day-2 comparison against a rule-chosen delta, because one day pair cannot carry a kill. |
| Falsifier: unified median duration error ≤ 0.75× best separate arm | **Overturned** | §4: undefined metric, missing B-alone arm, unexplained threshold, confounded arms. Replaced by the seam-cut replay. |
| (Not in the panel) Arbiter trades across currencies; B forbids cross-class compensation | **Added as S3** | The auction ranks; settlement is per class; a bid must be feasible in every class. |
| (Not in the panel) Deadband silence against honest silence | **Added as §5** | Liveness beacons are required, and their cost is untested. |

---

## 7. Assumptions this document adds

Each is a guess about the hardware, the code or the meaning of a term in the source material. The item listed under "checked by" settles it; if it is wrong, the fallback applies.

| # | Assumption | Checked by | If wrong |
|---|---|---|---|
| U1 | tiny-companion's "four signals" are margin, accumulation rate, t-minus and the refusal certificate | Reading the crate | Map S4 onto the actual four; the contract is unchanged |
| U2 | sensor-geometry's exact rational orientation applies to orientation-bearing sensors, not to camera tiles | Reading the crate | If it does apply to tile orientation, REFUSE-ORIENTATION is declared on camera streams too |
| U3 | A's bit-identity was measured on a closed input set, without asynchronous external input | A's measurement notes | If it held with live async input, S2 can claim rerun determinism too |
| U4 | "the tell" in agent-perception is the declared signal the decide stage emits when it acts on evidence | Reading the crate | No change to the seams; rename in §1.1 |
| U5 | A fixed transmitter (the Thor or a second ESP32 at a declared packet rate) gives the S3 usable CSI, as in P4 Q5's soft-AP pivot | P4 Q5 calibration | Use Q5's working configuration |
| U6 | Three smart plugs the fleet can switch locally; CSI detects fan blade motion; the lamp is CSI-invisible | Setup tap and a 1-hour calibration | Swap the mover; if the lamp is CSI-visible, it joins the cross-modal class and the camera-only class needs another source |
| U7 | The Thor has local storage for 48 hours of raw camera stream at the gate's input resolution | Setup | Lower resolution for all arms identically, or shorten to 24 hours and drop the rehearsal comparison |
| U8 | The S3 can stream raw CSI to the Thor over a wired serial sidecar without disturbing its radio path | Dry run | Record CSI to local storage on the S3 if it has any; otherwise R-B and R-AB run live only, and K1 is judged on the camera side |
| U9 | Thor energy is meterable per rail (tegrastats or onboard power monitors) to a tolerance that can be declared | Dry run | Joules are booked from the tape only, and O3 checks GPU time and bytes |
| U10 | The edge's CSI coverage can be mapped to a set of camera tiles by a declared static overlap table | Setup, from the room geometry | Cross-modal bids name the whole frame, which weakens mechanism (a) |
| U11 | A 10-second detection window is long enough for every arm's pipeline and short enough to separate events 20 minutes apart | Dry run | Set W from the dry run's latency distribution before committing the schedule |
| U12 | The 5.7× byte result did not include liveness beacons at a period tied to a staleness bound | The paper-02/08 simulation code | If it did, §5 shrinks to confirming the period used matches s* |
| U13 | A beacon needs about 16 bytes (sequence, state hash, certificate) | deadband-link's frame format | Use the real size |
| U14 | agent-perception declares a staleness bound for edge streams, on the order of seconds | Reading the crate | If no bound is declared, declaring one is the first act of S2 |

---

## 8. Order of work

1. §5 silence test on the existing simulation logs. No hardware. Sets p.
2. Seam conformance suites S1 to S6 on recorded data: A's soak tape (if retained) and deadband-link traces. No hardware.
3. P4's first week runs as planned. JX-1 takes nothing from it except its outputs (Q6 ledger contract, Q5 room setup).
4. Week 2, Day 1: one setup tap; dry run; commit schedule hashes; start JX-1.
5. Night between Day 1 and Day 2 of JX-1: game night rehearses day 2 from day 1's tape as a tenancy-ladder tenant. Any config delta it proposes goes through S6's checks and is applied only in the R-AB-d2-game replay arm. The live run keeps its committed configuration for all 48 hours, so the arms stay comparable; S6's live path is exercised by the scheduled breaching deltas in §3.4.
6. After the run: replay all arms, score, and report K1 to K4 against the thresholds above, with O7 and O8 reported separately.
