# Systems-seat experiment slate (8 ideas; 3 genuinely new directions marked NEW)

---

**IDEA 1 — Cross-board MCU referee survives network distance**

CLAIM: An e-process gate running on Uno Q #2's STM32U5 (referee) over WiFi to a learner on Uno Q #1's QRB2210 Linux side maintains Type-I error ≤ 0.05 and adoption latency < 250 ms p95 at 20 ft with a person walking the path, identical to the on-board (bridged) case.

KILL TEST: Run 10,000 proposal-adopt/refuse cycles at three distances (on-board bridge, 1 m, 20 ft with walker). Measure (a) empirical Type-I error under H0 proposals, (b) p95 adopt latency, (c) any dropped/duplicated ledger entries. KILL if Type-I > 0.05 OR p95 latency > 250 ms OR any ledger divergence between MCU and a third-party replay. Also kill if the walker causes > 1% ledger-entry retransmits — that means the audit channel is not distance-robust.

HARDWARE: Uno Q #1 (learner, Linux side), Uno Q #2 (referee, MCU side), ProArt as third-party replayer, ESP32-S3 as independent CSI witness of the walker.

PRODUCTION APPLICATION: Evidences that a safety referee can be physically separated from the learner it gates — required for any product where the audited component is a vendor-supplied ML model and the referee must sit in a different trust domain (regulatory, multi-tenant, or supply-chain).

---

**IDEA 2 — Distance degrades audit, not compute (the "audit-latency cliff")**

CLAIM: Referee-gate adoption latency on the cross-board link is dominated by WiFi retransmit variance, not by e-process compute, and there exists a distance/occupancy threshold beyond which the referee's effective sample rate falls below the learner's proposal rate — making the gate a bottleneck that silently converts to always-refuse.

KILL TEST: Sweep walker occupancy (0, 1, 2 people) × distance (1 m, 10 ft, 20 ft) × proposal rate (1, 10, 100 Hz). Measure referee throughput (gates/s) and refusal rate. KILL if referee throughput stays ≥ proposal rate at 100 Hz / 20 ft / 2 walkers AND refusal rate stays < 5% — i.e., no cliff exists. If a cliff exists, the number that matters is the proposal-rate at which refusal crosses 50% for each (distance, occupancy) cell.

HARDWARE: Uno Q #1 + #2, ESP32-S3 (ground-truth occupancy), ProArt (logger).

PRODUCTION APPLICATION: A published cliff curve is the design input for "how far can the referee live from the learner" — directly decides whether a product can put the referee in a different room, a different building, or must co-locate. This is a systems-architecture decision, not a modeling one.

---

**IDEA 3 — Fleet-scale relam audit: hysteresis gap is a mesh property, not a node property** *(NEW direction — relam applied to a distributed system, not a stateful model)*

CLAIM: Sweeping a global control parameter (e.g., fleet-wide deadband delta, or fleet-wide e-process alpha) up vs down across a 4-node mesh (2× Uno Q + Orin + ProArt) produces a hysteresis gap in the fleet's *refusal/operating curve* that is strictly larger than the sum of per-node gaps — i.e., the mesh has a relam gap that no single node exhibits.

KILL TEST: Sweep delta ∈ {0,1,2,3,4,6,8} up then down across the mesh; measure fleet refusal rate at each step. Compare fleet gap to max-per-node gap and to sum-per-node gap. KILL if fleet gap ≤ max-per-node gap + 5 pp (i.e., no emergent mesh hysteresis). Decisive number: fleet gap in pp, and whether it exceeds max-per-node by > 10 pp.

HARDWARE: Uno Q #1, Uno Q #2, Orin, ProArt (all running the same deadband-sync workload), Thor as orchestrator/logger.

PRODUCTION APPLICATION: If mesh hysteresis is real and larger than node hysteresis, then "reset the fleet" is a different operation from "reset each node" — a product that advertises a fleet-wide reset must publish the mesh gap or it is lying about restoring behaviour. Directly evidences the "reset restores state, not behaviour" law at fleet scale.

