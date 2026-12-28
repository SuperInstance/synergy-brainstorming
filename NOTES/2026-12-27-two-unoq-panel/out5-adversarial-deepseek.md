# Adversarial review: what dies first on real distributed hardware

Framing note before the list: the fleet's most dangerous shared property is that **all nodes share one house's power rail, one WiFi airtime, and one thermal environment.** Every capability proven in sim assumed either independence (e-process) or a single substrate (relam, deadband-sync, lattice). The attacks below are ordered by "cheapest kill first." I have pre-stated kill numbers; if a number is met, the capability is dead as stated and the negative is the paper.

---

### 1. e-process fleet false-alarm rate dies under shared-house correlated noise

CLAIM: The measured fleet false-alarm rate of 0.035 (sim) will NOT survive real correlated noise across Thor/Orin/ProArt/Uno Q #1/Uno Q #2 — the observed fleet-wide false-alarm rate will exceed 0.15 when all five run e-process monitors on the same 60 Hz house load (HVAC cycling, fridge compressor, WiFi retransmit storms).

KILL TEST: Run 5 e-process monitors (one per node) on a null signal (constant-temperature thermistor or idle CSI amplitude floor) for 10⁴ seconds wall-clock, twice: (a) all nodes on house power simultaneously, (b) nodes staggered so only one is active at a time. If fleet-FAR(a) − fleet-FAR(b) > 0.10, the independence assumption is dead and the sim number is an artefact of unshared noise. Deciding number: **ΔFAR > 0.10**.

HARDWARE: Thor, Orin, ProArt, Uno Q #1, Uno Q #2 (all five, both conditions).

PRODUCTION APPLICATION: Any product that claims "anytime-valid monitoring across a sensor fleet" — industrial condition monitoring, multi-camera anomaly detection — must price in correlated noise or it ships a false-alarm machine. A negative here forces the design decision: e-process fleets need either a shared-noise whitening stage or a Bonferroni-style fleet correction, neither of which is in the current math.

---

### 2. Relam law "reset restores state, not behaviour" is a single-device artefact

