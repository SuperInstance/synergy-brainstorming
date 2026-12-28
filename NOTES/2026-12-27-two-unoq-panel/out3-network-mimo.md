CLAIM: The deadband-sync sweet spot is a per-link property: delta=2 gives ≥10× byte reduction vs always-sync with staleness ≤2× on every link of a heterogeneous mesh, and the delta≥4 cliff appears independently at each link rather than as one global mesh constant.
KILL TEST: Uno Q #1 and Uno Q #2 exchange live telemetry via deadband-sync over WiFi (direct path) and via an XIAO relay path (2-hop), delta ∈ {1,2,3,4,5,6}, 30 min × 3 repeats per link, with ping/iperf3 as link ground truth. Kill if: byte reduction at delta=2 < 10× on any link, OR staleness at delta=4 < 3× staleness at delta=3 on any link (sim cliff was an artifact), OR cliff position differs by >1 delta unit between links (not per-link, just chaotic).
HARDWARE: Uno Q #1 (on Orin), Uno Q #2 (on ProArt), XIAO ESP32 (relay), Orin + ProArt (hosts, link probes).
PRODUCTION APPLICATION: Multi-sensor building/industrial telemetry sync — decides whether one global delta config is safe for a product or per-link tuning is mandatory.

CLAIM: The disagreement between two boards judging the same occupancy event stream by different composition paths (local CSI judgement vs relayed-telemetry judgement) detects radio-path faults with AUROC ≥ 0.80 and ≥ 0.15 AUROC above either board's solo confidence.
KILL TEST: ESP32-S3 on ProArt emits CSI-derived occupancy events; Uno Q #1 judges the same room from gossiped telemetry routed direct (Uno Q #2 → Uno Q #1) while Uno Q #2 judges locally; compute path-composition (holonomy) disagreement per event. Inject 30 faults: human crossings of the Thor–ProArt path, XIAO relocation, AP channel switch, background iperf3 flood. Kill if disagreement AUROC < 0.80, or gain over best solo judge < 0.15, or gain over vote-margin baseline < 0.10.
HARDWARE: ESP32-S3, Uno Q #1, Uno Q #2, Orin, ProArt, human walker.
PRODUCTION APPLICATION: Mesh health monitoring — a path-fault alarm for wireless sensor networks using disagreement as the sensor, zero extra radios.

CLAIM: A gossip protocol that refuses messages exceeding a declared byte budget and counts refusals converges to within 1 update of ground truth using ≥5× fewer bytes than epidemic gossip, and its refusal rate exceeds 2× baseline at least 5 s before an induced partition.
KILL TEST: Uno Q #1, Uno Q #2, XIAO generate 20 updates/s for 20 min; budget 2 kB/s per link; budgeted gossip vs epidemic gossip; induce 10 partitions by walking the XIAO out of range. Kill if final divergence > 1 update, OR byte reduction < 5×, OR median refusal lead time before partition < 5 s (refusal counting is then useless as early warning).
HARDWARE: Uno Q #1, Uno Q #2, XIAO ESP32, Orin + ProArt (load gen, ground-truth log).
PRODUCTION APPLICATION: Fleet telemetry over metered backhaul (cellular/satellite gateways) where refusals double as link-health telemetry at zero extra bytes.

CLAIM: Duplicating only the escrow-ledger control plane over the ESP32-C6's Thread radio while bulk telemetry stays on WiFi holds budget violations at zero during a WiFi-congestion partition that causes >10 violations on WiFi-only sync, at ≤25% byte overhead.
KILL TEST: Both Uno Qs run constraint governors committing at 200 commits/s total; ProArt floods the WiFi channel with iperf3 to induce a congestion partition (Thread plane left clean — a genuinely independent plane test). 30 min, 10 partition windows. Kill if WiFi-only sync shows ≤10 violations during windows (fault not induced — run invalid), OR dual-plane shows any violation, OR control-plane overhead > 25% of total bytes.
HARDWARE: Uno Q #1, Uno Q #2, ESP32-C6 (Thread plane endpoint), ProArt (congestion generator), Orin (ground truth).
PRODUCTION APPLICATION: Industrial safety controllers on wireless links needing a low-rate independent backup plane (Thread/ISA100-class) for ledger integrity.

