# Combinations — reinventing for a purpose

Casey, 2026-12-26: *"there are so many of our narrow projects that could be
combined. and not just in a gluing way to create more useful tools, but in a
reinventing for a purpose way that simplifies through knowing the goal from
the start."*

Mined 2026-12-26 from the crates.io owned list: **725 crates**. Prefix
families: lau- 93, plato- 89, ternary- 84, quilt- 40, flux- 39, agent- 21,
conservation- 17 (+11 more with conservation in the name = 28), fleet- 17,
constraint- 13, ct- 13, si- 12. Fifteen crates have "bridge" in the name —
bridges are a symptom: two surfaces that should have shared types from the
start.

The lens for ranking (Casey, 2026-12-26, verbatim):

> "in combining elements together, you understand more dimensions about each
> element and where higher-structure equations are actually found that aren't
> asking many questions, they took a system made out of many questions and
> found the one that wasn't being asking and was only being approximated by
> the shadows of the negative space of what the others left as wiggle room
> in perception from their pov"

So each candidate below is ranked by how clearly its narrow pieces cast a
shared shadow: the questions each piece asks, the one question none of them
asks (visible only in the negative space between them), and the
higher-structure equation the reinvention is built around. A combination
with no unasked question is glue; a combination whose unasked question has
an equation is a reinvention.

Two kinds of combination, kept distinct:

- **Glue** — facade crate / workspace / re-exports. The narrow pieces stay;
  you add a door. Surface grows by one.
- **Reinvention** — knowing the goal, build the one core the pieces were
  circling. The narrow crates become examples, parity tests, and history.
  Surface shrinks. Originals are never deleted; they stop being load-bearing.

Ranked by (overlap × signature value × buildability):

## 1. Conservation (28 crates) → `conservation-core` — REINVENTION ★ built 2026-12-26

Pieces: conservation-{checker,compiler,composer,enforcer-rs,law,law-v2,lint,
matrix,music,protocol,regime,rhythm-rs,sheaf-flow,spectral-core,
spectral-topology,spectral-v2,verify}, edge-conservation,
entropy-conservation, fleet-conservation, lau-conservation-{engine,guard,laws},
oxide-conservation, si-conservation-enforcer, spectral-conservation,
wave-conservation, cmidi-conservation.

The goal from the start is four questions: What is the budget? What must
hold (γ + H = C)? How does it move (diffusion)? How spread out is it
(entropy)? Every piece is one question in a different hat — checker/guard/
enforcer/tracker/verifier are the same audit; spectral-core/v2/topology/
spectral-conservation/wave are the same Laplacian; sheaf-flow is diffusion
with per-edge gain.

Reinvention: one zero-dependency crate, four types (`Ledger`, `Law`/`Floor`,
`Graph`, `entropy`), parity tests against the originals' proving-ground
numbers (path-256 gap, K128 gap = 128, uniform-65536 = 16 bits).
Surface: 28 maintained surfaces → 1 core + examples. The domain flavors
(music, rhythm, fleet, LLM-output enforcement) become *applications* of the
core, which is what they always were.

## 2. Compression + entropy (10 crates) → `entropy-codec` — REINVENTION ★ built 2026-12-26

