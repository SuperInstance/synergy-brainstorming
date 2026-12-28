CLAIM: Two Uno Q boards learning the same integer-lattice classifier from different room/radio experience streams converge to bit-identical weights iff their cumulative update multisets are identical up to permutation; with different streams, final-weight Hamming distance ≥ 1 in ≥ 95/100 paired runs even when both reach ≥ 98% task accuracy, and the relam up/down gap measured *before* divergence predicts the final Hamming distance with Spearman ρ ≥ 0.6.  
KILL TEST: 100 paired runs, same seed, same lattice quantum, Carry-Adam, 5k ticks each; Uno Q #1 fed live telemetry from Orin-side WiFi, Uno Q #2 fed ProArt-side WiFi (person walking between Thor↔ProArt toggles the paths). Log every proposed integer update to each MCU ledger. Decide: kill convergence claim if >5/100 pairs are bit-identical; kill prediction claim if ρ < 0.6 across the 100 gaps-vs-Hamming pairs. Also report the honest negative case ρ≈0 explicitly.  
HARDWARE: Uno Q #1 (on Orin), Uno Q #2 (on ProArt), Orin, ProArt, Thor (ground-truth replay/checksum verifier), ESP32-S3 (independent motion label for the two radio environments).  
PRODUCTION APPLICATION: Certifiable fleet-wide model updates for distributed industrial sensors — you can prove two field units either *did* or *did not* learn the same model, and forecast drift before deploying a third unit, without shipping raw telemetry.

---

