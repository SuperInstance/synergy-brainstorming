# Estimation Ledger

Companion to `2026-12-27-estimation-protocol.md`. One row per dispatch. Protocol §4 defines the columns and the calibration metric; §6 defines how these rows distil into per-seat capability profiles.

## Preamble — the 2026-12-27 retroactive baseline

Method: rows reconstructed from the coordinator's own record of 2026-12-27 — dispatch times from the coordinator's dispatch messages (AKST) and completion times from the worker handoff timestamps (UTC, converted). Accuracy ±2 min. "Actual duration" is dispatch → delivered report; it includes queueing and connection delays (notably the saturated house pipe), which is correct for calibration: the check-in Casey experiences includes them too.

**The headline finding: predicted duration = NONE for every row.** A full day of fleet work — 23 completed dispatches reconstructed below, 5 more still open at the time of writing — ran with zero recorded estimates. Every error cell is therefore *unmeasurable*, and that unmeasurability is itself the baseline datum: before 2026-12-27 16:16 AKST, the fleet's estimation error was not large or small; it was *undefined*. The protocol's honest era starts with the first dispatch carrying the §1 header.

Secondary findings the reconstruction *can* support:

- **Scans are S and fast** (1–9 min) when the route is direct — and the same scan becomes L (82 min) when the route crosses the flaky ProArt hub. Route, not task, set the duration: the driver field exists for exactly this.
- **Negative results cost as much as positive ones.** Proving the second Uno Q had *never enumerated* took 79 min; proving a cable carried no data took three separate scans. Absence is a full-price measurement.
- **Pipe-bound XL work dominates the day's wall-clock** (ProArt lab lane, 5 h 26 m) while consuming little agent attention — size and duration decouple completely under a shared-resource driver.
- **One row is suspiciously fast** (Orin headless, ~1–2 min for live changes + verification + push). Recorded as derived; flagged here rather than silently trusted — a completion timestamp marks report delivery, and this one may mark a report written from pre-staged work.

## Baseline rows — 2026-12-27 (all RECONSTRUCTED; no predictions were recorded)

