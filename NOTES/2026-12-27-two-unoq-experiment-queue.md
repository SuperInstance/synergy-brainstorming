# Ranked experiment queue — two-Uno-Q distributed programme

Picked up from `2026-12-27-two-unoq-brainstorm.md` (panel of five DeepInfra seats + synthesis, 2026-12-27). Work top-down; every entry has its kill number pre-stated — a killed claim is a publishable result, file it the same way. Seat key: SYS systems (DeepSeek), LRN learning theory (Hy4), NET networking/CRDT (MiMo), HW hardware/energy (Seed-pro), ADV adversarial (DeepSeek), SYNTH synthesis seat (Muse).

---

## Q1 — Lattice checksum across the dual-silicon bridge [ADV]
CLAIM: Identical lattice training (same seed, same data) run on the QRB2210 Linux side and the STM32U5 MCU side of the same Uno Q stays bit-identical past 10³ update steps.
KILL TEST: Checksum every 100 steps on both sides of Uno Q #1 (Uno Q #2 as second-board control). KILLED if divergence occurs before step 1000 — then "bit-identical across 3 ISAs" is really "3 Linux-class ISAs", the MCU is a fourth non-conforming substrate, and paper 12's referee design must change.
HARDWARE: Uno Q #1 (both silicons), Uno Q #2 control. No network, no other boards. Hours, one board.
PRODUCTION APPLICATION: Paper 12's auditable self-improvement stands or falls on the referee being able to replay the learner's arithmetic. This is the cheapest test that can kill the fleet's forward proposal.

## Q2 — Cross-board referee: certifiability + replay [LRN + SYS]
CLAIM: With the learner on Uno Q #1's Linux side and the referee (e-process gate + ledger) on Uno Q #2's STM32U5, reachable only over WiFi: (a) 100/100 adoption histories replay bit-for-bit on Oracle from the ledger alone; (b) separation is measurable — ≥1 update in ≥30/100 runs is adopted by a co-located referee yet refused by the remote one. Phase 2 (synthesis addition): under induced referee outage, freeze-on-outage vs bounded-adoption-with-post-hoc-audit differ in false-adoption count by a measurable margin, deciding paper 12's outage policy.
KILL TEST: Paper-12 protocol, 100 runs × 200 proposed updates, co-located vs remote conditions. KILLED if remote replay <100/100, OR co-located replay also 100/100 and adoption counts never differ (separation changed nothing).
HARDWARE: Uno Q #1 (learner), Uno Q #2 (referee), Oracle (replay auditor), Thor (checksum oracle), ProArt (third-party replayer).
PRODUCTION APPLICATION: Tamper-evident OTA learning for medical/robotic edge devices — the thing that wants to change its weights physically cannot edit the thing that approves the change, and a regulator can reconstruct the whole history on a cheap VM.

