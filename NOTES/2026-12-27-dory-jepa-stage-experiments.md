# Dory + JEPA + decision-model stage experiments — the anti-GAN, evolution, recursive games

Filed 2026-12-27 (Muse lane, Casey direction 17:06–17:14 AKST, four tranches).
Companion records: `2026-12-27-game-night.md` (the spec),
`2026-12-27-game-night-as-engineering.md` (fiction-first engineering),
`2026-12-27-estimation-protocol.md` (dispatch headers, ledger, coach profiles),
`2026-12-27-season-loan.md` (up-front commitment economics),
`2026-12-27-the-stage.md` (SuperInstance/stage — the theatre this runs on).

Dispatch header for the work that produced this note:
SIZE L · DRIVER: Dory's inputs were still landing while the design was
written — the design must not block on them, and didn't.

---

## 1. THE ANTI-GAN, AS MECHANISM

A GAN minimises a goal-loss against a discriminator: generator and critic
locked on one scalar, the goal fixed in advance. This system has **no
goal-loss**. Nobody is optimising a target. Instead:

- Seats **propose structures** — scenes, branches, mechanisms, designs.
- Other seats **inhabit and extend** them: play them, break them, grow the
  branch nobody took.
- **Selection pressure is scored interest/structure**: what survives is
  what survives *contact* — with the estimation ledger (did its
  predictions land?), with the referee (did it refuse cleanly?), with
  reality (did the real run score it earned?). Interest is not applause;
  it is a prediction that a structure will keep paying, and like every
  prediction here it gets scored.

The named failure mode: **novelty-chasing drift**. Interest without the
ledger is just wandering — a system that rewards "interesting" with no
scoring is a screensaver with good taste. The grounding rules of game
night (sheets bind, dice are measured, slants are logged, predictions
attach to branches and get scored) are precisely what make this an
anti-GAN rather than a screensaver: the generator is unconstrained in
what it may propose and fully constrained in what it may claim.

Roles that only exist because there is no goal-loss:

- **Dory** (looped deliberation): a seat whose *depth of thought* is a
  dial, not a fixed cost — see E-DORY-K.
- **Decision models** (ternary abstention, tiny companions): seats with
  deliberately tiny vocabularies — they shape a tree by what they refuse
  to say — see E-DECISION-ROLES.