| # | Dispatch | Size (retro) | Predicted | Check-in pred. | Actual duration | Duration err | Check-in err | Lesson |
|---|---|---|---|---|---|---|---|---|
| 1 | ESP32-WROOM-32D scan #1, Orin | S | — none — | — none — | ~1 min | unmeasurable | unmeasurable | Zero-enumeration signature read correctly first try |
| 2 | 32D rescan after cable swap, Orin | S | — none — | — none — | ~1 min | unmeasurable | unmeasurable | Repeat scans are near-free; the desk step between them is the real latency |
| 3 | ESP32-S3 bring-up scan, Thor | S | — none — | — none — | ~5 min | unmeasurable | unmeasurable | First S3 absence measurement |
| 4 | S3 rescan, Thor | S | — none — | — none — | ~2 min | unmeasurable | unmeasurable | — |
| 5 | S3 scan on known-good cord, Thor | S | — none — | — none — | ~3 min | unmeasurable | unmeasurable | Cord theory killed by LED + this scan together |
| 6 | Relam push + build-out (3 children) | L | — none — | — none — | ~80 min | unmeasurable | unmeasurable | Multi-child jobs land near the top of L |
| 7 | ProArt lab lane (Dory GGUF + lattice + micro-train) | XL | — none — | — none — | ~326 min | unmeasurable | unmeasurable | Driver was the pipe (2.7 GB at KB/s rates), not the work |
| 8 | Orin cross-substrate run (3 experiments) | L | — none — | — none — | ~92 min | unmeasurable | unmeasurable | Three experiments ≈ one L, not three M — shared setup amortises |
| 9 | S3 ROM download-mode scan, Thor | S | — none — | — none — | ~8 min | unmeasurable | unmeasurable | ~3 min of it was connection setup over the saturated pipe |
| 10 | S3 power-on-strapping scan, Thor | S | — none — | — none — | ~7 min | unmeasurable | unmeasurable | Same connection tax as #9 |
| 11 | S3 detection on ProArt (Windows + WSL) | L | — none — | — none — | ~82 min | unmeasurable | unmeasurable | An S-shaped task at L duration: the Thor-hub route was the driver |
| 12 | Uno Q detection, Orin | S | — none — | — none — | ~4 min | unmeasurable | unmeasurable | Clean attach, first host where the board simply worked |
| 13 | Device-docs push (Oracle clone re-sync) | S | — none — | — none — | ~2 min | unmeasurable | unmeasurable | Gate clearance pre-given; push itself is trivial |
| 14 | Uno Q adb install + handshake, Orin | S | — none — | — none — | ~3 min | unmeasurable | unmeasurable | Retired a 45-min "offline" mystery as a previous host's fault |
| 15 | Paper 12 proposal (auditable self-improvement) | M | — none — | — none — | ~2 min | unmeasurable | unmeasurable | Retro-sized M, ran at S speed — writing lanes are faster than the class assumes |
| 16 | Uno Q unblock + queue-remake crate | XL | — none — | — none — | ~122 min | unmeasurable | unmeasurable | Included a full crate build + enqueue; route discovery was the work |
| 17 | Uno Q actualisation, Orin | M | — none — | — none — | ~17 min | unmeasurable | unmeasurable | Mid-M; board-side toolchain already present |
| 18 | ESP32-S3 actualisation, ProArt | M | — none — | — none — | ~26 min | unmeasurable | unmeasurable | Top of M; ended on a physical desk step, correctly identified |
| 19 | Uno Q password-expiry override | M | — none — | — none — | ~7 min | unmeasurable | unmeasurable | Retro-sized M, ran at S speed — known-procedure work |
| 20 | Two-Uno-Q brainstorm (5-seat panel + synthesis) | M | — none — | — none — | ~8 min | unmeasurable | unmeasurable | Panel parallelism collapses wall-clock; cost ≈ $0.03 |
| 21 | Uno Q #2 bring-up, ProArt | L | — none — | — none — | ~79 min | unmeasurable | unmeasurable | Negative result at full L price: never enumerated, proven thoroughly |
| 22 | Orin made truly headless | S | — none — | — none — | ~1–2 min | unmeasurable | unmeasurable | FLAGGED: implausibly fast for its contents; may reflect pre-staged work |
| 23 | S3 replug check, ProArt | S | — none — | — none — | ~9 min | unmeasurable | unmeasurable | Strap still latched; fallback (COM port) identified |
| 24 | Duet hardest-problems lane | XL | — none — | — none — | OPEN at writing (>36 min) | — | — | First lane to receive a standing check-in/nudge regime (16:14) — before any estimate existed |
| 25 | Thor/4050 experiment engine (standing queue) | XL | — none — | — none — | OPEN at writing | — | — | Queue-shaped work: check-in cadence is the only meaningful estimate |
| 26 | Edge-fleet experiment queue (Q1–Q5) | XL | — none — | — none — | OPEN at writing | — | — | — |
| 27 | Fleet actions (Oracle prune / Orin mcode check / Coder-Next restart) | M | — none — | — none — | OPEN at writing | — | — | Three S tasks bundled as one dispatch — bundling hides per-item timing |
| 28 | Thor model inventory | M | — none — | — none — | OPEN at writing | — | — | — |

## Ledger proper — entries from the first §1-header dispatch onward

| Dispatch | Size | Predicted duration | Predicted check-in (AKST) | Actual duration | Actual report (AKST) | Duration err % | Check-in err (min) | Lesson |
|---|---|---|---|---|---|---|---|---|
| _(first entry pending)_ | | | | | | | | |

## Calibration reviews

- Review at 50 honest-era rows, then every 50: per-class median signed error, check-in error distribution, profile updates per protocol §6.
- Baseline (2026-12-27, reconstructed): n = 23 completed + 5 open; predictions recorded: **0**. Median error: undefined. That is the number to beat.
