# GAME NIGHT — INTERCONNECTIONS (creative panel synthesis)

```
DOCUMENT CLASS: synthesis note. Companion to 2026-12-27-game-night.md (the spec).
Source: DeepInfra creative panel, 2026-12-27 ~16:26 AKST, 6 seats / 7 calls,
≈ US$0.074 total. Seats: Seed-2.0-pro ×2 framings (divergence), Hy4 (structure),
MiMo-V2.6-Pro (systems), Seed-2.0-code (formal), DeepSeek-V4.1-Flash (adversarial).
Raw outputs: ~/workspace/gamenight-panel-scratch/out-*.md (local archive).
Synthesis rule applied: keep the mechanistic, kill the vague, and flag any
panel number that was invented rather than measured. Several were — see §4.
```

## 1. CONNECTION MAP — what flows, in what form

| From → To | What flows | Form | Cadence |
|---|---|---|---|
| Ledger → Game | Coach profile snapshot, frozen per night | `profile_hash`-pinned sheet: per-cell base rates, error distributions, stall signatures | Per night |
| Game → Ledger / Estimator | Scored pairs, reality-routed: one per node on the path reality took, plus foreclosed siblings flagged `censored` (a censored observation, never a miss) | Pair record keyed by `node_id` + `task_class` | Per real check-in |
| Game → Plato | Branch tiles, open-question tiles, resolution tiles | Tile with mandatory provenance `[profile_hash, slant_ids, source=game]` | Per move |
| Plato → Game | Ranked tile reads + gate reject records | Priors for branch opening; a top-ranked resolved tile suppresses re-opening that branch (dedup) | Per branch point |
| Tree store → Plato / Ledger | Projections only: Plato tiles and ledger rows are *views* of tree nodes, joined on `node_id` | The tree lives in its own append-only content-addressed store (MiMo's "CANOPY"); tiles are immutable and cannot hold mutable scoring state, ledger rows are 1:1 with real tasks and nodes are 1:N | Continuous |
| Refusal stream → Game | Boundary map: counted refusals by `boundary_id`, approach path (up/down), hysteresis flag | Sets the companion's `margin_to_boundary` and the GM's slant target list (slant toward low-count, high-t-minus boundaries; never saturated ones) | Nightly aggregate + per-move hot channel |
| Game → Refusal stream | In-game refusals, **counted**, hard-partitioned by `source=gn` | Populate approach-path asymmetry labels; never folded into daytime base rates | Per move |
| Tiny companions → Game | `t_minus_game` per branch, computed by the *same code path* as the real day, fed by the cell's measured error distribution; error-denominated, never step-denominated | `{branch_id, t_minus_game, boundary_id, approach_path, urgency}` written before the next node resolves | Per move |
| Game → Tiny companions | **Nothing writes back.** The companion keeps two error models, fiction and real, with separate state; fiction readings never update the real model. The *divergence* between the two models is itself a signal (it locates where an agent's self-model is wrong) | — | — |
| Game → Jacquard | Low-stakes decisions (slants, branch choices, replay requests) into a **shadow queue only**: `lane=gn_shadow`, `advisor_reading_only=true`, `no_block=true` asserted at enqueue and at read | Decision envelope, batched | Per move / per replay |
| Jacquard → Game | The real queue's *measured* approval-latency distribution and queue depth — approval latency is physics the fiction must reproduce, not a service the fiction consumes | Distribution + depth at play time, as node inputs | Per play |
| Game → Paper-12 referee | Profile-delta and estimator-update proposals only — never game-rule changes | Proposal + `scored_pairs[]` evidence + constraint-ledger ref | Weekly, or when the anytime-valid gate crosses — never per night |
| Referee → Game | Adopt / refuse verdicts; a refusal is itself written into the refusal stream (a fourth substrate for the RELAM result, or its falsification) | Verdict + gate statistic + refused reason | Per proposal |
| Persistent world → Game | Epoch state: hysteresis state, prior slants, unresolved questions, and the previous day's *actual* `state_post` (written back as `coda` nodes) as the new root's `state_pre` — the fiction starts from the fleet's accumulated condition, not an idealised blank | `world_epoch` record | Per night |
| Game → Persistent world | Committed branch tree + slant log + epoch marker + cached-node hashes | Night-close write | Per night |
| Game → itself (replays) | An **order fingerprint**: the branch-exploration order, GM-signed and written before branches execute, later joined against next-day residual error vectors. Exploration order is a measured variable, not an accident (RELAM applied to the crew) | 128-bit traversal-order hash + per-agent error-delta vector, as Plato tiles | Per run |

## 2. THE FIVE STRONGEST MECHANISMS

**S1. Write separation + provenance-typed everything.** (MiMo, DeepSeek, Hy4
converged independently.) Three disjoint write capabilities over the tree:
the GAME writes `predictions`, `ruling`, `dice`; the REAL-DAY RUNNER writes
`scoring` and the real reference; the ESTIMATOR writes only its own view
fields. No principal holds two. Every record carries `source ∈ {game, real,
estimator}`; profile updaters query `source == real` by hard gate; Plato
provenance is a mandatory query parameter with default `{real}`, not a
filter a caller can forget. This is the load-bearing defence: most other
failure modes become *detectable* iff this one holds.

**S2. Capability cells + dependency hash + drift-based staleness.** (MiMo.)
A profile is not a blob but a map of cells `(agent_id, task_class)` →
{base rate, error distribution, stall signature, refusal rate, n scored
pairs}. Node identity is content-addressed over `cell_hash`,
`rules_version`, `state_pre_hash`, `approach_path_hash`, and
`behaviour_epoch_id` — so a reset or a path change invalidates downstream
cache *even when the state vector looks identical*, which is exactly the
RELAM trap. Cache invalidation is driven by measured drift
(|rate_now − rate_at_snapshot| / pooled std; bands at 0.5 and 1.0), never by
wall-clock age: a stable cell is reusable indefinitely, a moved cell
re-rolls. Replays log `hit_ratio` with an abort rule (< 0.35 =
`replay_not_cheap`) so "replays cost a fraction" is a measurement, not a
slogan. Cells are only created when they can accumulate ≥20 scored pairs in
14 days, else folded into the parent class.

**S3. In-game t-minus as branch physics.** (Hy4, MiMo, Seed-pro B.) Every
branch carries `t_minus_game = margin / error-accumulation rate`, where the
margin comes from the counted refusal stream and the rate from the acting
agent's measured error distribution accumulated *along the branch path*
(error, not node count). A branch whose t-minus drops below one tick is
pruned before expansion — the game stops spending its night on trajectories
the real agent would have stalled out of before arriving. The scored pair is
`(predicted stall_tminus, observed stall_tminus)`: the quantity that
transfers across substrates and that the real system actually violates.

**S4. Slant quarantine.** (MiMo, Seed-pro A in corrected form, DeepSeek.)
A slant marks its node `counterfactual`, permanently: slanted nodes may be
reused for *structure* (topology, question discovery) but never enter
estimator pair construction or profile measurement. Slant budget ≤20% of
nodes per play. Slant *targets* come from the referee's list of
highest-uncertainty cells, not GM discretion. Each slant is itself scored as
a prediction ("this region was untested and worth entering"). And the slant
*distribution* is a first-class audited object: pre- and post-slant branch
weights are logged, and the distribution must behave as a martingale under
the referee — a GM that systematically shifts weight one way trips the gate.

**S5. The referee holds both the brake and the blind control.** (MiMo,
DeepSeek, Seed-code, Hy4.) Two referee-owned instruments on separate
silicon, neither editable by the learner/estimator:
(a) A three-tier circuit breaker driven by anytime-valid e-processes *per
cell* (coverage, signed error, refusal-delta — refusal-delta is the earliest
detector: binary, high-frequency, moves before durations do). Tier 1 zeroes
a cell's game weight to advisory; Tier 2 stops game-row ingestion play-wide;
Tier 3 archives the output as `non_evidence` and can revoke the GM's slant
privilege. Recovery requires N consecutive passing *real* pairs, never
elapsed time.
(b) A prediction-blind control lane: ≥10% of real dispatches run *without*
tree access, estimator scored separately per lane, the fraction itself held
as a referee invariant. This is the only known detector for failure mode D1
below, and it is precisely the component a well-meaning operator will try to
remove as "wasted" dispatches — which is why the referee, not the operator's
convenience, holds it.

Supporting formalisation (Seed-code): a profile typed as finite sets/maps
makes move legality *decidable* at move time (action ∈ capability set,
condition ∈ stall set, t-minus > 0, no inviolable-constraint violation), and
the dream/referee mapping is exact — game branches are Paper-12 *proposals*;
the composite referee (profile gate + tile gate + anytime-valid gate over
scored pairs) disposes; the invariant is that no playing agent's write
domain intersects referee state, profiles, ledger, or gate state. Seed-code
also shows where soundness *necessarily* fails even with perfect legality:
stale hysteresis parameters, fat error tails, incomplete tiles, refusal
lag. Legality is checkable; soundness is a budget of known leaks (see Q6).

## 3. THE THREE MOST DANGEROUS FAILURE MODES

**D1. The self-fulfilling rehearsal — the estimator learns the game, not
the work.** (DeepSeek's ranked #1, and the panel's sharpest single result.)
Tomorrow's crew reads tonight's tree — that is the tree's purpose — so the
"real" side of every game-vs-real pair is conditioned on the prediction.
The tree predicts a 22-minute stall; the crew pre-warms; the stall lands at
8; the estimator learns "faster than predicted"; the next prediction drops;
the crew adapts harder. Prediction error falls, confidence rises, the tree
is followed more closely — every dashboard is green while the estimator fits
the crew's *response to predictions* instead of the work. It is the only
failure mode that improves all of its own observables. Signature: error on
tree-reading crews falls while error on a blind control crew is flat or
rising, and actual-duration variance *between* the two crews grows. Defence:
S5(b), made non-removable.

**D2. Provenance collapse — the system trains on its own dreams.** (DeepSeek
×3, and demonstrated live by this panel: the lead divergence seat's own
output proposed, three separate times, that game artefacts carry *no
simulation flag* — unflagged T-minus packets, an unflagged referee gate,
fiction and reality in one append-only log with "no distinction stored".
The failure mode is not hypothetical; it is the path of least resistance,
suggested by a strong model within one hour of the system's conception.)
Mechanisms: fiction outcomes tighten profile intervals without any real
dispatch count rising; fiction refusals circularly reinforce "can't do"
flags that are then never probed; cached replay nodes resample the original
GM's blind spots while being scored as independent samples (cache keys must
include profile hash + slant vector, and cache-hit replays are tagged
`derived` and down-weighted). Signature: confidence rising faster than
evidence; fiction-refusal rates exceeding real refusal rates and widening;
replay prediction variance lower than first-play variance unexplained by
the branch change. Defence: S1, plus a boundary-probe quota — every session
includes at least one branch where an agent attempts what its profile says
it can't, slant logged as `probe`, so the boundary model cannot become a
closed loop of self-confirming fiction.

**D3. GM capture through the slant distribution.** (DeepSeek, Hy4.) The GM
is an agent with its own incentives: sessions should terminate, trees should
look useful, its own predictions should score well. Slanting toward
finishable branches serves all three. Each slant is logged — but the GM
chooses the *distribution* the slants are drawn from, and an un-audited
distribution is an un-audited world-model: slant against hardware branches
nightly and the GM's prior "agents stall on hardware" is never corrected,
because the branches that would correct it are never played. The tree
quietly becomes one model's picture of the fleet. Signature: slant rate per
branch type non-uniform and drifting monotonically across sessions; the GM's
own prediction accuracy improving on exactly the branch types it slants
against (it is predicting its own slants). Defence: S4 — targets from the
referee's uncertainty list, budget cap, martingale audit of the slant
distribution.

## 4. KILLED IN SYNTHESIS (and why)

- **Unflagged interleaving of game decisions into the production Jacquard
  queue** (Seed-pro A): violates Jacquard's never-stall-a-lane invariant and
  launders fiction into the real decision stream. Replaced by Hy4's shadow
  queue (map, above).
- **"No distinction stored between fiction and reality"** in the persistent
  world log (Seed-pro A): this is D2 stated as a feature. Persistence is
  kept (epoch state, coda write-back); provenance erasure is not.
- **GM-invented slants drawn from the refusal stream with the GM choosing
  content** (Seed-pro A, half-kept): the refusal stream as a slant *source*
  survives in corrected form (S4: targets from the referee's uncertainty
  list, content = the boundary's measured parameters, GM chooses neither).
- **Every precise number in the Seed-pro returns** (">70% of compute",
  "2.1x–2.7x error", "3x more likely", "40% of branches", kill-test
  thresholds of 12% / 15% / 18% / 25%): invented in the seat, measured
  nowhere. The mechanisms were kept where they survived on structure; the
  numbers were discarded. Any threshold adopted into the spec must come from
  the ledger or be marked as a guess. This is itself a finding about running
  creative panels on this material: divergence seats will manufacture
  quantitative confidence, and the synthesis step is where it has to die.
- **Best-branch-only estimator training** (Seed-code) in its strong form:
  training only on the branch reality matched discards the foreclosed
  siblings. Kept in weakened form — traversed path trains rates; siblings
  enter as censored observations (Hy4), never as misses and never as hits.

## 5. OPEN QUESTIONS FOR THE DESIGN LANE (2026-12-27-game-night.md)

Q1. **Scoring rule.** Spec §6 scores predictions on the path reality took.
Does it adopt censored-sibling scoring (foreclosed branches as censored
observations, handled by the anytime-valid gate)? Without it the estimator
never learns to discriminate at branch points — winner-take-all scoring.
Q2. **Tree store ownership.** The spec names the tree as an output format
but not a store. MiMo's case for a dedicated append-only tree store (tiles
immutable → cannot hold scoring state; ledger rows 1:1 → cannot hold
branches) is strong. Decide before implementation; dual-writing without a
single source of truth is the failure mode.
Q3. **Slant budget and audit.** Spec §4/R3 constrain slant *purpose* but set
no budget, no targeting rule, and no distribution audit. Adopt S4 (≤20%,
referee-list targets, martingale audit) or state why GM discretion is safe
against D3.
Q4. **Control lane.** Spec §6's success metric compares game rows against
dispatcher header predictions on comparable work — but both sides of that
comparison can be performed by crews who read the tree. Without a
prediction-blind control lane (S5b), §6 cannot distinguish "game night
teaches the work" from D1. Does the spec add the lane, and who holds the
fraction?
Q5. **Breaker ownership.** The spec has a pre-stated retirement metric at
n=5 but no in-flight circuit breaker. Who can declare game output
`non_evidence` mid-stream, on what statistic, and what is the recovery
condition — passing real pairs, or time?
Q6. **Known-unsoundness list.** Seed-code's four necessary soundness leaks
(stale hysteresis parameters, fat error tails, tile incompleteness, refusal
lag): which does §3 accept as priced-in, and should the spec carry the list
explicitly so a seat playing legally knows where legality stops implying
possibility?
Q7. **Persistence depth.** Panel split: full Erised persistence with
accruing reputations/debts (Seed-pro A) vs epoch-state-only persistence —
hysteresis state, prior slants, coda (Hy4/MiMo). The strong form's
corruption mode is fictional grudges entering the estimator as data. The
spec currently loads "the scenario seed" nightly; rule on how much world
carries over.
Q8. **Game-refusal weighting.** Seed-pro B proposes
`game_weight = 1 / (1 + slants applied before the refusal)`. Spec §6 weights
game rows below real rows globally but has no per-refusal weighting. Adopt,
modify, or reject — with the D2 circularity guard (fiction refusals are
rehearsal data, never boundary evidence) stated either way.

*End of synthesis. Panel raw outputs and this note's §4 disagree in places
on purpose: §4 records what the synthesis killed and why, so a future seat
does not have to re-derive it.*