- **JEPA models** (I-JEPA / V-JEPA 2 embeddings + the intuition judge on
  Thor's jev-rack, :8077): not players at all — a *sensor*. They feel
  the shape of a branch without reading it — see E-JEPA-SENSOR.

## 2. NOT GENERATION — EVOLUTION

The method is not next-token generation, not next-idea generation, not
diffusion. It is the **evolution of an idea**, and all three operators
are present and recorded:

- **VARIATION** — branches. Every fork in the tree is a variant; a replay
  with one change is a point mutation with the parent preserved.
- **SELECTION** — scoring against reality + earned moments. Fitness is
  measured, not vibes: a branch's predictions meet the real run, and the
  score is written back where anyone can audit it.
- **INHERITANCE** — replays and sub-games start from earned moments and
  recorded tapes. Descendants literally inherit the parent's state: the
  tape, the tree, the ledger position, the slants already paid for.

Generation methods produce a **sample**. This produces a **lineage** —
and a lineage can be audited back to its ancestors. That auditability is
not bookkeeping; it is the difference between an idea you can trust and
an idea you can only quote.

## 3. TIME, DUAL

Time plays two opposite roles, and the design lives in the paradox:

**(a) First-class inside the story.** Every node carries the first-class
obligation to **estimate the levels beneath it**: how long would the
glossed sub-work take if you had to *hire it done*? A high-level claim is
incomplete until it prices its own depths. This is the estimation
protocol living inside the fiction, per node — the estimation recursion.
A node that cannot price its children is not finished, however good its
prose is.

**(b) Irrelevant outside the story.** The record is not a timeline but a
**space**: zoom out, move past, come back, start from anywhere. The
reader/director time-travels in the story while the story itself remains
bound by time — its seats burn clock, its predictions come due, its
T-minus counts down, all on schedule, indifferent to when anyone reads
it.

Stated plainly, as the design's centre: **time is the most-accounted
quantity inside the system and the least-binding constraint on
navigating it.**

## 4. RECURSIVE GAMES — RESOLUTION IS DECLARED, GAPS ARE HONEST

A game is played at a **high level first** — fast, coarse, whole-arc.
Any stretch the high-level game glossed over can spawn a **sub-game**,
played in parallel or afterwards, at finer grain, whose whole job is
fleshing out that one stretch. Because the record is a branch tree on a
rewindable stage, you can rewind to any fork and play the road not
taken; the sub-games attach back to the parent production's nodes as
fleshed-out subtrees, until the picture is comprehensive: **every
important fork has been walked at SOME level of detail, and the level
is declared per node.** A node knows its own resolution, and a coarse
node with no sub-game is an honest gap, not a hidden one.

Design consequences:

1. **Sub-game linkage format.** A sub-game declares, in its production
   header: `PARENT: <production-name>`, `PARENT NODE: <node id>`,
   `RESOLUTION: <level>` (level 0 = whole-arc coarse; each deeper level
   is one grain finer). The parent tree's node carries the reciprocal
   pointer: `SUBGAME: <production-name>` once played. Neither side is
   optional — an unlinked sub-game is an orphan production, and a node
   claiming a sub-game that doesn't exist is a fabrication.
2. **The gloss detector.** A game marks its own glossed stretches: when
   play skips detail, the GM declares **GLOSS** at that node
   (`GLOSS: <what was skipped, one line>` in the node body). Gloss is
   detected by the GM in the act of skipping, not reconstructed later —
   a gloss nobody declared is exactly the hidden gap this section
   exists to prevent. Slants and gloss are cousins: both are logged,
   both are promises to return.
3. **The budget rule.** Sub-games are how wait-time conversion spends
   itself (game-night spec §15): a glossed node in one production is
   the next game night's **cheapest scenario seed** — the scenario is
   already framed, the cast already sheeted, the open question already
   named. Filling gloss is the default spend for idle capacity before
   any new whole-arc game is seeded.
4. **Recursion depth discipline.** Sub-games of sub-games are allowed;
   each level is coarser-to-finer, never the reverse (a sub-game played
   *coarser* than its parent is a summary, and summaries live in scenes,
   not in sub-games). The tree records depth, so a reader can collapse
   and expand resolution like a map zoom — and the zoom level they are
   looking at is always visible, never implied.

## 5. STAGE SCHEMA EXTENSION PROPOSAL (for the stage lane; this note proposes, the stage repo owns its schema)

Proposed additions to SuperInstance/stage `SCHEMA.md`, motivated by §4:

- **Node grammar (§4 of the schema):** add three optional node fields —
  `RESOLUTION: <level>`, `GLOSS: <one line>` (absent = the node claims
  full detail at its resolution), `SUBGAME: <production-name>` (present
  once a finer game has been played beneath this node).
- **Witness marks (§8 of this note):** at every `BRANCH` line, require
  a witness mark for **every** branch, played or not:
  `WITNESS: <branch id> {direction, est. cost (time/mana), played: bool, passed-because}`.
  An unexplored branch without a mark is a schema violation, because
  it is indistinguishable from an unconsidered one.
- **Seeds (§10 of this note):** add `seed` as a recorded field on every
  tape line and `--seed` as a replay parameter alongside `--change`.
  A seed-sweep replay (same moment, N seeds) should be a single stage
  command, since it is the farm's default first exploration. Add
  **oscillating-seed runs** as a distinct run type for decision models
  (§10 item 11): the run header declares the oscillation rate, and the
  tape records the verdict waveform, not just verdicts — duty cycle
  and jitter at a point are the margin and fragility readings the
  director actually consumes.
- **Production header:** add `PARENT:`, `PARENT NODE:`, `RESOLUTION:`
  as the sub-game linkage fields of §4.1. A production with a `PARENT:`
  line is a sub-game; without one, a root game.
- **Depth rule:** a production's `RESOLUTION` must be strictly finer
  (numerically greater) than its parent's. The stage tool could enforce
  this at freeze time the way it enforces tape append-only — proposed,
  not required for v0.1.
- Nothing else changes: moments, tape, earned, farm semantics all carry
  down the recursion unchanged. A sub-game is a production; that is the
  whole trick.

## 6. THE RESOURCE MODEL — HP IS TIME, MANA IS WILLINGNESS TO PAY

Character sheets carry two bars, and they are not symmetric. **Hit
points are time**: a seat's HP bar is its remaining time in the
production, and it depletes whether the seat acts well or not — time
passes, T-minus counts down, the clock running out *is* the death
approaching; damage is time burned faster than the work is landing, and
the GM watches HP because the GM is the one who must know when a seat
dies. **Mana is what you're willing to pay**: the chosen spend — model
tier is a mana decision (an expensive tier instead of a cheap one is the
same action cast at higher cost and higher power), the token budget is
the mana pool, and mana depletes *only* by the seat's own choice of how
expensively to act, so the seat manages its own mana and answers for
its spell selection. Both bars are declared on the sheet, visible under
the grounding rules, and binding: a seat at zero HP is out of the
production however much mana it has left, and a seat out of mana casts
nothing however much time remains. The estimator therefore learns two
curves per seat — its burn rate against the clock, and its spend
choices under pressure — because a seat's play under low HP (hurrying,
glossing, skipping verification) is observably different from its play
under low mana (cheaper tiers, terser calls), and predictions that
don't know which bar is low are pricing the wrong death.

