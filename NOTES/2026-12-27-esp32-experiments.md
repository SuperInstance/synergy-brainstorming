# 2026-12-27 — ESP32 fleet: ranked experiment plan per board

Casey has five ESP32 boards in hand (photo, left→right) and will plug
in whichever we rank highest. Hosts available: Thor, Orin, ProArt.
This plan ranks by *information per hour of bench time*: the boards
that retire paper 08's simulation-only debt come first.

## The fleet (identified from the photo)

| # | Board | Silicon facts that matter |
|---|---|---|
| 1 | Seeed XIAO ESP32 (tiny, USB-C) | Smallest form factor; minimal pins/power; the only board you can tape to a person or a door |
| 2 | Dual-USB-C dev board, CH343 UART — ESP32-C6 class | RISC-V single-core, Wi-Fi 6, 802.15.4 (Thread/Zigbee); CH343 bridge means easy serial from any host |
| 3 | ESP32-S3-WROOM-1 dev board (dual USB-C, native USB) | The CSI target: dual-core Xtensa, 512 KB SRAM, native USB, vector instructions; RuView's reference platform |
| 4 | ESP32-WROOM-32 dev board | Classic dual-core ESP32, micro-USB era design, full CSI support, ESP-NOW mature |
| 5 | ESP32-WROOM-32D dev board | WROOM-32 with external-antenna variant module; same silicon class as #4 |

## Host assignments (what Casey plugs where, and why)

1. **ESP32-S3 → Thor. First plug, highest value.** Paper 08 was
   written *for* this chip and every number in it is still a host
   simulation. The S3 is also the RuView-rewrite node, and the
   rewrite's whole claim is throughput to a training model — the
   Thor is the training model. Short wire, big GPU, no network in
   the measurement path.
2. **ESP32-WROOM-32 → Orin. Second plug.** The multi-node
   experiments need a second CSI node on a *different host* so the
   inter-node link is a real link, not loopback. Orin is the front
   room and currently the least loaded box; a WROOM-32 there is the
   sensor-pair partner and the tells/ESP-NOW bridge.
3. **XIAO → held in reserve as the mobile/worn node.** Not plugged
   into a bench host permanently. Its value is placement: worn by a
   person or stuck on a moving object (boat hatch, door), battery
   powered, reporting to whichever fixed node hears it. Bench time
   for the XIAO is flashing + a soak test only.
4. **ESP32-C6 board → ProArt.** The diversity seat: RISC-V, so every
   `no_std` crate claim gets a third architecture check (after
   Xtensa and the Uno Q's silicon), and Wi-Fi 6 / 802.15.4 makes it
   the only board that can test whether snap discipline survives a
   *different radio stack*. ProArt is its host because the ProArt
   lab lane already runs the small-substrate work.
5. **WROOM-32D → spare / second pair node.** Unplugged until the
   sensor-pair work needs a third fixed node or the #4 board is
   busy; its external antenna also makes it the range-test board
   when the pair experiments move apart.

## Ranked experiments

### Rank 1 — Paper 08 E1→E3 on-device ladder (S3 on Thor) — retires the sim debt
Everything in paper 08 is simulation: csi-snap's sim says 134,400 B
fixed vs 23,584 B snapped over the reference trace (5.70×), breathing
peak recovered at 0.25 Hz; deadband-link's sim says packets 520→312,
drops 1,201→0, staleness 82.9 s→4.2 s, alarm latency 85.8 s→2.2 s.
None of it has touched hardware (the Uno Q addendum is still
bring-up). The ladder, in order:
- **E1 (device, sensing only):** csi-snap pipeline on the S3 — real
  CSI capture, snap+deadband gating on-node, bytes/state counted
  against the fixed-rate baseline recorded simultaneously. Kill:
  on-device byte saving <2× at equal event fidelity (paper 08 H1's
  own falsifier, applied to hardware).
- **E2 (device, power):** current draw separated by state (TX / RX /
  idle-detector) over a 1-hour soak; H3's test — radio energy saving
  must be ≥½ the byte saving or the detector is the story, not the
  uplink.
- **E3 (device, tells):** physical CSI detector miss-rate swept
  (occlusion, distance, orientation); snap vs snap+deadline vs fixed
  on fidelity. H4's hardware edition: snap+deadline must bound loss
  within 2× of fixed while keeping ≥50% of the byte saving.

### Rank 2 — RuView constraint-native rewrite (S3 on Thor) — the flagship
Full design: papers programme, paper 08 addendum
`RUVIEW-CONSTRAINT-REWRITE.md`. One line: RuView's CSI sensing kept,
its fixed-rate streaming replaced by csi-snap gating + deadband-link
budgeted transport, feeding the Thor training model a snapped,
ledger-accounted stream. Central claim and kill criteria live in the
design doc.

### Rank 3 — Multi-node pair (S3 ↔ WROOM-32, Thor ↔ Orin hosts)
- Two boards as a CSI sensor pair: each snaps locally, deadband-link
  runs *between* them over the real LAN/WiFi path; measure pair
  agreement on presence/breathing events vs either node alone, and
  bytes per agreed event.
- **Uno Q joins as third node when it is up** — different silicon
  entirely (its queue-crate work is already directed), making the
  pair a three-architecture sensor set with one accounting.
- The question this prices: does a second snapped node buy fidelity
  cheaper than a higher rate on one node? (Seeded-logic angle: node
  placement/rate pairs are a seed space; later.)

### Rank 4 — C6 diversity checks (ProArt)
- Port check: sensor-geometry / deadband-filter / csi-snap core
  build and run on RISC-V ESP32-C6 — the `no_std` claims get a
  third ISA.
- Radio-stack check: does the snap byte saving survive Wi-Fi 6
  target-wake-time behaviour, or does the radio's own power
  discipline eat it? (H3 on a hostile stack.)

### Rank 5 — XIAO worn-node soak (as needed)
- XIAO taped/worn as the moving-subject node against a fixed S3:
  the first *human-motion* CSI trace this programme records, which
  is also the reference trace paper 08's E1 rerun is owed.
- Battery life under snap vs fixed at equal fidelity — the worn
  node's whole reason to exist is joules.

## Sequencing note
Rank 1 and Rank 2 share the S3 and the Thor: run E1 first (it is
the rewrite's baseline measurement), the rewrite builds on E1's
harness. Rank 3 waits only for the WROOM-32 to be plugged into the
Orin. Nothing here waits on the Uno Q; it joins Rank 3 when alive.

Licence posture unchanged: RuView MIT (reuse with attribution),
NoModem AGPL stays out of all artefacts, no outreach to either
author without Casey's word.