CLAIM: The 40–85 pp relam gaps confirmed on 3 substrates/3 models will NOT reproduce when the same sweep is run **across** a mesh (state distributed across Uno Q #1 + Uno Q #2 + Thor) — the mesh-level gap will fall below 20 pp (the stated noise threshold), i.e., distribution washes out the hysteresis.

KILL TEST: Replicate the relam sweep on a single board (Uno Q #1 alone, expected gap 40–85 pp — positive control), then run the identical sweep with the ledger split across Uno Q #1 + Uno Q #2 + Thor with a deadband-sync link between them. If mesh gap < 20 pp while single-board gap > 40 pp, the "law" is a single-substrate phenomenon. Deciding number: **mesh gap < 20 pp with single-board control > 40 pp**.

HARDWARE: Uno Q #1, Uno Q #2, Thor (three-node mesh) + single-board control on Uno Q #1.

PRODUCTION APPLICATION: If the law survives distribution, it is a genuine design constraint for any stateful control system deployed across nodes (fleet-wide rate limiters, distributed admission control). If it dies, every paper citing it as a "law" must be revised to "single-substrate phenomenon" — a directly publishable negative that changes how the fleet's own prior results are cited.

---

### 3. Deadband-sync's 65× byte reduction is a WiFi-jitter artefact, not a mechanism

CLAIM: The 65× fewer-sync-bytes result at δ=2 will NOT survive when the link is a real WiFi link with jitter (Thor↔ProArt, 20 ft, person walking) — measured byte reduction will drop below 10× because the deadband threshold is being crossed by jitter, not by state drift, and the "cliff at δ≥4" will move to δ≥2.

KILL TEST: Run deadband-sync Thor→ProArt over (a) loopback/localhost, (b) wired Ethernet if available, (c) WiFi with a person walking the path every 30 s. Compare byte reduction at δ ∈ {1,2,3,4,6}. If WiFi reduction at δ=2 < 10× (vs ≥40× on loopback), the mechanism's headline number is a link-quality artefact. Deciding number: **WiFi δ=2 reduction < 10×**.

HARDWARE: Thor, ProArt (WiFi link, person-walking perturbation).

PRODUCTION APPLICATION: Deadband-sync is the fleet's most "product-ready" capability. If its headline number is a loopback artefact, every deployment on real wireless links (which is all of them) needs the threshold re-derived from link statistics, not state statistics. This changes the design decision: deadband threshold must be a function of link jitter, not just state drift.

---

### 4. Lattice bit-identical checksum dies on the Uno Q's dual-silicon bridge

CLAIM: The "bit-identical across 5 devices / 3 ISAs" lattice-training checksum will NOT hold when the same training runs on the **Linux side vs the MCU side** of the same Uno Q — the QRB2210 (ARM64 Linux) and STM32U5 (ARMv8-M MCU) will diverge on the checksum within 10³ update steps, because the bridge introduces ordering/quantisation differences the 5-device test never exercised (it tested 5 Linux-class hosts, not an MCU).

KILL TEST: Run identical lattice training (same seed, same data) on QRB2210 Linux and STM32U5 MCU on the same Uno Q board, checksum every 100 steps. If divergence occurs before step 10³, the "3 ISAs" claim is really "3 Linux-class ISAs" and the MCU is a fourth, non-conforming substrate. Deciding number: **divergence step < 1000**.

HARDWARE: Uno Q #1 (both silicon sides), with Uno Q #2 as a second-board control.

PRODUCTION APPLICATION: Paper 12's auditable self-improvement proposal depends on bit-identical replay across the learner (Linux) and referee (MCU). If the MCU cannot replay the Linux learner's checksum, the entire referee architecture is unsound as specified. This is the single most important kill test for the fleet's forward-looking proposal.

---

### 5. Tiny-companion violations→0 is a sim artefact; real big-model proposals are adversarial

CLAIM: The tiny-companion's "violations 3,257 → 0" will NOT reproduce when the big model is a real one (Thor's GPU running a real LLM/policy) rather than the sim's synthetic proposer — real proposals will include at least 5 violations per 10³ commits that the tiny companion's {allow, refuse, t-minus, snap} vocabulary cannot express, forcing a 5th output class or a violation.

KILL TEST: Replace the sim proposer with Thor's real model generating proposals against the constraint ledger; run 10³ commits. If uncaught violations > 5, the companion's four-output vocabulary is insufficient and the "→0" is a property of the sim's proposer, not the companion. Deciding number: **uncaught violations > 5 per 10³ commits**.

HARDWARE: Thor (big model) + Uno Q #1 (tiny companion on MCU side) + ProArt (logging/audit).

PRODUCTION APPLICATION: The tiny-companion pattern is the fleet's safety story. If real proposals escape the four-output vocabulary, the product needs a fifth output ("escalate to human") or a richer certificate language — a design decision that changes the companion's interface, not just its thresholds.

---

### 6. Seeded-logic geometry r=0.706 is a search-budget artefact, not geometry

CLAIM: The "geometry is doing the work, not the search" claim (r=0.706 vs 0.024 hash-scrambled control) will NOT survive when the search budget is equalised across geometry and hash-scrambled conditions — at matched budget, the gap will fall below 0.2, meaning the 0.706 was measuring search efficiency, not geometric structure.

KILL TEST: Re-run the seed-picker experiment with the hash-scrambled control given 10× the search budget of the geometry condition. If hash-scrambled r rises above 0.5 (vs 0.024 at equal budget), the geometry claim is a budget artefact. Deciding number: **hash-scrambled r > 0.5 at 10× budget**.

HARDWARE: Thor (search) + Oracle (CPU reference) + ProArt (independent replication).

PRODUCTION APPLICATION: "Seed choice IS the policy" is a strong design claim. If it's a search-budget artefact, the product decision "invest in seed geometry" is wrong and "invest in search" is right — a direct reversal of a design decision.

---

### 7. (NOT an attack — grudgingly admitted new direction) Dual-silicon board as a hardware-in-the-loop referee for a second board's learner

CLAIM: A **cross-board** referee architecture — Uno Q #1's MCU referees Uno Q #2's Linux learner (and vice versa) — will detect at least one class of learner misbehaviour (weight drift beyond ledger bounds) that a same-board referee (Linux learner refereed by its own MCU) misses, because the cross-board referee has no shared clock, no shared power rail, and no shared memory the learner can corrupt.

KILL TEST: Inject a known weight-drift fault into Uno Q #2's Linux learner at step 500. Measure detection latency for (a) same-board referee (Uno Q #2 MCU) and (b) cross-board referee (Uno Q #1 MCU). If cross-board latency ≥ same-board latency, the cross-board architecture buys nothing and Paper 12 should stay single-board. Deciding number: **cross-board detection latency < same-board latency by ≥ 2×**.

HARDWARE: Uno Q #1 + Uno Q #2 (cross-board), with same-board control on each.

PRODUCTION APPLICATION: This is the genuinely new direction the dual-silicon × 2 fleet uniquely enables — a physically independent referee for auditable self-improvement. Positive result: the product is "two boards, one learner, one independent referee" — a shippable safety architecture. Negative result: Paper 12's single-board design is sufficient and the second board is wasted. Either way, a design decision flips.

---

### 8. (NOT an attack — grudgingly admitted new direction) CSI sensing as a ground-truth channel for distributed clock-skew estimation

CLAIM: The ESP32-S3's CSI stream, which is sensitive to **human motion in the room**, can be used as a shared physical reference signal to estimate clock skew between Uno Q #1 and Uno Q #2 to better than 1 ms without any network time protocol — because both boards' WiFi receivers see the same person-walking events, and the cross-correlation of their CSI amplitude envelopes gives a common timebase.

KILL TEST: Have a person walk a fixed path in the room 20 times over 10 minutes. Cross-correlate Uno Q #1's and Uno Q #2's CSI amplitude envelopes (both receiving from the same AP). Compare the cross-correlation-derived skew estimate to a GPS-disciplined reference (or Thor's PTP if available). If skew estimate error > 1 ms, the CSI-as-timebase idea is dead. Deciding number: **skew estimate error > 1 ms**.

HARDWARE: ESP32-S3 (CSI sensor) + Uno Q #1 + Uno Q #2 (both receiving CSI, or both timestamping their own CSI) + Thor (reference clock).

PRODUCTION APPLICATION: This is a genuinely new capability the fleet's specific hardware enables — **physical-layer time synchronization using ambient human motion as the shared signal**. Products: battery-free sensor meshes that sync without NTP, indoor localization that uses the same CSI for both sensing and timing. Positive result is a paper; negative result is a clean "CSI is not a timebase" negative that saves the field from a plausible-sounding dead end.

---

### 9. (NOT an attack — grudgingly admitted new direction) Wearable XIAO as a "canary" for thermal-throttle-induced distributed artefacts

CLAIM: The XIAO ESP32, worn by a person moving between Thor and ProArt, will record a **thermal/RF canary trace** (its own die temperature + RSSI to both hosts) that predicts, with ≥ 0.7 AUC, when a distributed experiment between Thor and ProArt will show a spurious "distributed effect" (defined as a result that flips sign when the canary trace is used as a covariate) — because the canary is the only node that experiences the same thermal and RF environment as the *path* between the hosts, not just the hosts themselves.

KILL TEST: Run 20 distributed experiments (deadband-sync or e-process) Thor↔ProArt while the XIAO is carried along the path. Label each experiment as "spurious" or "real" by re-running with the canary's covariate. If canary-trace AUC < 0.7, the canary is not predictive and the "distributed effect" is not thermally/RF-mediated. Deciding number: **AUC < 0.7**.

HARDWARE: XIAO ESP32 (wearable canary) + Thor + ProArt (distributed experiment pair) + Oracle (analysis).

PRODUCTION APPLICATION: This is the fleet's unique answer to "is the distributed effect real or an artefact?" — a **wearable confound-detector** that any multi-node deployment can carry. Positive result: a shippable diagnostic for edge fleets. Negative result: thermal/RF confounds are not the dominant artefact source, which redirects the fleet's artefact-hunting effort elsewhere (e.g., to clock skew or power-rail noise).

---

### 10. (Attack on the fleet's own methodology) The "honest negative" on deadband-link saturation is itself a link-saturation artefact

CLAIM: The published honest negative — "under link saturation the packet/byte savings did NOT reproduce; the mechanism's value there is prioritisation, not traffic reduction" — will itself fail to reproduce when the saturation is induced by a **different** mechanism (e.g., a competing WiFi stream from the XIAO) rather than by the deadband-link's own traffic — meaning the negative is a property of the saturation source, not of the mechanism.

KILL TEST: Reproduce the original saturation negative (deadband-link on Uno Q #1 under self-induced saturation), then re-run with saturation induced by an external XIAO stream. If the external-saturation condition shows ≥ 20% byte savings (vs the original negative's ~0%), the negative is source-dependent and the "honest negative" must be re-scoped. Deciding number: **external-saturation savings ≥ 20%**.

HARDWARE: Uno Q #1 (deadband-link) + XIAO ESP32 (external saturator) + ProArt (logging).

PRODUCTION APPLICATION: The fleet prides itself on publishing negatives. If a negative is itself an artefact of the experimental setup, the fleet's epistemic brand is damaged — but the fix (source-controlled saturation experiments) is a publishable methodological contribution. This is the most adversarial experiment in the list: it attacks the fleet's own honesty claim.

---

## Summary of design decisions each experiment would flip

| # | Experiment | Design decision flipped if negative |
|---|---|---|
| 1 | e-process fleet FAR | Add shared-noise whitening or fleet correction |
| 2 | Relam across mesh | Re-scope "law" to "single-substrate phenomenon" |
| 3 | Deadband-sync on WiFi | Threshold must be link-jitter-derived, not state-derived |
| 4 | Lattice on MCU | Paper 12 referee architecture unsound as specified |
| 5 | Tiny-companion on real model | Add 5th output class or richer certificate language |
| 6 | Seeded-logic budget control | Invest in search, not seed geometry |
| 7 | Cross-board referee (new) | Ship dual-board safety architecture vs single-board |
| 8 | CSI-as-timebase (new) | Physical-layer sync without NTP vs abandon |
| 9 | Wearable canary (new) | Ship confound-detector vs redirect artefact-hunting |
| 10 | Honest-negative reproduction | Re-scope the negative; add source-controlled saturation |

The two I would run first, if forced to choose: **#4** (kills Paper 12's forward proposal cheaply, on hardware already in hand) and **#1** (kills the e-process fleet claim, which is the fleet's most-cited "anytime-valid" result and the one most likely to be cited by outsiders). Both are ≤ 1 day of wall-clock on existing hardware.