Pieces: bwt-compress, compress-{huffman,lz77,rle}-rs, compression-algorithms,
huffman-entropy, ternary-{compression,entropy}, terminal-entropy-harness,
entropy-conservation (shared with #1).

Goal: entropy is the budget; a codec is a transform that spends it.
Knowing that, there is one bitstream type, one entropy module (shared with
conservation-core), and codecs as interchangeable transforms
(Huffman/arithmetic/LZ77/RLE/BWT) with round-trip + bits-per-symbol parity
tests against each original. Huffman is currently implemented three times
(compress-huffman-rs, compression-algorithms, huffman-entropy) plus a
ternary variant. Surface: 10 → 1 core + codec modules.

Built: [entropy-codec](https://github.com/SuperInstance/entropy-codec) 0.1.0 — one budget (Shannon/Rényi/Tsallis/KL/order-1 conditional), one canonical Huffman, Store/Huffman/RLE/LZ77/BWT→MTF→RLE→Huffman transforms priced by measured redundancy R = L − H(X) against H0 and H1. Parity vs the three Huffman originals (entropy and L identical, 1e-12); proving checksum ede5e1aa77c4a2bb identical ProArt+Thor. Repo public and crate published 2026-12-26 (registry-verified 0.1.0, MIT). See NOTES/2026-12-26-entropy-codec.md.

## 3. Sheaf + spectral (17 crates) → one Laplacian core — REINVENTION

Pieces: sheaf-{agents,coherence,cohomology,gossip,spectral},
lau-sheaf-{cohomology,spectrum}, evolving/persistent-sheaf,
spectral-{conservation,est,fingerprint,fleet,graph-v2,intelligence,prosody},
conservation-spectral-{core,topology,v2}, sheaf-flow (shared with #1).

Goal: graph Laplacian, sheaf Laplacian, and connection Laplacian are one
operator with different stalks. Build the operator once (coboundary →
Laplacian → spectrum → diffusion), stalks as a type parameter; cohomology,
coherence, gossip, prosody become readings of the same spectrum.
Note sheaf-spectral name already taken by a narrow piece — the reinvention
needs a purpose name, not a topic name. Surface: 17 → 1 operator + readings.

## 4. FLUX ISA/VM (9 crates) → `flux-vm-core` — REINVENTION ★ built 2026-12-26

Pieces: flux-isa, flux-isa-{edge,mini,std,thor}, flux-vm, flux-vm-v3,
flux-vm-tests, fluxvm, cocapn-glue-core ("unifying all FLUX ISA packages" —
the glue crate's existence is the tell).

Goal: one bytecode, one VM core; mini/std/edge/thor are *profiles*
(no_std, async, networking, HTTP) — cargo features, not repos. fluxvm
(register-based) vs flux-vm (stack-based) is the one real fork to settle.
Surface: 9 → 1 crate, 4 feature profiles, test vectors shared.

Built: **flux-vm-core 0.1.0** (crates.io + SuperInstance/flux-vm-core).
Stack won the fork (one canonical state; the Python register machine's
40+2=42 is a parity test). One 50-opcode table (the originals disagreed:
ADD = 0x01 mini / 0x10 edge-std-thor / 0x09 v3), one step function,
profiles as capability tier + budgets (stack/cells/fuel/call/outputs),
fuel conserved (`used + remaining = budget` — conservation #1 applied
to the VM itself). `#![no_std]`, zero deps, NaN-never-passes semantics
from edge. Networking/async/GPU stayed out by design: effects are
recorded for the host, batch ops are CPU semantics. Parity: 10 tests
from the originals' documented programs; identical checksums on
ProArt x86_64 (556.8M instr/s) and Thor aarch64 (316.7M instr/s).
See NOTES/2026-12-26-flux-vm-core.md.

## 5. plato-tile pipeline (25 crates) → `plato-tile-core` — REINVENTION ★ built 2026-12-26

Pieces: plato-tile-{api,batch,cache,cascade,current,dedup,encoder,fountain,
graph,import,metrics,pipeline,priority,prompt,query,ranker,room-bridge,
scorer,search,split,store,validate,version}, plato-e2e-pipeline-v2,
tile-refiner.

Goal: mint → validate → score → store → search → dedup → version is one
pipeline; each stage crate is a stage. plato-e2e-pipeline-v2 already
describes the whole. Reinvention: one `Tile` type + stage traits, stages as
modules; the 25 repos become the test corpus. Start as glue (facade),
graduate to reinvention once the Tile type settles. Surface: 25 → 1 + stages.

## 6. Ternary (87 crates) → trit core, applications as examples — REINVENTION (long) ★ first slice built 2026-12-27

Built: **trit-algebra 0.1.0** (trit-core name taken on crates.io) — Trit/Z3, exact BalancedInt, 5-trits/byte packing, lattice logic, Z3 poly/convolve/det, TritTrie; parity vs silo-core/ternary-types documented numbers; checksum 5946851b5d11b02f identical ProArt+Thor. See NOTES/2026-12-27-trit-algebra.md. Remaining families stay downstream until parity lands.

Pieces: ternary-* (84) + silo-core ("pure Z₃ math"), ternary-{lattice,hash,
entropy,compression} shared with #2.

Goal: balanced ternary is one algebra. silo-core is the seed. Everything
else — ternary-{btree,bloom-filter,consensus,scheduling,attention,compiler…}
— is an application of Z₃ arithmetic/geometry. This is the biggest surface
reduction in the estate (87 → 1 core + application examples) and the slowest;
do it family-by-family (data structures, then consensus, then ML) as parity
tests allow. Never delete originals.

## 7. lau-*-agents (93 lau-, 17 *-agents) → agent = math-domain trait — REINVENTION ★ built 2026-12-27

Pieces: lau-{free-probability,information-geometry,game-theory,banach,kahler,
measure,optimal-transport,…}-agents, lau-agent-{runtime,shell,organism,
homeostasis,thermodynamics,dream,unify}.

Goal: an agent is a runtime + a math domain plugged in. One runtime
(lau-agent-runtime), domains as trait impls; the per-domain agent crates
become domain modules with their theorems as tests. Same shape as #6,
smaller. Surface: ~25 → 1 runtime + domain modules.

Built: **math-agent-core 0.1.0** (crates.io + SuperInstance/math-agent-core) — AgentRuntime + MathDomain trait (state/step/conservation-law, runtime audits invariant, halts uncommitted on drift); free-probability, information-geometry, optimal-transport domains with theorems as tests (11/11); checksum d0ad923b51bda9d4 identical ProArt/Thor. See NOTES/2026-12-27-crew-b-combinations-7-8-10.md.

## 8. Music/MIDI (20 crates) → one symbolic-music core — REINVENTION ★ built 2026-12-27

Pieces: swmidi, cmidi-{core,conservation}, tensor-midi{,-core},
flux-tensor-midi, tempo-core, harmony-core, flux-algebra (PLR),
groovemesh-plr, spreadsheet-plr-bridge, midi-flux-bridge, plato-midi-bridge,
fleet-midi-{harmonizer,pulse}, conservation-{music,rhythm-rs,composer},
agent-{rhythm,motif,riff-v3,riff-v4,…}.

Goal: one symbolic-music representation (events on a tempo map), with PLR
harmony, tensor views, and MIDI wire format as *views* of it. Three
*-midi-bridge crates exist because the representation was never shared.
Slackwater already started this (swmidi/tempo/tensor-midi/perception);
finish it as one core. Surface: 20 → 1 core + views.

Built: **symbolic-music-core 0.1.0** (crates.io + SuperInstance/symbolic-music-core) — events on a tempo map; PLR harmony, piano-roll/chroma/entropy tensor views, SMF MIDI wire with exact round-trip, pack8 8-byte packing; 9/9 tests; checksum cfb688e553113b4c identical ProArt/Thor. See NOTES/2026-12-27-crew-b-combinations-7-8-10.md.

## 9. Consensus (5+ crates) → agreement as obstruction — REINVENTION ★ built 2026-12-27

Built: **obstruction-consensus 0.1.0** — Hodge gradient/cycle obstruction measure, affine/angle holonomy, spectral convergence certificate, Transport drive-to-zero (Raft as transport), ternary vote obstruction; parity vs hodge/holonomy/ternary-consensus documented numbers; checksum 12f0339cb957078b identical ProArt+Thor. See NOTES/2026-12-27-obstruction-consensus.md.

Pieces: consensus-raft, hodge-consensus, holonomy-consensus, sheaf-gossip,
ternary-consensus (+ sheaf-coherence from #3).

Goal: Raft is the engineering answer; Hodge/holonomy/sheaf are the math
answer — disagreement is a cohomology obstruction. One core that measures
obstruction, with Raft as the transport that drives it to zero. Small,
high-synergy: ties #3 to fleet coordination. Surface: 5 → 1 + transport.

## 10. Bridges (15 crates) → shared wire types — GLUE that deletes itself

Pieces: *-{bridge} across plato/ternary/flux/midi/fleet.

Every bridge is two crates that should have shared types. The combination
is not a bigger bridge; it's publishing the shared type (event, tile, trit,
quantity) in the core crate of its family (#1–#9) and letting bridges
wither. Track bridge count as the estate's interdependence metric:
dependent (bridges everywhere) → independent (cores) → interdependent
(shared types) → invisibly essential (nobody notices the types, everything
just composes).

---

## The unasked question, per candidate

**1. Conservation.** Pieces ask: Is the budget violated? (checker) Who
enforces it? (guard/enforcer) How fast does it mix? (spectral-*) How does
it flow? (sheaf-flow) How spread is it? (entropy-conservation) — each from
its own POV, each approximating the others' answers as wiggle room.
*Unasked:* what is the budget itself, such that violation, flow, mixing and
spread are all readings of one object? *Equation:* γ + H = C, with drift
audit, diffusion x ← x − dt·Lx (Σx invariant), and I = λ₂ + participation
entropy as three readings of the same ledger. Built: conservation-core.

**2. Compression/entropy.** Pieces ask: How do I encode this symbol?
(Huffman ×3 implementations) How do I exploit repeats? (LZ77) Runs? (RLE)
Context? (BWT) What is the entropy? (huffman-entropy, off to the side).
*Unasked:* what does each transform spend, in bits, against the entropy
budget — and which transform buys the most per bit for this data?
*Equation:* H(X) ≤ L < H(X) + 1, generalized: every codec is a transform
with a measured redundancy R = L − H(X); the core ranks transforms by R.
Entropy stops being a side calculation and becomes the budget (#1's ledger,
information-side).

**3. Sheaf/spectral.** Pieces ask: What are the Betti numbers? (cohomology)
Are beliefs aligned? (coherence) How does it diffuse? (sheaf-spectral)
What's the spectrum? (lau-sheaf-spectrum) — same operator, re-derived per
POV. *Unasked:* what is the operator, independent of what the stalks mean?
*Equation:* L = δᵀδ (coboundary squared); graph/sheaf/connection Laplacians
are stalk choices, cohomology is ker L, diffusion is e^(−tL), coherence is
‖δx‖². One operator, readings as modules.

**4. FLUX ISA/VM.** Pieces ask: How does it run on a microcontroller?
(mini) On embedded Linux? (std) On a Jetson? (edge/thor) Stack or register?
(flux-vm vs fluxvm) — each target re-asking what the machine *is*.
*Unasked:* what is the constraint semantics, such that targets are just
resource profiles of one machine? *Equation:* state′ = step(state, opcode)
with a resource budget per profile — conservation (#1) applied to the VM
itself: every profile is the same step function under a different budget.

**5. plato-tile.** Pieces ask one stage each: How do I score/store/search/
dedup/version a tile? *Unasked:* what is a tile, such that the stages are
views of one lifecycle rather than 25 formats with bridges between them?
*Equation:* tile lifecycle as a conserved pipeline — every stage is a
transform with a declared invariant (identity, provenance, score budget);
plato-e2e-pipeline-v2 is the shadow of this equation. Built:
plato-tile-core 0.1.0 — one Tile, stage traits with declared invariants
(identity conserved, pipeline-enforced), 13 parity tests, identical
checksum ProArt/Thor. See NOTES/2026-12-26-plato-tile-core.md.

**6. Ternary.** Pieces ask: How do I do X in balanced ternary? — 84 times,
once per X. *Unasked:* what is Z₃ as a complete arithmetic/geometry, such
that each X is an application rather than a re-derivation? *Equation:*
balanced-ternary algebra on {−1, 0, +1} with negation as symmetry —
silo-core is the seed; the shadow is that "ternary-" prefix itself.

**7. lau-*-agents.** Pieces ask: What does an agent look like inside math
domain D? — once per D. *Unasked:* what is an agent, such that a domain is
a plug-in and not a rewrite? *Equation:* agent = runtime ∘ domain, with
the domain supplying its conservation law (#1) and the runtime auditing it.

**8. Music/MIDI.** Pieces ask: How do I write MIDI? (swmidi) Represent
harmony? (PLR) Tempo? (tempo-core) Tensors of notes? (tensor-midi) —
bridges wherever two answers meet. *Unasked:* what is the musical event,
such that wire format, harmony, tempo and tensor are views of it?
*Equation:* events on a tempo map, harmony as group action (PLR) on the
same events; conservation-music's γ + H = C is #1 reading the same object.

**9. Consensus.** Pieces ask: How do we agree despite failures? (Raft) What
does disagreement look like geometrically? (Hodge/holonomy/sheaf-gossip)
*Unasked:* is agreement a protocol or a measurement? *Equation:*
disagreement = ‖δx‖² (cohomology obstruction, #3's operator); Raft is the
transport that drives the obstruction to zero. Protocol serves measurement.

**10. Bridges.** Each bridge asks: how do I translate A to B? *Unasked:*
why don't A and B share the type? *Equation:* none — that's the diagnostic.
A candidate with no unasked question is glue; bridge count falling is the
metric that the reinventions above are working.

Standing rule for all of the above: originals stay published and undeleted.
Reinvention earns its place by parity tests against the originals'
proving-ground numbers, not by replacing them on faith.