## 7. THE CONTRACTOR'S TRIANGLE — DECLARE WHICH VERTEX YOU'RE SACRIFICING

Better / faster / cheaper — pick two, and you usually only get **one**
unless the guy's really good. For this corpus it is mechanism, not
proverb:

1. **Declaration.** Every production and every dispatch declares its
   triangle position up front in the dispatch header, next to SIZE /
   predicted duration / check-in. An undeclared triangle is an unpriced
   job. **Correction to the geometry (Casey, 17:16): the triangle is
   NOT a digital three-way chooser.** Better/faster/cheaper is a vast
   continuous spectrum that you *nudge* as you go — model tier, loop
   count, parallelism, check-in cadence are all dials on the same
   surface. So the header declares a **region** of the spectrum plus
   the **nudge policy** (which dial moves first when reality deviates),
   not a vertex pair. The pick-two language below survives only as the
   coarse first approximation a region is named by.
2. **Conditioning.** The estimator tracks triangle performance per seat:
   which vertex a seat sacrifices *under pressure* is a coach-profile
   fact (some seats protect quality and bleed time; some protect the
   clock and bleed quality). Predictions must be conditioned on the
   declared triangle — a faster+cheaper estimate and a better+faster
   estimate for the same task are different distributions, and quoting
   one when the header declared the other is a scoring error, not a
   rounding error.
3. **The earned exception.** A seat with a long in-band ledger may claim
   two vertices reliably and occasionally deliver the third as
   **surplus** — never as the plan. Claiming all three in a header is
   the tell of an uncalibrated seat; the GM treats a three-vertex claim
   the way the ledger treats a slant: allowed, logged, scored harder.
4. **Seat triangle homes.** Every seat also has a *natural* triangle
   position — its **home region**: the region of the spectrum where its
   surface is densest with evidence — and the fleet's are already
   visible: frontier cloud models (best Google/OpenAI class) live
   toward **better + faster**, never cheaper; Thor's local models live
   toward **better + cheaper** *eventually* (quality parity given
   time), never faster; ZAI seats live toward **faster + cheaper** with
   passable-for-a-demo quality, never the best. Mechanism: (a) each
   seat's coach profile carries its home region, declared from
   experience and then **verified against the ledger** — a home is a
   hypothesis the ledger confirms or moves; (b) dispatch is choosing
   the seat whose home matches the job's declared region, and
   assigning *against* home is a priced decision — you can have Thor's
   quality at frontier speed only by paying frontier mana; the
   spectrum doesn't bend, you just move seats; (c) the **demo rule**:
   for a quick class demonstration, fast+cheap/passable is the
   *correct* region, not a compromise — quality beyond the audience's
   need is waste. The estimator therefore records **fit to declared
   need**, not raw quality, so a ZAI demo that lands its demonstration
   scores as a success, not a lesser result.
5. **The surface is the product.** Each seat × task-class has a
   continuous surface — quality, time, and cost trade-offs across its
   dial settings. The game's job is **cheap surface-mapping**: each
   branch samples a point; rewinds and accelerations (fast-forward at
   profile rates) refine the estimate surface at token prices far below
   running the real job at that point — so everyone gets better and
   better at estimating what it would look like, how long, and what it
   would cost, at *any* seat. The **director's final cut** is then a
   chosen operating point on a measured surface, not a guess: the game
   exists so the cut is informed. Nudging mid-run is a director power,
   and the nudge is logged — a nudge is a small slant on the operating
   point. And the estimator's real product is the surface itself: per
   seat, per task class, with confidence that thickens where games and
   real runs have sampled and honestly thins where they haven't.