---

**IDEA 4 — E-process fleet on real hardware: fleet false-alarm rate is not the product of node rates** *(NEW direction — real-hardware fleet e-process, not sim)*

CLAIM: A fleet of 4 heterogeneous e-process monitors (Uno Q #1, Uno Q #2, Orin, ProArt) each running anytime-valid tests on its own telemetry exhibits a fleet false-alarm rate that is *sub-additive* (less than the sum of per-node rates) because the nodes' null distributions are correlated through shared WiFi/thermal environment — and the correlation is measurable via the ESP32-S3 CSI stream.

KILL TEST: Run all 4 nodes under H0 (no injected fault) for 24 h. Measure per-node false-alarm rate and fleet false-alarm rate (any-node-fires). Compute pairwise correlation of node test statistics. KILL if fleet rate ≥ sum of per-node rates (super-additive or additive — no correlation benefit) OR if pairwise correlation < 0.1 (no shared-environment coupling). Decisive numbers: fleet rate, sum-of-rates, max pairwise correlation.

HARDWARE: Uno Q #1, Uno Q #2, Orin, ProArt, ESP32-S3 (environmental coupling witness).

PRODUCTION APPLICATION: A fleet-monitoring product must know whether to budget alpha per-node or per-fleet. If sub-additive, per-node alpha budgets are conservative and the product can advertise tighter fleet SLAs; if super-additive, the product is silently over-alarming and needs a fleet-level e-BH correction (which capability 5 already refuted in sim — this would be the real-hardware test of that negative).

---

**IDEA 5 — Cadence as a schedulable resource: deadband delta is a fleet-wide knob, and it has a global optimum that no node can find alone**

CLAIM: There exists a fleet-wide deadband delta* that minimizes total fleet sync bytes subject to a per-node staleness ceiling, and delta* differs from the per-node optimum by ≥ 1 integer step for at least 2 of 4 nodes — meaning per-node tuning is provably suboptimal at fleet scale.

KILL TEST: For each node, sweep delta ∈ {1,2,3,4,6,8} and record (bytes, staleness). Find per-node optimum. Then sweep a *shared* delta across all 4 nodes simultaneously and find fleet optimum. KILL if fleet-optimal delta equals every per-node optimum (no conflict). Decisive number: number of nodes whose per-node optimum differs from fleet optimum; claim dies if < 2.

HARDWARE: Uno Q #1, Uno Q #2, Orin, ProArt (all running deadband-sync against Thor as sync peer).

PRODUCTION APPLICATION: A fleet-sync product must choose: per-node tuning (more knobs, more ops burden) or one fleet knob (simpler, provably suboptimal). The number of conflicting nodes decides which story is honest. Also directly tests capability 2's "delta≥4 is a cliff" at fleet scale — does the cliff move when nodes share a link?

---

**IDEA 6 — Tiny companion on MCU guards a big model on a different host, over the network, with the MCU as the only trust anchor** *(NEW direction — trust-domain split across silicon, not just model-size split)*

CLAIM: A tiny constraint-native companion running on Uno Q #2's STM32U5 can gate proposals from a large model running on Thor (122 GiB GPU) over WiFi with the same violation-reduction as the co-located sim (3,257 → 0), provided the MCU's ledger is the sole authoritative record and Thor cannot write to it.

KILL TEST: Run 10,000 Thor proposals (mix of valid/invalid) through the MCU companion gate. Measure violations committed, refusals, and any case where Thor's local view of the ledger diverges from the MCU's. KILL if violations committed > 0 OR any ledger divergence OR gate throughput < 10 proposals/s (too slow to be useful). Decisive numbers: violations committed (must be 0), throughput (must be ≥ 10/s).

HARDWARE: Thor (big model), Uno Q #2 (MCU companion), ProArt (independent ledger replayer), Orin (second replayer for cross-check).

PRODUCTION APPLICATION: This is the architecture for "vendor model, customer-owned safety gate" — the gate lives on hardware the model vendor cannot touch. Evidences that the trust boundary can be a silicon boundary, not just a process boundary. Directly feeds Paper 12's proposal.

---

**IDEA 7 — Wearable node as a mobile witness: CSI + XIAO together detect a person crossing the Thor–ProArt radio path, and the detection is *not* reproducible from CSI alone**

CLAIM: Fusing ESP32-S3 CSI (static, on ProArt) with Seeed XIAO ESP32 (mobile, worn by the walker) detects path-crossing events with ≥ 95% recall at ≤ 1 false alarm/hour, and CSI-alone recall is ≤ 80% — i.e., the mobile node carries information the static sensor cannot.

KILL TEST: 200 scripted crossings (walker wears XIAO, crosses Thor–ProArt path). Measure CSI-alone recall, fusion recall, and false-alarm rate over 24 h of no-crossing. KILL if CSI-alone recall ≥ 90% (mobile node adds nothing) OR fusion recall < 95% OR false alarms > 1/h. Decisive numbers: CSI-alone recall, fusion recall, FA/h.

HARDWARE: ESP32-S3 (static CSI), Seeed XIAO ESP32 (wearable), Thor + ProArt (radio endpoints), Orin (logger).

PRODUCTION APPLICATION: A presence/occupancy product that must distinguish "person in room" from "person crossing a specific path" — the mobile witness is the difference between a motion detector and a trajectory detector. Also the first real-hardware test of capability 4 (csi-snap) with a second sensor modality.

---

**IDEA 8 — Leader election under constraint: the fleet's leader should be chosen by which node has the most *headroom*, not the most compute, and the two disagree on this fleet**

CLAIM: On this fleet, the node with the largest compute (Thor) is not the node with the largest constraint headroom under a realistic mixed workload, and a headroom-based leader election produces ≥ 20% fewer budget violations than a compute-based election over 10,000 ticks.

KILL TEST: Run the constraint governor on all 4 nodes under a mixed workload (sync + e-process + companion gating). Measure per-node headroom (gamma+H=C slack) and violations under (a) Thor-as-leader, (b) headroom-elected leader. KILL if Thor has the most headroom (compute and headroom agree — election is trivial) OR headroom-election reduces violations by < 20%. Decisive numbers: headroom ranking, violation delta in %.

HARDWARE: Thor, Orin, ProArt, Oracle (CPU reference), Uno Q #1, Uno Q #2 (all as governor instances).

PRODUCTION APPLICATION: Fleet orchestration products default to "biggest node leads." If headroom-based election wins, that default is wrong for constraint-native systems — a design decision that changes every deployment's scheduler. Also the first real-hardware test of capability 1 (governor) at fleet scale.

---

## Notes on coverage and honesty

- **Ideas 3, 4, 6** are the genuinely new directions: 3 applies relam to a *distributed system* (not a model); 4 runs e-process fleets on *real hardware* (capability 5 was sim-only, and its e-BH claim was already refuted — this is the real-hardware test of that negative); 6 splits the trust domain across *silicon* (MCU vs GPU host over network), which is a different claim from capability 8's co-located companion.
- **Ideas 1, 2** directly answer the seat's forced question: what does distance do to the audit? Idea 2 is the one I'd run first — a cliff curve is the single most decision-changing number on this slate.
- **Ideas 5, 8** treat cadence and leadership as schedulable resources, per the seat brief.
- **Idea 7** is the only one using the XIAO and the only one where the *mobile* node is the experimental variable.
- Every kill test pre-states its decisive number. Every negative is publishable: a "no cliff" result on Idea 2, a "no mesh hysteresis" on Idea 3, or a "super-additive fleet" on Idea 4 are all design-changing negatives.
- No cloud GPUs, no new purchases. Thor is used only as a big-model host and logger — its GPU is not the experiment.