CLAIM: Physically separating learner (Linux side of Uno Q #1) from referee (MCU side of Uno Q #2, reachable only over WiFi/BT) makes adoptable updates strictly fewer but *more certifiable*: ≥ 1 update in ≥ 30/100 runs is adopted by a co-located referee yet refused by the remote referee, and 100/100 remote-referee adoption histories replay bit-for-bit on Oracle from the ledger alone while co-located histories fail replay in ≥ 1/100 due to shared-memory side effects.  
KILL TEST: Paper-12 protocol, 100 runs × 200 proposed weight updates each. Condition A: learner+referee both on Uno Q #1 (on-board bridge). Condition B: learner on Uno Q #1 Linux, referee on Uno Q #2 STM32U5, e-process gate + ledger never writable by #1. Count adopted updates, and run third-party replay on Oracle (4-core CPU, no GPU). Kill if adopted-A ≤ adopted-B in all 100 runs, OR if remote replay succeeds <100/100, OR if co-located replay also succeeds 100/100 (i.e. separation changed nothing measurable).  
HARDWARE: Uno Q #1 (learner), Uno Q #2 (referee/MCU), Orin, ProArt, Oracle (replay auditor), Thor (bit-identical checksum oracle from capability 6).  
PRODUCTION APPLICATION: Tamper-evident OTA learning for medical/robotic edge devices: the thing that wants to change its own weights physically cannot edit the thing that approves the change, and a regulator can reconstruct the entire learning history on a cheap VM.

---

CLAIM: Curriculum *order* is a state variable, not a scheduling detail: training the same 4 experience blocks in order A→B→C→D vs D→C→B→A on two Uno Qs yields different final seeds AND different refusal curves, with a relam-style up/down operating-point gap ≥ 25 percentage points (vs the ~20 pp noise floor from capability 7) in ≥ 80/100 paired curricula, even though total gradient tick count and final task accuracy differ by < 2%.  
KILL TEST: 100 paired curriculum orders, identical total 10k lattice ticks per board, blocks = {quiet-room CSI, person-crossing CSI, saturated-link telemetry, alarm-burst telemetry}. Uno Q #1 gets forward order, Uno Q #2 gets reverse, both start from the same seed. After training, sweep the governor's control parameter up then down on each board and measure the refusal-curve gap. Kill if median gap < 25 pp, or if ≥ 20/100 pairs end at the same seed, or if accuracy gap > 2% in > 5 pairs (that would mean it's just under-training, not hysteresis). Report the null (gap ≈ 20 pp) as the publishable negative.  
HARDWARE: Uno Q #1, Uno Q #2, ESP32-S3 (CSI block source), Orin, ProArt, Thor (paired-accuracy scorer).  
PRODUCTION APPLICATION: Reproducible training receipts for edge ML: a model card must record *order of exposure*, not just dataset + seed, or two "identically trained" field units will silently refuse different inputs.

---

CLAIM: A seed library grown on Uno Q #1 (geometry-world continuity r=0.706) transplants to Uno Q #2 with its *ranking* intact but its *absolute policy* degraded: top-1 seed agreement ≥ 90/100 tasks, yet task reward of the transplanted top seed drops ≥ 15% relative to native-grown top seed in ≥ 70/100 tasks, and the drop is predicted by the radio-environment CSI amplitude KL divergence between the two rooms (ρ ≥ 0.55).  
KILL TEST: Grow 200 seeds on #1 against Orin-side live telemetry; grow 200 on #2 against ProArt-side telemetry; 100 held-out constraint tasks. Transplant #1's full library to #2 unchanged (no re-tuning, 0 gradient ticks). Measure top-1 overlap, reward delta, and precomputed KL between ESP32-S3 CSI amplitude histograms at the two placements during growth. Kill if overlap < 90/100, or reward drop < 15% in >30/100, or ρ < 0.55. Explicitly publish if ranking survives but reward collapses (that's the interesting result).  
HARDWARE: Uno Q #1, Uno Q #2, ESP32-S3, Orin, ProArt, Thor (seed-geometry scorer).  
PRODUCTION APPLICATION: Seed/modelzoos shipped between sites: you can safely ship the *search prior* but must re-ground the *operating point* locally — changes whether a fleet vendor distributes seeds or distributes calibration procedures.

---

CLAIM: **【NEW DIRECTION — not an extension of the 11】** Divergence between two learners is *correct* exactly when their holonomy (path-dependence of composed judgements, capability 10) exceeds their disagreement: with two Uno Qs exposed to genuinely different rooms, forcing weight convergence costs ≥ 3× more suppressed-error than allowing each to keep its own policy, and the CSI-derived environment-change rate from ESP32-S3 decides which regime applies with AUROC ≥ 0.85 over 200 trials.  
KILL TEST: 200 trials; in 100 the ESP32-S3 reports a stable room (both boards same path), in 100 a person walking Thor↔ProArt makes the two CSI streams differ. For each trial compute (a) holonomy over 500 composed ternary judgements, (b) csi-snap max-suppressed-error certificate under forced-consensus vs per-board policy. Kill if AUROC < 0.85, or if forced-consensus error is NOT ≥ 3× per-board error in ≥ 80/100 changed-room trials, or if it IS ≥ 3× in >20/100 stable-room trials (overfitting to "always diverge"). Here "learning" = per-board policy + ledger, not weights.  
HARDWARE: Uno Q #1, Uno Q #2, ESP32-S3, ProArt, Thor, Orin.  
PRODUCTION APPLICATION: Adaptive multi-room occupancy/safety systems that know *when to sync models and when to legally disagree* — avoids the classic fleet bug where one unit's calibration is force-pushed into a room it never observed.

---

CLAIM: **【NEW DIRECTION — not an extension of the 11】** A battery-able wearable node carried across the two radio paths acts as a *moving third ledger* that detects ledger-reset amnesia that neither stationary board can see: after "reset restores state, not behaviour" (capability 7 corollary), the XIAO's own hop-log predicts the post-reset operating-point offset with MAE ≤ 0.08 in normalized refusal rate, while both stationary boards' own ledgers predict it with MAE ≥ 0.25, over 60 walk-and-reset cycles.  
KILL TEST: 60 cycles: person carries Seeed XIAO ESP32 from Orin→ProArt→Orin while Uno Q #1 and #2 each run a governor, then issue a ledger wipe on #1 at a random hop index. XIAO logs only {hop index, RSSI to each board, timestamp} — no weights, no refusals. Compare MAE of three predictors of #1's post-wipe refusal-rate offset vs pre-wipe: #1's own (wiped) ledger, #2's ledger, XIAO hop-log. Kill if XIAO MAE > 0.08 OR if either stationary MAE < 0.25. Publish the inverse (stationary wins) as the negative. "Learning" here = the ledger's hysteresis state, and the wearable learns nothing — it only witnesses the path.  
HARDWARE: Seeed XIAO ESP32 (wearable), Uno Q #1, Uno Q #2, Orin, ProArt, ESP32-C6 (optional Thread-side hop timestamp cross-check), Oracle (offline MAE scorer).  
PRODUCTION APPLICATION: Post-maintenance / post-reboot behavioural auditing for wearable-adjacent edge fleets (hospitals, warehouses): the human who walked the corridor carries the only un-wiped record of *why* a device came back different, enabling "reset did not restore behaviour" to be diagnosed without cameras or central logs.

---

CLAIM: Cross-ISA bit-identical replay (capability 6) survives a *distributed* update only if the referee is on the other Uno Q's MCU: with both learners proposing into a shared Thor-side aggregator, 100/100 runs replay bit-for-bit on Oracle when each proposal is gated by the remote MCU, but ≤ 90/100 when gated locally — the deciding number is the count of non-commutative integer updates that the remote ledger serialises.  
KILL TEST: 100 runs, 500 updates/run, two learners (Uno Q #1 Linux + Uno Q #2 Linux) both proposing Carry-Adam integer deltas to one lattice model held on Thor. Condition R: each delta first stamped by the *other* board's STM32U5 e-ledger (remote serialisation). Condition L: stamped by own MCU. Replay all 100 histories on Oracle and on ProArt (x86+4050) and compare checksum to Thor. Kill if R < 100/100, or if L > 90/100, or if the remote-vs-local difference is not explained by ≥ 1 non-commutative pair in the losing runs.  
HARDWARE: Uno Q #1, Uno Q #2, Thor (aggregator + checksum truth), Oracle, ProArt, Orin (third ISA witness).  
PRODUCTION APPLICATION: Multi-vendor, multi-ISA federated integer training where a regulator can reconstruct the exact global model from two $400 boards' ledgers alone — decides whether serialisation belongs at the edge or in the aggregator.

---

CLAIM: Referee placement changes the *e-process's* anytime validity under a person-induced link outage: remote-referee (Uno Q #2 MCU) keeps fleet false-alarm ≤ 0.05 across 300 continuous-peek trials with 2–18 s WiFi blackouts caused by walking, while co-located referee drifts to ≥ 0.15 because it peeks at a stalled buffer as if it were fresh evidence.  
KILL TEST: 300 trials × 2 min continuous peeking, 60 s of which include a scripted Thor↔ProArt walk (ESP32-S3 confirms the fade). Remote condition = gate on Uno Q #2 STM32U5 receiving #1's proposals over WiFi; co-located = gate on #1's own MCU. Count false alarms against a frozen null injected by Oracle. Kill if remote > 0.05, or co-located < 0.15, or if ESP32-S3 confirms < 50/60 fades actually occurred (then the manipulation failed, not the theory). Honest negative: both stay ≤0.05 ⇒ e-process is outage-robust and Paper 12 needs no physical separation for validity (only for tamper-resistance).  
HARDWARE: Uno Q #1, Uno Q #2, ESP32-S3, ProArt, Thor, Oracle (null injector + alarm counter), Orin.  
PRODUCTION APPLICATION: Safety monitors on intermittently-connected edge fleets — determines whether the adoption gate must live on a *different radio node* than the learner, a concrete hardware-partition decision for Paper 12 deployments.

---

### Notes on what "learning" is in each (per your seat)
| # | learning object |
|---|---|
| 1 | integer **weights** + per-update ledger |
| 2 | **ledger / adoption history** (weights proposed but gated) |
| 3 | **seed + refusal policy** (order as hidden state) |
| 4 | **seed library** (geometry prior) vs locally grounded policy |
| 5 | **per-board policy**, explicitly *not* weights |
| 6 | **ledger hysteresis state**; wearable learns nothing (witness only) |
| 7 | **serialised integer updates** (global weights, remote ordering) |
| 8 | **gate statistic** (e-process state), not weights |

Ideas **5** and **6** are the two deliberately non-extensions: 5 turns "disagreement detection" into a *decision about whether to converge at all* using the CSI sensor as the environment oracle (new object = divergence-optimality, not holonomy-as-detector); 6 uses the unassigned wearable as a *path-born third ledger* to audit reset amnesia — no capability 1–11 measures a moving witness, and it inverts the usual "more compute = better predictor" assumption with a pre-stated 0.08 / 0.25 MAE split. Both only exist because there are **two dual-silicon boards + a CSI sensor + a wearable + asymmetric GPU hosts in one house with a walking person**.