## Q3 — E-process fleet under correlated house noise [ADV + SYS + NET]
CLAIM: Five e-process monitors (Thor, Orin, ProArt, Uno Q #1, Uno Q #2) running on a null signal keep fleet false-alarm ≤0.05 when all run simultaneously on shared house power/RF — i.e. the sim number (0.035) is not an independence artefact.
KILL TEST: 10⁴ s null runs (idle CSI amplitude floor / constant thermistor), condition (a) all nodes live simultaneously, (b) staggered one-at-a-time. KILLED if FAR(a) − FAR(b) > 0.10 — then fleet monitoring needs a shared-noise whitening stage or a fleet-level correction neither of which is in the current math. Secondary measures: pairwise correlation of node statistics; whether the S3 CSI stream explains the correlation (SYS4's sub-additivity question rides along).
HARDWARE: All five nodes; ESP32-S3 as environmental witness (after replug).
PRODUCTION APPLICATION: Any "anytime-valid fleet monitoring" product — industrial condition monitoring, multi-camera anomaly detection — must price in correlated noise or it ships a false-alarm machine.

## Q4 — Mesh relam sweep, single-board control [SYS + ADV]
CLAIM: Sweeping a fleet-wide control parameter (deadband δ or e-process α) up vs down across a 4-node mesh produces a hysteresis gap strictly larger than the max per-node gap by >10 pp — the mesh has a relam gap no single node exhibits.
KILL TEST: Positive control first: single-board sweep on Uno Q #1 (expected 40–85 pp from capability 7). Then the identical sweep with state distributed across Uno Q #1 + #2 + Orin + ProArt under deadband-sync. KILLED if mesh gap ≤ max-per-node + 5 pp, and decisively killed as a "law" if mesh gap <20 pp while the control shows >40 pp — then every citation of the law gets re-scoped to single-substrate.
HARDWARE: Uno Q #1, Uno Q #2, Orin, ProArt; Thor orchestrator/logger.
PRODUCTION APPLICATION: If mesh hysteresis is real, "reset the fleet" is a different operation from "reset each node" — any product advertising fleet-wide reset must publish the mesh gap or it is misrepresenting what reset restores.

## Q5 — Deadband-sync on real WiFi: per-link δ, jitter-derived [NET + ADV + SYS]
CLAIM: The δ=2 sweet spot (65× in sim/loopback) and the δ≥4 cliff are per-link properties set by link jitter, not global constants: on the real Thor↔ProArt WiFi path (20 ft, walker) δ=2 still gives ≥10× byte reduction, and cliff position varies by link by ≤1 δ unit.
KILL TEST: Three link conditions — loopback, the 20-ft WiFi path with a walker every 30 s, and a 2-hop XIAO-relay path — δ ∈ {1,2,3,4,5,6}, 30 min × 3 repeats each, ping/iperf3 as link ground truth. KILLED if WiFi δ=2 reduction <10× while loopback ≥40× (headline was a link artefact; thresholds must be re-derived from link statistics), OR any link's staleness at δ=4 <3× its δ=3 staleness (the cliff itself was an artefact). Secondary: energy per sync (HW3 folded in).
HARDWARE: Thor, ProArt, Uno Q #1, Uno Q #2, XIAO (relay).
PRODUCTION APPLICATION: Deadband-sync is the fleet's most product-ready mechanism; this decides whether a product ships one global δ or per-link tuning — and whether δ is set from state statistics or link statistics.

## Q6 — Two-board learning divergence, predicted by relam [LRN]
CLAIM: Two Uno Qs learning the same lattice classifier from different rooms' live streams diverge in final weights (Hamming ≥1 in ≥95/100 paired runs at ≥98% accuracy both), and the relam up/down gap measured before divergence predicts the final Hamming distance with Spearman ρ ≥0.6.
KILL TEST: 100 paired runs, same seed/quantum, 5k ticks; Q#1 fed Orin-side WiFi telemetry, Q#2 ProArt-side, walker crossing the path; every proposed update logged to each MCU ledger; Thor replays both. KILLED if >5/100 pairs end bit-identical, or ρ <0.6 (publish ρ≈0 as the negative).
HARDWARE: Uno Q #1, Uno Q #2, Orin, ProArt, Thor (verifier), ESP32-S3 (motion ground truth).
PRODUCTION APPLICATION: Certifiable fleet model updates — prove two field units did or did not learn the same model, and forecast a third unit's drift before deploying it, without shipping raw telemetry.

## Q7 — Curriculum order as a state variable [LRN]
CLAIM: The same four experience blocks in forward vs reverse order produce different final seeds and refusal curves — relam operating-point gap ≥25 pp (vs the ~20 pp noise floor) in ≥80/100 paired curricula — at equal total ticks and <2% final accuracy difference.
KILL TEST: 100 paired orders over blocks {quiet-room CSI, crossing CSI, saturated-link telemetry, alarm-burst telemetry}, 10k lattice ticks per board, identical start seed; post-training up/down governor sweep per board. KILLED if median gap <25 pp, or ≥20/100 pairs land on the same seed, or accuracy gap >2% in >5 pairs (then it's under-training, not hysteresis).
HARDWARE: Uno Q #1, Uno Q #2, ESP32-S3 (CSI blocks), Orin, ProArt, Thor (scorer).
PRODUCTION APPLICATION: Training receipts for edge ML — a model card must record order of exposure, not just dataset + seed, or two "identically trained" units silently refuse different inputs.

## Q8 — Two-replica escrow CRDT, MCU sole writer [NET]
CLAIM: Replicating the γ+H=C ledger as a two-replica escrow CRDT — each board's STM32U5 the sole writer of its own escrow share, Linux sides read-only — yields 0 budget violations across both boards under arbitrary WiFi partitions while retaining ≥90% of single-node commit availability.
KILL TEST: Both Uno Qs, 50/50 escrow shares, 200 commits/s combined, 30 min, 10 induced partitions (AP isolation windows); naive shared-ledger merge replayed from identical logs as baseline. KILLED if any violation occurs, OR availability <90%, OR the naive merge also shows 0 violations (no advantage — publishable negative).
HARDWARE: Uno Q #1, Uno Q #2, Orin + ProArt (load gen, ground truth).
PRODUCTION APPLICATION: Distributed capacity controllers — EV charging pools, HVAC zones, shared power budgets — that must never jointly oversubscribe a shared capacity over flaky wireless.

## Q9 — Holonomy disagreement as a radio-path fault sensor [NET]
CLAIM: Disagreement between two boards judging the same occupancy event stream by different composition paths detects radio-path faults with AUROC ≥0.80, ≥0.15 above the best solo judge and ≥0.10 above a vote-margin baseline.
KILL TEST: S3 emits CSI occupancy events; Uno Q #2 judges locally, Uno Q #1 judges from gossiped telemetry; 30 injected faults (path crossings, XIAO relocation, AP channel switch, iperf3 flood). KILLED if AUROC <0.80 or either margin fails.
HARDWARE: ESP32-S3, Uno Q #1, Uno Q #2, Orin, ProArt, walker.
PRODUCTION APPLICATION: Mesh health monitoring — a path-fault alarm for wireless sensor networks using disagreement itself as the sensor, zero extra radios.

## Q10 — When to diverge: CSI-oracle sync policy [LRN]
CLAIM: Forcing two boards to one policy costs ≥3× the suppressed error of per-board policies exactly when their environments genuinely differ, and the S3's environment-change rate decides which regime applies with AUROC ≥0.85 over 200 trials.
KILL TEST: 100 stable-room trials + 100 walker trials; per trial compute holonomy over 500 composed ternary judgements and csi-snap's max-suppressed-error under forced-consensus vs per-board policy. KILLED if AUROC <0.85, or the ≥3× cost appears in <80/100 changed-room trials, or in >20/100 stable-room trials.
HARDWARE: Uno Q #1, Uno Q #2, ESP32-S3, Thor, Orin, ProArt.
PRODUCTION APPLICATION: Multi-room occupancy/safety systems that know when to sync models and when to legally disagree — kills the classic fleet bug of force-pushing one unit's calibration into a room it never observed.

## Q11 — CSI predicts packet loss: the room is the network's weather [NET] — NOT an extension
CLAIM: CSI instability features from the ESP32-S3 predict packet loss on the Thor↔ProArt path ≥2 s before it occurs, AUROC ≥0.75.
KILL TEST: 100 Hz ping probes Thor↔ProArt (2.4 and 5 GHz logged separately) during 40 scripted crossings + 20 control minutes; threshold trained on half the runs, tested on the other half. KILLED if AUROC <0.75, median lead <2 s, or the correlation vanishes on 5 GHz-only probes (honest negative: CSI is not cross-band weather).
HARDWARE: ESP32-S3, Thor, ProArt, Uno Q #2 (timestamping), walker.
PRODUCTION APPLICATION: Proactive network adaptation — deadband retuning and packet pacing ahead of a fade — for teleop and AV-conference rooms.

## Q12 — CSI as a clock-skew timebase [ADV] — NOT an extension
CLAIM: Cross-correlating the CSI amplitude envelopes two receivers record of the same walking person yields their clock skew to <1 ms, with no network time protocol. (Feasibility caveat: per-board CSI on the QRB2210 is unproven; v1 uses the S3 stream + each board's receiver event timestamps against a Thor reference.)
KILL TEST: 20 scripted walks over 10 min; compare cross-correlation skew estimate against the reference clock. KILLED if estimate error >1 ms.
HARDWARE: ESP32-S3, Uno Q #1, Uno Q #2, Thor (reference).
PRODUCTION APPLICATION: Physical-layer time sync for battery sensor meshes that cannot afford NTP chatter — and the same CSI then serves sensing and timing at once.

## Q13 — XIAO moving witness for reset amnesia [LRN] — NOT an extension
CLAIM: After a ledger wipe on Uno Q #1, a carried XIAO's hop-log {hop index, RSSI to each board, timestamp} predicts Q#1's post-reset operating-point offset with MAE ≤0.08 (normalised refusal rate), while both stationary boards' ledgers predict it with MAE ≥0.25.
KILL TEST: 60 walk-and-reset cycles (Orin→ProArt→Orin carries, wipe at a random hop). KILLED if XIAO MAE >0.08 or either stationary MAE <0.25 (publish the inverse as the negative).
HARDWARE: XIAO (wearable), Uno Q #1, Uno Q #2, Orin, ProArt, Oracle (scorer); C6 optional Thread-side timestamp cross-check.
PRODUCTION APPLICATION: Post-maintenance behavioural auditing for wearable-adjacent fleets (hospitals, warehouses) — the human who walked the corridor carries the only un-wiped record of why a device came back different.

## Q14 — Cross-silicon tiny companion + vocabulary attack [SYS + ADV]
CLAIM: A tiny companion on Uno Q #2's STM32U5 gating a REAL Thor model's proposals over WiFi commits 0 violations in 10⁴ proposals at ≥10 gates/s — and the four-output vocabulary {allow, refuse, t-minus, snap} suffices for real (not synthetic) proposals.
KILL TEST: 10⁴ mixed valid/invalid proposals from Thor's real model; ProArt + Orin independently replay the MCU ledger. KILLED if violations committed >0, any ledger divergence, throughput <10/s, OR >5 per 10³ real proposals are inexpressible in the four outputs (then the sim's 3,257→0 was a property of the synthetic proposer, and the product needs a fifth output — escalate).
HARDWARE: Thor (big model), Uno Q #2 (MCU companion), ProArt + Orin (replayers).
PRODUCTION APPLICATION: "Vendor model, customer-owned safety gate" — the gate lives on hardware the model vendor cannot touch; the trust boundary becomes a silicon boundary.

## Q15 — Audit-latency cliff curve [SYS]
CLAIM: Cross-board referee throughput is bounded by WiFi retransmit variance, not e-process compute, and there is a (distance × occupancy × proposal-rate) frontier past which the gate silently degrades to always-refuse.
KILL TEST: Sweep occupancy {0,1,2} × distance {1 m, 10 ft, 20 ft} × proposal rate {1, 10, 100 Hz}; record gates/s and refusal rate per cell. KILLED (no cliff) if throughput ≥ proposal rate at 100 Hz / 20 ft / 2 walkers with refusals <5%. The deliverable either way is the frontier curve. (Q2's instrumentation produces most of this data; Q15 is the dedicated sweep.)
HARDWARE: Uno Q #1, Uno Q #2, ESP32-S3 (occupancy ground truth), ProArt (logger).
PRODUCTION APPLICATION: The published curve decides how far a referee may live from its learner — same room, same building, or co-located — for any separated-referee product.

## Q16 — Thread dual-plane escrow [NET] — NOT an extension · assigns the ESP32-C6
CLAIM: Duplicating only the escrow-ledger control plane over the C6's Thread radio while bulk telemetry stays on WiFi holds budget violations at zero through a WiFi congestion partition that causes >10 violations on WiFi-only sync, at ≤25% byte overhead.
KILL TEST: Both Uno Qs committing at 200 commits/s total; ProArt floods WiFi with iperf3 (Thread plane left clean — a genuinely independent plane); 30 min, 10 partition windows. KILLED if WiFi-only shows ≤10 violations in-window (fault not induced — run invalid), dual-plane shows any violation, or overhead >25%.
HARDWARE: Uno Q #1, Uno Q #2, ESP32-C6 (Thread endpoint), ProArt (congestion), Orin (ground truth).
PRODUCTION APPLICATION: Industrial safety controllers needing a low-rate independent backup plane (Thread/ISA100-class) for ledger integrity when the main radio is jammed or congested.

## Q17 — XIAO data-mule ledger merge [NET]
CLAIM: A battery XIAO physically carried across a partition merges two diverged constraint ledgers with zero semantic conflicts and restores convergence within one carry interval, where last-writer-wins merging produces ≥1 budget violation.
KILL TEST: Partition the Uno Qs, 500 ledger commits each, two XIAO carries (store-carry-forward, CRDT escrow merge); LWW merge replayed from the same logs as baseline. KILLED if CRDT merge shows any violation, OR LWW also shows 0 (no advantage — publishable negative), OR convergence takes >2 carry intervals.
HARDWARE: XIAO (battery, mobile), Uno Q #1, Uno Q #2, Orin, ProArt.
PRODUCTION APPLICATION: Disaster-response and warehouse fleets where sync happens by walking or robot transit across dead zones.

## Q18 — Seeded-logic budget-artefact control [ADV]
CLAIM: Paper 10's geometry claim (continuity r=0.706 vs 0.024 scrambled) survives budget equalisation: the hash-scrambled control at 10× search budget still scores r ≤0.5.
KILL TEST: Re-run the seed-picker with the scrambled control given 10× the geometry condition's budget; Thor computes, Oracle is the CPU reference, ProArt independently replicates. KILLED if scrambled r >0.5 at 10× budget — then the 0.706 measured search efficiency, not geometry, and the design decision flips from "invest in seed geometry" to "invest in search".
HARDWARE: Thor, Oracle, ProArt (no boards — compute only; runs whenever GPUs are idle).
PRODUCTION APPLICATION: Protects or reverses a headline design claim behind the seed-picker product line, for the price of GPU-hours.

## Q19 — Seed-library transplant [LRN]
CLAIM: A seed library grown on Uno Q #1 transplants to Uno Q #2 with ranking intact (top-1 agreement ≥90/100 tasks) but operating point degraded (reward drop ≥15% in ≥70/100 tasks), and the drop is predicted by the CSI amplitude KL divergence between the two placements (ρ ≥0.55).
KILL TEST: Grow 200 seeds per board on live local telemetry; transplant #1's library to #2 unchanged (0 gradient ticks); 100 held-out tasks. KILLED if overlap <90/100, drop <15% in >30/100 tasks, or ρ <0.55. Publish "ranking survives, reward collapses" in full if that's the shape.
HARDWARE: Uno Q #1, Uno Q #2, ESP32-S3, Orin, ProArt, Thor (scorer).
PRODUCTION APPLICATION: Decides what a fleet vendor ships between sites — the search prior (seeds) or a calibration procedure. Getting this wrong ships silently miscalibrated units.

## Q20 — Mutual-referee livelock [SYNTH] — NOT an extension
CLAIM: The symmetric architecture — each Uno Q's MCU refereeing the OTHER board's learner simultaneously — has a livelock regime (mutual adoption stall) at high combined proposal rates that the one-directional design (Q2) does not exhibit at the same rates.
KILL TEST: Both directions live, sweep combined proposal rate 1→200 Hz, measure adoptions/s and gate-stall fraction per direction; one-directional control at matched rates. KILLED if mutual adoption throughput tracks the one-directional control within 10% at every rate (no livelock — symmetric shipping is safe).
HARDWARE: Uno Q #1, Uno Q #2, ProArt (logger/replayer).
PRODUCTION APPLICATION: The symmetric two-board referee is the version a product would actually ship; discovering its livelock frontier in the lab is cheaper than discovering it in the field.

## Q21 — Budgeted gossip: refusals as partition early warning [NET]
CLAIM: A gossip protocol that refuses over-budget messages and counts refusals converges to within 1 update of ground truth on ≥5× fewer bytes than epidemic gossip, and its refusal rate exceeds 2× baseline at least 5 s before an induced partition.
KILL TEST: Uno Q #1, Uno Q #2, XIAO generating 20 updates/s for 20 min under a 2 kB/s per-link budget; 10 partitions induced by walking the XIAO out of range. KILLED if final divergence >1 update, byte reduction <5×, or median refusal lead time <5 s.
HARDWARE: Uno Q #1, Uno Q #2, XIAO, Orin + ProArt (load gen, ground truth).
PRODUCTION APPLICATION: Fleet telemetry over metered backhaul (cellular/satellite gateways), where refusal counts double as link-health telemetry at zero extra bytes.

## Q22 — Fleet δ\* vs per-node δ [SYS]
CLAIM: A single fleet-wide deadband δ\* minimising total sync bytes under a staleness ceiling differs from ≥2 of 4 nodes' per-node optima by ≥1 step — per-node tuning is provably suboptimal at fleet scale (or the reverse).
KILL TEST: Per-node δ sweeps {1,2,3,4,6,8} against Thor as sync peer, then a shared-δ sweep; compare optima. KILLED if fleet δ\* equals every per-node optimum (no conflict — one knob is honest).
HARDWARE: Uno Q #1, Uno Q #2, Orin, ProArt, Thor (sync peer).
PRODUCTION APPLICATION: Decides a fleet-sync product's configuration surface: one knob (simple, suboptimal) or per-node tuning (optimal, ops burden) — with numbers, not taste.

## Q23 — Headroom-based leader election [SYS]
CLAIM: On this fleet the biggest-compute node (Thor) is not the largest-headroom node under a mixed workload, and electing the leader by constraint headroom (γ+H=C slack) yields ≥20% fewer budget violations than compute-based election over 10⁴ ticks.
KILL TEST: Governor instances on all nodes under mixed sync + monitoring + gating load; compare Thor-as-leader vs headroom-elected. KILLED if Thor holds the most headroom (election is trivial) or the violation reduction is <20%.
HARDWARE: Thor, Orin, ProArt, Oracle, Uno Q #1, Uno Q #2.
PRODUCTION APPLICATION: Fleet orchestrators default to "biggest node leads". If headroom wins, that default is wrong for every constraint-native deployment's scheduler.

## Q24 — Honest-negative source-dependence [ADV]
CLAIM: Our published deadband-link negative ("under saturation, savings vanish; value is prioritisation") is itself source-dependent: with saturation induced by an external XIAO stream instead of the link's own traffic, byte savings reappear at ≥20%.
KILL TEST: Reproduce the original self-induced-saturation negative on Uno Q #1, then re-run with XIAO-induced saturation, identical offered load. KILLED (negative stands as scoped) if external-saturation savings <20%.
HARDWARE: Uno Q #1, XIAO, ProArt (logging).
PRODUCTION APPLICATION: Methodological: if a published negative is an artefact of how saturation was induced, the fix — source-controlled saturation experiments — is itself a publishable contribution, and every saturation claim in the programme gets re-scoped.

## Q25 — XIAO canary confound detector [ADV] — NOT an extension
CLAIM: A XIAO carried along the Thor↔ProArt path records a thermal/RF canary trace (die temperature + RSSI to both hosts) that predicts, AUC ≥0.7, which distributed experiments will show a spurious "distributed effect" (result flips sign when the canary trace is used as a covariate).
KILL TEST: 20 distributed runs (deadband-sync or e-process) with the canary carried; label spurious vs real by covariate re-analysis. KILLED if canary AUC <0.7 — then thermal/RF confounds are not the dominant artefact source and artefact-hunting redirects (to clock skew, power-rail noise).
HARDWARE: XIAO (wearable), Thor, ProArt, Oracle (analysis).
PRODUCTION APPLICATION: A shippable diagnostic for edge fleets: a wearable confound-detector that answers "is this distributed effect real?" — the fleet's own methodology, productised.

## Q26 — Dual-vantage CSI people counting [HW]
CLAIM: Two 2.4 GHz CSI vantage points ~20 ft apart count walking people through two interior drywall walls with <10% total count error and zero false positives in 4 h of empty room, which no single vantage achieves.
KILL TEST: 50 controlled passes of 1/2/3 people between the ProArt and Orin sides + 4 h empty baseline. KILLED if count error >12% or any empty-room false positive. (Optimism noted in synthesis: the <10% figure is the panel's, the kill bar is set at 12% to give the claim its best honest chance.)
HARDWARE: ESP32-S3, Uno Q #1, Uno Q #2, ProArt, Orin.
PRODUCTION APPLICATION: Camera-free occupancy counting for homes, elder care, offices — no calibration, no images, nothing to privacy-audit.

## Q27 — Beat-cadence desync curve (plato-timing on real radios) [HW, reformulated]
CLAIM: Desync rate of a deadband-synced fleet under a shared broadcast beat is a monotone function of beat period with an identifiable knee; below the knee cadence, desync events stay at the unjammed baseline even under continuous WiFi jamming.
KILL TEST: Thor broadcasts the beat; Uno Q #1, #2, S3, C6 follow; sweep period 10 ms→10 s; C6 runs the jam load. 24 h at the knee candidate. KILLED if no period in the sweep holds desync at baseline under jamming, or the curve has no knee (flat/chaotic — cadence is not the controlling variable).
HARDWARE: Thor, Uno Q #1, Uno Q #2, ESP32-S3, ESP32-C6 (jammer).
PRODUCTION APPLICATION: A GPS/NTP-free base clock discipline for edge fleets — decides whether a shared beat is a product feature or a distraction.

## Q28 — Energy-denominated governor [HW, reformulated]
CLAIM: Board energy draw under governor workloads is predictable enough to run γ+H=C in measured millijoules: forecast error <10% over 1-min windows, governor energy overhead <1.2% of total draw, 0 reserve violations over a 12 h run.
KILL TEST: Uno Q #1 under continuous mixed load, power measured at 100 Hz over USB metering; governor budgets in mJ against a hard reserve. KILLED if forecast error ≥10% (energy is not budgetable at this grain — the ledger needs a coarser quantum), overhead >1.2%, or any reserve violation.
HARDWARE: Uno Q #1, Orin (host/logging), Thor (log store).
PRODUCTION APPLICATION: Battery edge nodes that never drain below a hard reserve — no unexpected hard shutdowns in solar/remote deployments.

## Q29 — Deadband-link prioritisation over a relay hop [NET]
CLAIM: The on-device Uno Q result replicates multi-hop: over Uno Q #1 → XIAO relay → Uno Q #2 under saturation, alarm latency stays ≤0.5 s while FIFO exceeds 5 s, even with byte savings ≤10%.
KILL TEST: 6 alarm types × 20 runs per protocol, ProArt generating saturating background load. KILLED if packer alarm latency >0.5 s, FIFO <5 s (no contrast), or byte savings >50% (contradicts the prior negative — a surprise positive, still publishable).
HARDWARE: Uno Q #1, Uno Q #2, XIAO (relay), ProArt (load), Orin (capture).
PRODUCTION APPLICATION: Industrial wireless alarm backhaul over shared meshes, where latency guarantees matter and traffic reduction cannot honestly be promised.

## Q30 — Gossiped e-process under deadband-sync [NET]
CLAIM: E-process statistics gossiped under deadband-sync (δ=2) keep fleet Type-I ≤0.05 under continuous cross-board peeking, vs a gossiped naive z-test >0.30, with ≤10% added detection delay vs always-sync.
KILL TEST: Uno Q #1, Uno Q #2, Orin streaming null data 30 min × 20 runs per protocol; step-drift injected at minute 15 in detection runs. KILLED if fleet false-alarm >0.05, naive stays <0.30 (no contrast), or detection delay grows >10%. (Largely covered by Q3's machinery; run last, or fold into Q3 if the fleet prefers.)
HARDWARE: Uno Q #1, Uno Q #2, Orin, ProArt.
PRODUCTION APPLICATION: Fleet predictive-maintenance monitoring with continuously-peeking dashboards on metered links.

---

*Queue discipline: pre-state any change to a kill number BEFORE running, in the experiment's own record; file negatives with the same care as positives; a queue item is done when its result (either sign) is pushed to the relevant repo with its checksum.*
