# Cascading perception on the Thor — inventory and synergy map

*2026-12-27. Inventory of the SI-Thor cascading model perception systems,
read against the constraint-native programme's results of 2026-12-26/27.
Sources: github.com/SI-Thor org listing (via gh, 2026-12-27),
SI-Thor/rolling-perception README + repo tree, SI-Thor/thor-fp4,
SI-Thor/ecology-thor, SI-Thor/thor-world, SI-Thor/thor-agent READMEs,
Thor home working dirs (~/foundry, ~/image-studio, ~/jev-rack, ~/csi-snap),
papers-programme papers 02/03/05/08/10/11 and the agent-perception crate.
Status labels are per-claim: MEASURED (hardware), MEASURED-SIM
(simulation), ASSERTED/DESIGNED (written, not run).*

## The SI-Thor org (12 repos, all public)

Perception-relevant: **rolling-perception** (the cascade substrate),
**thor-fp4** (NVFP4 linear layers + dual-path verify + an
escalate-when-unsure cascade inside the layer), **ecology-thor**
(WHY-ledger + attention auction over GPU-seconds/joules/cents),
**thor-world** (world-stream: recipe→glTF compiler, delta channel,
viewer; world-mcp typed doors), **infinigen-thor** (procedural world
generation), **thor-agent** (Forge, the resident session agent),
**thor-portal** (one LAN address for the model services). Not
perception: thor-arena (tank ladder, put away 2026-12-26), builder-ide,
skald, muses-writings, .github.

## What the cascade IS

There are two cascades, built a month apart, never yet wired together.

**Cascade A — the rolling cascade (rolling-perception, Nov 2026).**
A five-stage pipeline — **perceive → decide → direct → refine →
publish** — wired through lock-free SPSC rings on unified memory.
Stages process input as it lands and emit per stage completion; no
stage waits for a batch boundary. Around it:

- **Ingest tier (confluence-watch, slice1):** camera streams are
  diff-gated — only tiles whose content changed are embedded
  (I-JEPA tiles, harbor-watch) — under a per-stream budget in
  embed-seconds, with a tenancy ladder that yields the shared GPU to
  foreign work in defined steps. Verdicts, state and health go to a
  text ledger; a silent stream is reported as *not-reporting, never
  as calm*.
- **Refine tier:** a sheaf-consistency pass over tile embeddings;
  the semantic judge layer (JEV rack, :8077 on the Thor) is
  **advisory only and never gates** — the same advisor-never-gate
  law the constraint-native programme later restated independently.
- **Publish/consume tier:** the ledger + console; Presence (slice2)
  answers spoken questions about the watched scene from the ledger,
  with every factual claim checked against the ledger by
  deterministic code before it is spoken. slice3 is a synthesiser
  holding maintained world state for late readers.
  docs/ARCH-AGENT-COMMUNITY.md generalises this: one rolling percept
  of a shared world, citizens drinking from it at *earned temporal
  resolutions*, System-Two smiths maintaining the repertoire.
- **Adaptive scheduling (rolling-adaptive):** per-lane timing
  self-models (period, jitter, phase) calibrate stagger and gating
  to each sensor's real cadence instead of a fixed frame clock.
- **Intra-layer cascade (thor-fp4):** cheap FP4 path first, dual-path
  verification, escalate when unsure — a cascade inside a single
  layer, with interval certificates on the cheap path.
- **Cross-tier arbiter (ecology-thor):** an attention auction spends
  the box's real currencies (GPU-seconds, joules, cents) under a
  conservation-law WHY-ledger; score ≤ 0 never transacts.

**Cascade B — the constraint-native tiers (Dec 2026, as crates).**
The same shape, rebuilt as small declared-rule components:
sensor-geometry (exact rational orientation, snap sampling, deadband
filtering, lattice quantisation) → csi-snap / deadband-link
(deadband + snap + byte-budget ledger γ+H=C on ESP32-class links) →
agent-perception (the decide stage extracted: perception budget,
deadband, tell, staleness bound, one decision per tick with a ledger)
→ constraint-governor / e-process fleet monitoring → tiny-companion
(a t-minus companion per consumer: margin ÷ error-rate countdown,
refuse-with-certificate, speech on 0.07% of steps in the prototype).

## Measured vs asserted

MEASURED (hardware, Thor): rolling first output 243.5 µs vs batched
2,528.6 µs (**10.39×** earlier, identical work); output checksums
bit-identical across schedules and across x86_64/aarch64; SPSC ring
6.7–11.4M msg/s; cascade proof sweep 1,000,000/1,000,000 frames,
zero drops; 48 h camera soak (26.36 live hours; gated embedding spend
**4.43%** of embedding every frame); diff-gating ≈ half the
embeddings of ungated for the same verdicts. thor-world: byte-identical
builds across Thor and x86 ProArt; 629 B delta for one moved table.
thor-fp4 and ecology-thor carry their own test/bench records
(107 tests; 34 tests + sim profiles).

