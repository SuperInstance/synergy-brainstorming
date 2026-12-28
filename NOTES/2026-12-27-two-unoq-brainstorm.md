# Two-Uno-Q brainstorm — parallel & distributed experiments for the edge fleet

**Direction:** Casey, 2026-12-27 15:44 AKST — "I have plugged a second arduino uno q into the proart as well for further parallel and distributed experimentation in a wide range of ideas. brainstorm when lanes free with lots of agents helping in different aspects."

**Method:** DeepInfra panel, five seats, one shared context prefix (fleet inventory + the 11 proven capabilities), five different framings. Systems → DeepSeek-V4.1-Flash-1017; learning theory → Tencent Hy4; networking/CRDT → MiMo-V2.6-Pro (first call burned 3,999 reasoning tokens and returned empty; retried at 9,000 max_tokens with a direct-answer instruction — the known reasoning-seat failure mode); hardware/energy → Seed-2.0-pro (divergence seat); adversarial → DeepSeek second call (adversarial review is this panel's measured strongest mode). 42 raw ideas returned. Total panel cost ≈ $0.028. Raw outputs archived beside this note in `NOTES/2026-12-27-two-unoq-panel/` (out1–out5). Synthesis (dedupe, kills, ranking) by the coordinating Muse seat.

**Lane state when the brainstorm ran** (checked, nothing interrupted): S3 actualisation lane reported (board awaits Casey's replug to boot the flashed app — a desk step, not a lane); Uno Q #1 lanes all reported; Uno Q #2 bring-up on the ProArt just dispatched and running; the Thor/4050 standing experiment engine running with six children (UFC 3b, seeded-logic 3c, sparse-attention 3d, CRDT revisits ×2, 4050 guarded-mixture) and one child (production-hardening) blocked on an execution-risk gate; Duet hardest-problems lane dispatched. The panel runs on API calls from the VM and contends with none of these.

**Fleet assumed by every idea below:** Uno Q #1 (Orin), Uno Q #2 (ProArt), ESP32-S3 (ProArt, CSI), ESP32-C6 (unassigned → assigned by this queue), XIAO ESP32 (unassigned → assigned by this queue), WROOM-32D spare; hosts Thor / Orin / ProArt / Oracle. Thor↔ProArt baseline ≈ 20 ft with a walking person crossing the radio paths.

---

## Synthesis: what the panel actually produced

Five seats converged independently on one centre of gravity: **the second Uno Q's highest value is not more compute — it is an independent referee and an independent witness.** The cross-board referee cluster was proposed by four of five seats in different vocabularies (systems: distance-robust audit; learning: separation makes histories replayable; adversarial: cross-board referee detects what same-board misses; hardware: cross-host companion). The second convergence: **several of our headline numbers are one shared-house artefact away from dying** — the adversarial seat's correlated-noise attack on the e-process fleet and the WiFi-jitter attack on deadband-sync are the same shape as the mesh-relam attack: distribution is not a neutral scaling of the single-node results, it is a new physical regime (shared power, shared airtime, shared thermal envelope), and the fleet's job is to find out which claims survive it.

Dedupe map (raw → ranked): systems 8 + learning 8 + networking 9 + hardware 7 + adversarial 10 = 42 raw → 30 ranked experiments (12 merges) → 4 killed outright, 3 reformulated (below).

## Killed in synthesis (with reasons — these do not enter the queue)

- **HW4 — MCU power-side-channel malware detection.** Physically unfounded on this board: the STM32U5 has no measurement path to the QRB2210's power rail (no INA-class sensor wired to the MCU on the Uno Q), so "MCU measures total board power at 1 kHz" cannot be run without new hardware. Out of scope (no purchases).
- **HW6 — tiny companion on "the Orin MCU".** The Orin has no MCU; the idea is systems-6 with the wrong board named. Merged into Q14.
- **HW7 — one twin's relam gap predicts the other's.** Thin: a correlation between two identical boards' gaps changes no design decision that Q7 (curriculum order) doesn't change more. Dropped.
- **SYS7 — CSI + XIAO crossing detection.** Subsumed: the XIAO is worth more as a *witness* (Q13, Q25) than as a second motion sensor, and dual-vantage counting (Q26) covers the static-pair claim. Dropped to keep the XIAO's assignments unambiguous.

## Reformulated before entering the queue

- **HW5 (plato-timing)** claimed "a cadence below which sync *never* desynchronises regardless of interference" — absolute and unfalsifiable as stated. Enters as Q27, a desync-rate-vs-cadence curve with a pre-stated knee, not a guarantee.
- **HW1 (energy ledger)** as stated is a unit swap — the governor conserves in any currency by construction, so "0 violations in millijoules" is near-tautological. Enters as Q28, where the claim is about *predictability*: energy draw forecastable tightly enough to budget against, overhead measured.
- **HW3 (deadband energy over obstructed radio)** is Q5's experiment with an energy readout; folded in as a secondary measure, not a separate slot.

## Two ideas from the synthesis seat (not from the panel)

- **Mutual-referee livelock (Q20).** Every panel version of the cross-board referee is one-directional. If each board's MCU referees the *other's* learner simultaneously — the symmetric product architecture — the pair of e-process gates may have a livelock regime (each gate's adoption stalls the other's evidence stream) that the one-directional design never exhibits. Nobody proposed testing the symmetric case; it is the version a product would actually ship.
- **Referee-outage degradation (folded into Q2 as Phase 2).** All referee designs assume the referee is reachable. A product must choose: learner freezes when the referee is unreachable (safe, dead) or adopts bounded updates under a post-hoc audit (alive, retrospectively accountable). The choice is currently unmade in paper 12; Q2 Phase 2 measures what each choice costs.

---

## The ranked queue (summary — full text in `2026-12-27-two-unoq-experiment-queue.md`)

| # | Experiment | One-line claim | Seats |
|---|---|---|---|
| Q1 | Lattice checksum across the dual-silicon bridge | The bit-identical lattice checksum survives (or dies) on the STM32U5 — paper 12's substrate assumption, tested on one board in hours | ADV |
| Q2 | Cross-board referee: certifiability + replay | A learner on Q#1 gated by a referee on Q#2's MCU yields histories that replay bit-for-bit on a third party, and separation measurably changes what is adoptable | LRN SYS |
| Q3 | E-process fleet under correlated house noise | The sim fleet false-alarm rate (0.035) survives — or is an artefact of — five monitors sharing one house's power/RF/thermal noise | ADV SYS NET |
| Q4 | Mesh relam sweep, single-board control | The relam gap is a mesh property larger than any node's — or distribution washes it out and the "law" is single-substrate | SYS ADV |
| Q5 | Deadband-sync on real WiFi: per-link δ, jitter-derived | The δ=2 sweet spot and δ≥4 cliff are per-link, jitter-set properties, not one global constant from loopback | NET ADV SYS |
| Q6 | Two-board learning divergence, predicted by relam | Boards learning from different rooms diverge in weights; the pre-divergence relam gap forecasts how far | LRN |
| Q7 | Curriculum order as a state variable | Same experience, different order → different seeds and refusal curves at equal accuracy; order belongs on the model card | LRN |
| Q8 | Two-replica escrow CRDT, MCU sole writer | Two boards sharing one capacity via escrow shares never jointly oversubscribe, under real partitions | NET |
| Q9 | Holonomy disagreement as a radio-path fault sensor | Cross-board judgement disagreement detects path faults better than either board's confidence | NET |
| Q10 | When to diverge: CSI-oracle sync policy | Forcing consensus costs ≥3× the error exactly when the rooms genuinely differ; CSI tells you which regime you're in | LRN |
| Q11 | CSI predicts packet loss ("the room is the network's weather") | S3 CSI features forecast loss on the Thor↔ProArt path ≥2 s ahead | NET |
| Q12 | CSI as a clock-skew timebase | Ambient human motion in shared CSI gives a <1 ms common timebase with no NTP | ADV |
| Q13 | XIAO moving witness for reset amnesia | A carried node's hop-log predicts a board's post-reset operating-point offset better than either board's own ledger | LRN |
| Q14 | Cross-silicon tiny companion + vocabulary attack | An MCU companion gates a real Thor model's proposals at 0 escapes — or real proposals escape the 4-output vocabulary | SYS ADV |
| Q15 | Audit-latency cliff curve | Referee throughput collapses past a (distance × occupancy × proposal-rate) frontier; the frontier is the design curve | SYS |
| Q16 | Thread dual-plane escrow (assigns the C6) | Ledger control plane on Thread, bulk on WiFi: zero violations through a WiFi congestion partition | NET |
| Q17 | XIAO data-mule ledger merge | Store-carry-forward by a walking human merges diverged ledgers with zero conflicts where LWW violates | NET |
| Q18 | Seeded-logic budget-artefact control | Paper 10's geometry claim survives the scrambled control at 10× search budget — or it was budget, not geometry | ADV |
| Q19 | Seed-library transplant | A seed library's ranking transplants between boards; its operating point does not, and CSI divergence predicts the drop | LRN |
| Q20 | Mutual-referee livelock | Symmetric cross-refereeing has a livelock regime the one-directional design lacks | SYNTH |
| Q21 | Budgeted gossip: refusals as partition early warning | Refusal-rate spikes precede induced partitions by ≥5 s | NET |
| Q22 | Fleet δ\* vs per-node δ | One fleet-wide deadband is provably suboptimal for ≥2 of 4 nodes | SYS |
| Q23 | Headroom-based leader election | Electing the fleet leader by constraint headroom beats biggest-node-leads by ≥20% fewer violations | SYS |
| Q24 | Honest-negative source-dependence | Our published deadband-link saturation negative reproduces only under self-induced saturation | ADV |
| Q25 | XIAO canary confound detector | A carried node's thermal/RF trace predicts which distributed results are artefacts | ADV |
| Q26 | Dual-vantage CSI people counting | Two CSI vantage points count people through two walls at <10% error where one cannot | HW |
| Q27 | Beat-cadence desync curve (plato-timing) | Desync rate vs shared-beat cadence has a knee; below it the fleet holds agreement under jamming | HW |
| Q28 | Energy-denominated governor | Board energy draw is predictable enough to run γ+H=C in millijoules with <1.2% governor overhead | HW |
| Q29 | Deadband-link prioritisation over a relay hop | The Uno Q #1 saturation result (prioritisation, not savings) replicates across a XIAO relay | NET |
| Q30 | Gossiped e-process under deadband-sync | Fleet Type-I ≤0.05 survives gossip-at-δ=2 transport with ≤10% added detection delay | NET |

**Non-extension count** (ideas that are not extensions of the 11 proven capabilities): Q4 (relam of a *distributed system*), Q11 (CSI as network-weather forecasting), Q12 (CSI as a timebase), Q13 (a moving witness for reset amnesia), Q16 (two-plane ledger integrity), Q20 (mutual-referee livelock), Q25 (wearable confound detector) — seven, against the three required.

**Dependencies:** Q11/Q12/Q26 and the CSI-witness roles in Q2/Q6 wait on the S3 booting its flashed app (Casey's replug desk step). Q12 carries a feasibility caveat: CSI exposure on the QRB2210 is unproven — the design uses the S3 as the CSI source and the boards' receiver-side stats; if per-board CSI is unavailable the timebase claim narrows to S3-vs-board event timing. Q16 assigns the C6; Q13/Q17/Q25 assign the XIAO. Everything else runs on boards already up.

*Process record: panel prompts and raw outputs in `~/workspace/two-unoq-brainstorm/panel/` (VM) and `NOTES/2026-12-27-two-unoq-panel/` (this repo). Panel spend ≈ $0.028 total.*