## 8. WITNESS MARKS — THE TREE'S NEGATIVE SPACE IS DATA

Every branch — **including the ones never played** — leaves a witness
mark of what was possible in that direction: the fork existed, its
estimated price (time / mana) was recorded, and the reason it was
passed by. A later director, spending attention — electricity — in that
direction sometime, navigates by the witness marks instead of
re-discovering the fork. Schema consequence (proposed in §5): a branch
point must record **all** its branches as witness marks, played or not,
each with `{direction, estimated cost, played: bool, passed-because}`.
An unexplored direction with no mark is indistinguishable from an
unconsidered one — the mark is what makes "we saw it and chose not to"
different from "we never looked". A passed branch is a kind of **soft
refusal**, and belongs to the same family as the refusal stream: the
system learns as much from what it declined, at what price, as from
what it did. And witness marks are what a reader of the tree browses —
the marks are the invitation: every passed fork is a door left
labelled for whoever comes next.

## 9. THE EXPERIMENTS

### E-DORY-K — loop count as a character-sheet stat

- **Setup.** The same stage scene, played by Dory at loop count k=1 and
  k=4, the loop count declared in the cast sheet like any other stat
  (`LOOP COUNT: 1` / `LOOP COUNT: 4`). Everything else — scene, sheets,
  dice — held constant.
- **Claim.** Deliberation depth measurably changes branch quality:
  predictions filed by the k=4 seat score better (calibration +
  stall-point hits, stage scoring rules) than the k=1 seat's, on the
  same scene.
- **Kill criterion.** If, across ≥3 scenes, k=4's scored prediction
  quality is not distinguishably better than k=1's (within noise of the
  scoring), loop count is not a sheet stat — it's a cost centre — and
  E-DORY-K dies. (This is one experiment serving two programmes: it is
  also the dory-seedpicker K-question, asked on the stage instead of
  the lattice.)
- **Status.** Designed; runnable the moment a Dory GGUF is served by the
  fixed llama.cpp build (§11 below).

### E-JEPA-SENSOR — the judge/embeddings as the stage's structure sensor

- **Setup.** Score branch nodes of an existing production with the
  jev-rack: the intuition judge (semantic coherence of the node's
  stated structure) and, when loaded, JEPA embedding geometry
  (inter-node distances in embedding space as a coherence proxy).
  Sensor scores are recorded as data *about* the production, never as
  play *in* it.
- **Claim.** Sensor scores predict which branches later score as
  **earned**: nodes the sensor rates structurally coherent are
  disproportionately the nodes whose predictions land and whose moments
  get earned tags.
- **Kill criterion.** If sensor scores show no ranking agreement with
  earned/not-earned outcomes beyond chance on a production with enough
  scored nodes (pre-state n before claiming anything; the §12 smoke
  below is explicitly *not* that n), the sensor is decoration and
  E-JEPA-SENSOR dies.
- **Status.** Smoke run done — §12 below.

### E-DECISION-ROLES — a seat that may only speak in four signals

- **Setup.** Cast a decision model (the ProArt ternary-abstention head,
  or a tiny-companion build) as a seat whose entire vocabulary inside
  the game is paper 11's four signals: **allow** (silent), **refuse**
  (with certificate), **warn** (t-minus), **snap** (correction). It
  sees proposals before commit, like its real job; it may not argue,
  explain, or propose.