MEASURED-SIM only: paper 02 snap-on-time (snap beats fixed at equal
budget — tilt error ~0.5×, edge latency 14 ms vs 360 ms, bursty 6.7×
better; *loses* on uniform/smooth); paper 03 splat weave (+2.37 dB
at equal bytes; t-minus must count error, not motion); paper 08
(csi-snap 5.70× byte reduction; deadband-link alarm latency
85.8 s → 2.2 s); agent-perception (reliable tell 0 stale ticks vs
10,611 for fixed-500); paper 11 companion prototype (violations
3,257 → 0, equal budget).

ASSERTED / DESIGNED, NOT RUN: presence V4 interruptible variant
(designed, not built); multi-stream reserved watching pool and
trust-based demotion of miscalibrated streams (specified, partially
built); the agent-community tiering of ARCH-AGENT-COMMUNITY (design
doc); **everything on-device** — no ESP32 or Uno Q measurement exists
yet; Dory/liquid per-tier substrates (below) are queued, not run.

## Where today's machinery plugs in — the synergy points

1. **Deadband/snap at the sensor tier is the diff-gate, formalised.**
   confluence-watch's diff-gate is, by its own README, "a ranker, not
   a separator" with no precision guarantee. Paper 02 + sensor-geometry
   give that gate a declared rule with an exact certificate (max error
   δ/√2) and an equal-budget law for when it wins and loses. The
   cascade's oldest component is the one today's math describes best.
2. **agent-perception IS the decide stage, extracted.** Its scheduler
   law (tell-crossing overrides interval, never budget; staleness
   deadline or RefuseStale) is a drop-in decision rule for the
   cascade's decide stage, which today is the director's gating
   heuristic in rolling-pipeline.
3. **A t-minus companion per tier (paper 11).** Every cascade tier
   already has a budget (embed-seconds per stream, GPU-seconds at
   auction, bytes on the link). The companion pattern — hold the
   declared set as state, count down margin ÷ error-rate, refuse
   with certificate, stay silent inside the deadband — is the same
   holder for all of them, and its training signal is the tier's own
   refusal stream.
4. **Seeded-logic seed spaces for cascade configs.** rolling-adaptive
   already self-models lane period/jitter/phase; stagger, gate
   thresholds and tenancy steps are a configuration space. Paper 10
   showed seed choice is learnable *only* when the space has real
   geometry (continuity r = 0.706 vs 0.024 scrambled) — cascade
   configs are exactly such a space, and dory-seedpicker is the
   running harness for testing a looped picker over it.
5. **E-processes between tiers.** "A silent stream is not-reporting,
   never calm" is an anytime-valid claim stated as a UI rule. Paper
   05's e-processes (false alarm 0.035 under continuous peeking vs
   0.934 for peeked p) are the priced version of that rule: each
   inter-tier stream gets a monitor whose alarm budget is declared,
   not vibes.
6. **Substrates per tier.** Liquid fixed-state (ledger law held:
   ‖x‖ 0.9487 vs 200.17 unconstrained after 100k turns) fits the
   ledger/synthesiser tier, whose state must not grow with stream
   length. Dory-style looped deliberation fits refine/decide, with
   loop count as a compute deadband — spend loops near boundaries,
   one loop in the clear — the same shape as thor-fp4's
   escalate-when-unsure, one tier up. The decide stage is also where
   the commercial decision-model category (SubQ Snap) independently
   landed; our ternary abstention head measured error 0.286 → 0.167
   at 0.509 coverage.
7. **Splat weave is the publish tier's update rule.** thor-world
   already publishes worlds as deltas (629 B for one moved table);
   paper 03's weave (mass budget + error-counting t-minus + origin
   frames + snap) is the update discipline for *dynamic* scenes in
   that channel, and Foundry (~/foundry: seed+params ARE the asset)
   is the generator feeding it.
8. **The Uno Q is the first real Tier-0 node.** Plugged into the
   ProArt 2026-12-27. csi-snap/deadband-link were built for exactly
   this class of node and have only ever run in simulation; the
   board turns paper 08's E1→E3 ladder from a plan into a bench.

## Biggest gaps

- **The two cascades have never run together.** Cascade A lives in
  SI-Thor/rolling-perception (and no working copy was found in the
  Thor's home dir at inventory time — the repo is the record);
  Cascade B lives as crates in the SuperInstance org. No integration
  run — snap-gated ingest feeding agent-perception deciding feeding
  a companion holding the budget — exists yet.
- **No live sensor has ever run the new gating.** Paper 02/08 wins
  are simulation; rolling-perception's soak used the old diff-gate.
  First on-device numbers (Uno Q) are the single highest-value
  measurement outstanding.
- **Refine tier is the thinnest.** Sheaf-consistency is one pass in
  harbor-watch; the sheaf machinery built since (sheaf-laplacian-learn,
  sheaf-persistence) has never been pointed at tile embeddings.