CLAIM: A battery XIAO physically carried across a WiFi partition merges two diverged constraint ledgers with zero semantic conflicts and restores convergence within one carry interval, where last-writer-wins merging produces ≥1 budget violation.
KILL TEST: Partition Uno Q #1 from Uno Q #2 (AP isolation / relocation), let each accumulate 500 ledger commits, carry the XIAO between them twice (store-carry-forward, CRDT escrow merge). Compare to LWW merge replayed from the same logs. Kill if CRDT merge shows any budget violation, OR if LWW also shows 0 violations (no advantage — publishable negative), OR convergence takes >2 carry intervals.
HARDWARE: XIAO ESP32 (battery, mobile), Uno Q #1, Uno Q #2, Orin, ProArt.
PRODUCTION APPLICATION: Disaster-response/warehouse node fleets where state sync happens by walking or by robot transit across dead zones.

CLAIM: CSI instability features from the ESP32-S3 predict packet loss on the Thor–ProArt radio path ≥2 s before it occurs with AUROC ≥ 0.75, because the same human motion that perturbs the 2.4 GHz CSI also perturbs the 20-ft cross-room path.
KILL TEST: Continuous 100 Hz ping probes Thor↔ProArt (log both 2.4 and 5 GHz separately) while the ESP32-S3 streams CSI; a person crosses the path 40 times at varied speeds plus 20 no-crossing control minutes; threshold trained on half the runs, tested on the other half. Kill if AUROC < 0.75, OR median lead time < 2 s, OR correlation vanishes when the probe link is on 5 GHz only (honest negative: CSI is not cross-band weather).
HARDWARE: ESP32-S3, Thor, ProArt, Uno Q #2 (timestamping), human walker.
PRODUCTION APPLICATION: Proactive network adaptation (deadband retuning, packet pacing) for teleop/AV-conference rooms — "the room is the network's weather."

CLAIM: Replicating the gamma+H=C ledgers as a two-replica escrow CRDT — each board's STM32U5 MCU the sole writer of its own escrow share, Linux side read-only to the ledger — yields 0 budget violations across both boards under arbitrary WiFi partitions while retaining ≥90% of single-node commit availability.
KILL TEST: Both Uno Qs run governors with 50/50 escrow shares of total capacity, 200 commits/s combined, 30 min with 10 induced partitions (AP isolation windows); naive shared-ledger merge replayed from identical logs as baseline. Kill if any violation occurs, OR accepted-commit availability < 90%, OR the naive merge also shows 0 violations (no advantage — publishable negative).
HARDWARE: Uno Q #1 (QRB2210 + STM32U5), Uno Q #2 (idem), Orin + ProArt (load generation, ground truth).
PRODUCTION APPLICATION: Distributed capacity controllers (EV charging pools, HVAC zones, shared power budgets) that must never jointly oversubscribe a shared capacity over flaky wireless.

CLAIM: Gossiped e-process statistics under deadband-sync (delta=2) keep fleet Type-I error ≤0.05 under continuous cross-board peeking while a gossiped naive z-test exceeds 0.30, with ≤10% added detection delay vs always-sync.
KILL TEST: Uno Q #1, Uno Q #2, Orin stream null data 30 min × 20 runs (both protocols), then inject a step drift at minute 15 in separate runs. Kill if e-process fleet false-alarm > 0.05, OR naive stays < 0.30 (no contrast), OR detection delay vs always-sync increases > 10%.
HARDWARE: Uno Q #1, Uno Q #2, Orin, ProArt.
PRODUCTION APPLICATION: Fleet predictive-maintenance monitoring with dashboards that peek continuously and metered links between nodes.

CLAIM: Under multi-hop saturation the deadband-link packer's value is prioritisation only: alarm latency stays ≤0.5 s while FIFO exceeds 5 s, even if byte savings vanish to ≤10%.
KILL TEST: Uno Q #1 → XIAO relay → Uno Q #2, background stream saturating the link from ProArt, 6 alarm types, 20 runs each protocol. Kill if packer alarm latency > 0.5 s, OR FIFO < 5 s (no contrast), OR byte savings > 50% (contradicts the prior honest negative — a surprise positive, still publishable).
HARDWARE: Uno Q #1, Uno Q #2, XIAO ESP32 (relay), ProArt (background load), Orin (capture).
PRODUCTION APPLICATION: Industrial wireless alarm backhaul over shared meshes where latency guarantees matter and traffic reduction cannot be promised.