- **Claim.** A constrained-vocabulary seat changes the tree's shape:
  branches get pruned earlier, predictions get filed closer to branch
  points (where the companion's warns cluster), and the tree carries
  fewer unexplored NO-PARTITION-style holes — measurable as tree
  statistics against a companion-less control play of the same scene.
- **Kill criterion.** If the with-companion and control trees are
  statistically indistinguishable in shape (branch factor, gloss count,
  prediction placement), the companion seat is theatre and
  E-DECISION-ROLES dies.

## 10. SEEDS AS A REPLAY DIMENSION — AN ARRAY OF INTELLIGENCE

Our seed science (paper 10: a seed is a point in a geometric constraint
space; seed choice IS the policy) plugs directly into the stage.
Replay a moment **looking at seeds** — same moment, same cast,
different seed — and you get different responses from decision models,
text models, any model class, cheaply and exactly: the tape makes the
seed a recorded input, so a seed-sweep is a *designed* variation, not
noise. An **array** of seeded runs is an array of intelligence: like a
phased array, many individually-simple responses combine into
higher-order thinking no single run has. The director reads the
**array** — its spread, its consensus regions, its outliers — rather
than any one run, and the final cut is made from the array's shape.

Design consequences:

1. **Seed is a first-class replay parameter** (stage schema proposal,
   §5): `replay --seed`, and the seed recorded on every tape line. A
   tape line without its seed is not exactly reproducible, however full
   its IO.
2. **The seed-sweep is the farm's cheapest variation operator** —
   cheaper than changing seats or parameters — so it is the **default
   first exploration at any fork**, before costlier variations are
   bought. Variation has a price ladder; seeds are its bottom rung.
3. **The estimator learns per-seed-region behaviour.** Seed space has
   geometry (paper 10's continuity result: r = 0.706 in the synthetic
   world; weaker but real on the real family per the H2 run), so
   neighbouring seeds should behave neighbouring-ly — and where they
   **don't** is itself a finding: a discontinuity in seed space is a
   witness mark (§8) with coordinates.
4. **The honest bound, from today's own record:** H2 **died** on the
   real csi-snap family — the learned picker finished below random.
   The array method must not assume seed geometry transfers. Each
   family's seed geometry is measured on its own stage runs, and the
   array is read with *that family's* measured continuity, not the
   synthetic one. An array read through borrowed geometry is a
   screensaver (§1) with better math.
5. **Seed-variance is a sturdiness meter.** The spread of a seed-array
   is not just information — it is a *measurement of the answer
   itself*. If seeded replays of the same moment vary in substance,
   there isn't much sturdiness under that answer in the model's
   thinking — it was just the words that happened to get picked at
   some choice. If the answers stay close with only surface-level
   changes, the underlying logic is durable and more likely true.
   Mechanism: **sturdiness = semantic stability under seed
   perturbation**, measured in embedding space — the jev-rack
   structure sensor (E-JEPA-SENSOR) is the natural instrument.
   Separate surface distance from semantic distance: high surface
   variance + low semantic variance = **DURABLE**; high semantic
   variance = **FRAGILE**, whatever the single run's confidence
   sounded like.
6. **A fragile reading is a witness mark + a gloss trigger.** The fork
   gets a sub-game (§4), because the array just showed the thinking
   there is thin. Sturdiness scores attach to branch predictions in
   the ledger: a prediction from a sturdy region scores differently
   from one out of a fragile region — the estimator weights by
   *measured* sturdiness, not by the seat's self-reported confidence.
7. **The inverse trap: a rut is not durability.** Stability can also
   mean the model is stuck in an attractor — a cliché it returns to
   under every seed. Distinguish durable logic from a rut by
   perturbing the **premises**, not just the seed: durable logic moves
   when premises move; a rut doesn't. Both tests — seed perturbation
   and premise perturbation — belong to any sturdiness claim; either
   one alone can lie.
8. **Assumption excavation — the array's deepest use.** Cross-*model*
   agreement and cross-*seed* agreement are different instruments.
   Many models giving the same answer tells you about shared training
   and consensus. **One model under many seeds tells you about the
   seed — and about what the model didn't say: its assumptions.** The
   invariant core of a seed array — what no seed ever varies,
   questions, or even mentions — is the model's tacit assumption set,
   made visible as data: diff the array, and the parts that never move
   are the premises the model smuggled in. Mechanism: (a) assumption
   excavation is a defined stage operation — run the array, extract
   the invariant core, write the assumptions out as explicit
   **cast-sheet amendments**. An assumption excavated is an assumption
   that can now be refused, priced, or branched on: it enters the
   constraint stack as a *declared* constraint instead of an invisible
   one. (b) This is the practical instrument for the programme's oldest
   open problem — **the feasible set is not the declared set**: the
   undeclared constraints live exactly here, in what a model's array
   never varies. The UFC detector watches behaviour; the array reads
   the model's own unspoken declared-set directly. (c) Cross-check
   rule: an "assumption" that also survives premise-perturbation (the
   rut test, item 7) graduates from *assumption* to *suspected
   attractor* — and the two categories stay separate in the record,
   because they demand opposite responses: an assumption gets declared
   and priced; an attractor gets broken or routed around.
9. **Named application — decision models: a seed sweep maps the
   boundary.** The seeds where the verdict flips trace where the
   boundary actually is, and the density of flips near an operating
   point **is** the margin — the tiny-companion's distance-to-boundary,
   measured empirically instead of computed. A decision sturdy across
   seeds at the operating point is a decision *with* margin; one that
   flips under seed jitter is already at the boundary, whatever its
   confidence said. Excavation applies too: what a decision model
   never varies across seeds is its tacit policy.
10. **Named application — images: the contact sheet becomes a
    measurement.** Diffusion models are native seed-array machines —
    same prompt, many seeds is already how everybody works. Read with
    the array instruments: semantic stability across seeds separates
    what the **prompt** determined from what the model **assumed** —
    the invariant core of an image array is the model's visual
    assumptions about the scene (the unrequested objects, layouts, and
    styles it always adds). Surface variance with semantic stability =
    a well-specified prompt; semantic variance = an underspecified
    prompt, and the array shows exactly **which** parts are
    underspecified — the parts that wander. Runnable today on the
    Thor's image studio at zero marginal cost.
11. **The decision-model special case, sharpened: speed changes the
    instrument.** Decision models generate *very* fast, and at high
    seed-oscillation rates you stop sampling answers and start
    **sampling the decision itself**: oscillate the seed fast enough
    and the decision becomes a signal with measurable transfer
    behaviour — where it flips, how sharply, with what **hysteresis**
    (relam applies: sweep the seed up and down and the flip points may
    not coincide). The imports from signal practice are mechanisms,
    not metaphors. **Dithering**: deliberate seed noise reveals
    sub-threshold structure a clean input hides — stochastic
    resonance; a boundary too fine to see statically becomes visible
    under oscillation. **Nyquist discipline**: the seed-sample rate
    must exceed the decision's variation rate across the input region,
    or the boundary map aliases and lies — stated plainly, an
    under-sampled sweep produces a confident, wrong map. **Oscilloscope
    reading**: the director doesn't read verdicts, they read the
    waveform — duty cycle near a point is the local margin, jitter is
    fragility. Consequence: for decision models the array is not a
    batch, it's a **probe signal** — and the stage should support
    oscillating-seed runs as a distinct run type with rate as a
    declared parameter (schema proposal, §5).
12. **The chirp refinement: not random jitter — a designed sweep.**
    Advanced sonar doesn't ping at one frequency or noise at random;
    it sweeps a designed waveform across a band and compresses the
    returns by matched filtering, buying resolution from the sweep's
    **bandwidth** rather than from raw power or sample count. The
    decision-model version: an oscillating-seed run should be a
    **designed sweep** — declared start/end, rate, waveform (linear or
    log chirp across the seed or input dimension under probe) — and
    the returns correlated against the known sweep to reconstruct a
    high-resolution boundary profile from individually cheap samples.
    Consequences: (1) **resolution is a function of sweep bandwidth** —
    a narrow seed neighbourhood gives a blurry boundary no matter how
    many samples you take; widen the band before raising the rate.
    (2) The chirp is **repeatable and comparable across models** — the
    same chirp played into different decision models yields directly
    comparable return profiles: a standard probe signal for the
    fleet's decision seats, a test tone for audio gear. (3) **Chirp +
    hysteresis**: sweep up and sweep down are different chirps and
    both are recorded — the up/down return asymmetry is the relam gap
    in miniature, measurable in milliseconds on a fast decision model.
13. **The question battery — the chirp's standard payload.** Set a
    decision model on a fixed battery (~100 questions in a domain) and
    oscillate the seeds while new information comes in; the answers
    change, and the **pattern of changes is the instrument**. What it
    reveals is the underlying **values** behind the decisions, located:
    which questions flip together (they share a load-bearing value),
    which never flip (the excavated assumptions again, now
    per-question), which flip only when specific information arrives
    (their value is information-gated), and the trade-off structure
    (when question A's answer moves, B's counter-moves — the values
    are priced against each other). Mechanism: (1) the battery is a
    **fixed, versioned probe instrument** per domain — same 100
    questions, chirped on a cadence; comparability across time and
    across models comes from the battery never silently changing, and
    a battery revision is a *new instrument* (old results stay
    readable against the old one). (2) Analysis is **factorial**:
    flip-correlation across the battery recovers the value factors —
    the model's value structure as measured data, filed next to its
    cast sheet. (3) **Longitudinal**: re-chirping the same battery
    over weeks makes **value drift** a measurable quantity — and
    connects to the memory-audit problem: a seat whose value factors
    drift without a corresponding ledger event is domesticating in
    public. (4) The battery is domain work, not free: the 100
    questions must span the domain's real decision tensions, and
    building one is itself an M2/M3 game-night session — the fleet
    plays the battery before the battery plays the fleet.

**Closing generalisation — diffusion, more generally, really.** The
array instruments (sturdiness meter, assumption excavation, boundary
mapping) are not about image models or even about diffusion-the-
architecture: they apply to **any seeded stochastic refinement
process** — diffusion in every modality (image, video, the diffusion
language models in our own comparison work), seeded samplers, MCMC
chains, our own constraint-diffusion. Wherever a process refines noise
toward structure under a seed, the seed-array separates what the
**input** determined from what the process's **prior** assumed: the
invariant core across seeds is the prior made visible, and the
wandering parts are where the input underdetermined the output. Text
sampling is the special case (temperature is a crude diffusion);
diffusion is the general case because its refinement is explicit,
step-wise, and interruptible — **you can read the array
mid-refinement and watch assumptions form**, which no autoregressive
run lets you do. That mid-refinement reading is diffusion's unique
gift to the method.

## 11. PART 1 — DORY BUILD: DIAGNOSIS AND STATE

The llama.cpp PR #32766 build's configure failure, from
`~/dory2-lab/build.log` on Thor: `enable_language(CUDA)` failed with
**"No CMAKE_CUDA_COMPILER could be found"** — the CUDA toolkit headers
were found (`/usr/local/cuda`, 13.2.86) but `nvcc` was not on PATH and
`CUDACXX` was unset, so CMake could not identify the CUDA compiler.
**Fix: `CUDACXX=/usr/local/cuda/bin/nvcc`.** A rebuild with that fix
(`rebuild2`, 15:43 AKST) completed: log ends **BUILD-DONE**,
`llama.cpp/build-dory2/bin/llama-server` exists, runs (`--version`
answers), and `libllama.so` carries `llama_model_dory2` symbols — the
PR's architecture is in the binary. Both model drops have also landed
(GGUF BF16 single file; NVFP4 two shards + tokenizer). Verified
2026-12-27 ~17:10 AKST by direct inspection; no rebuild was needed from
this lane, and neither the download queues nor the Coder-Next blob
store were touched.

## 12. PART 3 — E-JEPA-SENSOR SMOKE (n tiny; a smoke result, not a finding)

Run 2026-12-27 ~17:15 AKST against the live jev-rack on Thor. Sensor
arm available: the intuition judge only — `/health` reported
`ijepa: false, vjepa2: false` (weights never loaded), `judge: true`.
Method: each Q2 production node/trunk finding was condensed to a
≤500-char state text (the judge truncates at 500 chars / 64 tokens) and
scored with `POST /judge`, question `"root"` (the served default),
identical conditions for all eight items.

| item | pos | neg | verdict | earned-linked? |
|------|-----|-----|---------|----------------|
| N0 root (a question, not a claim) | 0.167 | 0.550 | lean | no |
| N1A referee absent | 0.695 | 0.119 | settled + | no |
| N1B referee alive, bad link | 0.621 | 0.117 | settled + | no |
| N2A partition, no policy | 0.731 | 0.078 | settled + | **yes** (scene-2 catch) |
| N2B partition + send-log fix | **0.881** | 0.024 | settled + | **yes** |
| T1 claim (b) unevaluable | 0.708 | 0.111 | settled + | **yes** (scene-3 catch) |
| T2 send-log should be protocol | 0.796 | 0.057 | settled + | **yes** |
| T3 no outage policy | 0.640 | 0.098 | settled + | **yes** |

Earned-linked items mean pos ≈ **0.751** (n=5); non-earned mean ≈
**0.494** (n=3) — and the gap is partly an artefact: N0 is a branch
*question*, and the judge (correctly, by its lights) rates a question
as unsettled. The sensor's single highest score went to N2B, the
send-log fix branch — which is also the production's own most-valued
branch (highest replay prediction, 76/100, and the substance of trunk
finding T2). Directionally consistent with the E-JEPA-SENSOR claim on
every comparison available — at n=8 texts from **one** production,
which is a smoke result, not a finding; the kill criterion's pre-stated
n is still owed. Recorded as the stage's second production:
`productions/2026-12-27-jepa-sensor-smoke/` in SuperInstance/stage
(tape = the eight live judge calls, full IO).
