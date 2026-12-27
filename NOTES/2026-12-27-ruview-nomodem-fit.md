# 2026-12-27 — RuView × NoModem: fit with the constraint programme

Casey approved the ESP32 constraint direction 2026-12-27. Two external
projects, found the same day, bracket the problem from opposite ends —
one *senses* on ESP32-class hardware, the other *links* from it — and
both are missing exactly the layer this programme builds. Paper seed:
`papers/08-esp32-constraint/` in the constraint-native papers programme
(proposal stage only).

**Standing rule: NO outreach to either author without Casey's word.**
No issues, no PRs, no messages, no "just introducing ourselves."
Reading public code and citing it in our own papers is fine; contact
is Casey's call, made explicitly, per author.

## Identification

### RuView — the sensing end
- Repo: github.com/ruvnet/RuView — author: **ruvnet**.
- Licence: **MIT**.
- Activity: created 2025-06; last push 2026-12-22 (at time of writing).
- What: WiFi CSI (channel state information) sensing on ESP32-S3 —
  presence, motion, and vital-sign-class inference (breathing rate)
  from radio perturbations. No camera, no wearable; the room's WiFi
  reflections are the sensor.

### NoModem — the linking end
- Repo: github.com/jonathanmuller/NoModem — author: **jonathanmuller**.
- Licence: **AGPL-3.0** — copyleft; cite and interoperate at arm's
  length, do not vendor into MIT artefacts.
- Activity: created 2026-12-17; ~12k stars in its first 10 days.
- What: a software LTE stack on ESP32-S3. Envelope as reported:
  **80 B MTU, 0.4–2 s per packet, ~60 s to establish a link**.
  Transmit is **lab-only**; the field-usable surface is the
  **receive-only cell scanner**.

## Fit mapping — RuView

- **Snap-on-time (paper 02):** RuView-class CSI is produced at a high
  fixed rate because that is the default, not because the room changes
  that fast. Rooms are dwell-and-event worlds — the bursty regime where
  snap is predicted to win (paper 02, H1). Snap turns the CSI node from
  a streamer into an event source: sample/transmit at crossings.
- **Deadband (deadband-filter crate):** report-on-exception with a
  provable suppressed-error bound is the natural gate between CSI
  frames and the uplink — deadband decides *whether* to spend, snap
  decides *when*.
- **Conservation byte/power budgets (paper 01):** RuView gives no
  byte/power accounting for what leaves the node. Ours declares the
  budget up front and counts refusals: every suppressed frame is a
  ledger entry, not a silent drop.
- **Agent-perception:** the receiver of a CSI stream is an agent making
  perception checks (presence? breathing? alarm?) — the perception
  scheduler (when is a check worth its cost, when is its answer too
  old) applies verbatim, with the check now priced in radio joules.
- **Sensor-geometry `no_std` drop-ins:** sensor-geometry and
  deadband-filter are already `no_std`, zero-dep, ESP32-shaped. The
  snap/deadband layer does not need porting *to* the node's world; it
  was built in it.

## Fit mapping — NoModem

- **Conservation budgets, extremal case:** at 80 B MTU and second-scale
  packet latency, fixed-rate full-frame streaming is not inefficient,
  it is arithmetically impossible for CSI-class rates. The conservation
  law stops being an optimisation and becomes the feasibility
  condition: what fits is what a snap event + deadband + ledger entry
  can be made to fit.
- **Snap-on-time:** the only uplink discipline that respects the
  envelope is event-shaped — send the crossing, not the stream.
  Preliminary host sim (below) is the first price tag.
- **Deadband-link:** the in-flight deadband-link lane (below) is
  precisely the NoModem-shaped artefact: deadband-gated, budget-counted
  packets sized for a thin bearer, with heartbeat proving liveness
  inside the byte budget.
- **Evolving-state ledger (paper 04):** at this MTU the ledger itself
  must be budgeted — paper 08's Q4 asks whether a faithful audit entry
  fits in ≤2 packets (≤160 B). If not, audit moves off-node and we say
  what was given up. The ledger concept survives; its placement is an
  empirical question.
- **Sensor-geometry `no_std` drop-ins:** same point as RuView — the
  link discipline is built from crates that already target this class
  of hardware, not down-ported from host code.

## The tells connection

SuperInstance/tells: leaderless ESP-NOW sensor neurons, developed
host-sim-first. The kinship:

- **RuView CSI nodes and tells nodes are cousins.** Both are ESP32
  nodes whose value is an *event* (someone entered; the tell fired),
  not a stream. They differ in sensor (CSI vs tells' local sensing)
  and link (WiFi infrastructure vs ESP-NOW leaderless mesh), and they
  share the timing doctrine: snap, don't stream.
- **A NoModem-class link is the tells backhaul candidate where WiFi
  is absent.** ESP-NOW is local; a tells deployment that must report
  out of a WiFi-less place (boat, remote structure, field) needs a
  thin, slow, expensive backhaul — exactly NoModem's envelope, with
  the ~60 s establishment cost as the open problem (paper 08, Q6/Q9:
  does any regime exist where it beats store-and-forward WiFi
  opportunism? — genuinely open, sim-sized).

## Build status — in flight, numbers owed

- **csi-snap lane: RUNNING (in flight).** Snap sampling for CSI-shaped
  streams. One preliminary host sim exists (synthetic CSI, 120 s):
  snap-event uplink 11,750 B vs fixed 10 Hz full-frame 134,400 B
  (11.4× fewer); breathing peak 0.24 Hz recovered vs 0.25 Hz truth.
  **Marked preliminary:** single trace, and the sim's detection-latency
  detector was crude — latency numbers void, rerun owed as the seeded
  E1 package in paper 08.
- **deadband-link lane: RUNNING (in flight).** Deadband-gated thin-link
  discipline (above). No numbers yet; anything it produces is owed to
  paper 08's E2 thin-link emulation before it is cited anywhere.
- Nothing in this note is a result. Status language is deliberate:
  in-flight means in-flight.

## Open questions (full ranked list: paper 08 OPEN-QUESTIONS.md)

- Does the 11.4× preliminary byte saving survive a seeded rerun with
  a proper latency detector? (08 Q1 — the gate for everything else.)
- Who pays for the watcher *in milliamps* — detector always-on draw vs
  uplink saving? (08 Q3; paper 02's watcher-budget question, physical.)
- Does a ledger entry fit an 80 B MTU world, or does audit move
  off-node? (08 Q4.)
- Is there a real regime where NoModem-class backhaul wins for tells?
  (08 Q6/Q9.)
- Breathing recovery on real human CSI, not synthetic modulation?
  (08 Q5.)

## Licence / posture summary

RuView MIT — code-level reuse is licence-clean with attribution.
NoModem AGPL-3.0 — arm's length only: read, cite, interoperate over
the air/interface; no vendoring into MIT crates. And again, the
standing rule: **no outreach to ruvnet or jonathanmuller without
Casey's word.**
