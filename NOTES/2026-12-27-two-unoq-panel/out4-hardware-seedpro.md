---
## Experiment 1: Energy as native constraint ledger
CLAIM: The gamma+H=C constraint governor operates with zero budget violations when the ledger currency is measured millijoules, not bytes or compute ticks.
KILL TEST: Run governor on Uno Q #1 for 12 hour continuous load, measure board power at 100Hz over USB. Claim dies if >0 violations over 1mJ occur, or governor runtime overhead exceeds 1.2% of total energy drawn.
HARDWARE: Uno Q #1, Orin host, Thor for logging
PRODUCTION APPLICATION: Battery edge nodes that will never drain below hard reserve, no unexpected hard shutdowns.

---
## Experiment 2: Dual vantage CSI through-wall counting
CLAIM: Two 2.4GHz CSI sensors separated by 20ft with an intervening radio path will count walking people through 2 interior drywall walls with <10% total count error and zero false positives, which no single CSI sensor can achieve.
KILL TEST: 50 controlled walking passes between ProArt and Orin, with 1/2/3 people per pass, plus 4 hours empty room baseline. Claim dies if total count error >12%, or any false positive trigger occurs during empty baseline.
HARDWARE: ESP32-S3, Uno Q #1, Uno Q #2, ProArt, Orin
PRODUCTION APPLICATION: Camera-free uncalibrated occupancy counting for homes, elder care and offices.

---
## Experiment 3: Deadband sync over obstructed real radio
CLAIM: Deadband-sync delta=2 will maintain state agreement within 5% across 20ft human-obstructed WiFi while consuming <1/50th the energy of always-sync.
KILL TEST: Run identical state estimator on both Uno Q boards, have a person walk continuously back and forth across the radio path for 1 hour. Claim dies if state diverges >7% at any point, or average energy per sync tick is >2% of the always-sync baseline.
HARDWARE: Uno Q #1, Uno Q #2, ESP32-S3 for path obstruction logging
PRODUCTION APPLICATION: Distributed sensor networks that do not break agreement when someone walks between nodes.

---
## Experiment 4: MCU immutable energy audit *[new direction, not existing capability]*
CLAIM: A 1MHz STM32U5 MCU can maintain a perfect energy ledger for its host Linux SoC, and detect hidden malware load on the SoC with <2ms latency, which the Linux kernel itself cannot do.
KILL TEST: Inject 100 random unannounced workload spikes on the Uno Q #2 Linux side. The MCU only measures total board power at 1kHz. Claim dies if <98/100 spikes are detected, or any detection takes longer than 5ms.
HARDWARE: Uno Q #2, ProArt
PRODUCTION APPLICATION: Immutable power audit for edge devices, defeat of malware that hides CPU usage from the operating system.

---
## Experiment 5: Plato timing stability threshold *[new direction, not existing capability]*
CLAIM: There exists a minimum global beat cadence below which distributed deadband sync will never desynchronise, regardless of radio interference level.
KILL TEST: Broadcast beat clock from Thor, sync both Uno Q boards, ESP32-S3 and ESP32-C6. Sweep beat period from 10ms to 10s, run continuous WiFi jam load on the C6. Claim dies if no period exists that produces zero desync events over a 24 hour run.
HARDWARE: Thor, Uno Q #1, Uno Q #2, ESP32-S3, ESP32-C6
PRODUCTION APPLICATION: Universal base clock for edge fleets that requires no GPS, NTP or precision oscillators.

---
## Experiment 6: Cross-host tiny companion guard
CLAIM: A 128kiB tiny companion model running on the Orin MCU can reject unsafe inference outputs from the ~50x larger Thor GPU, with zero missed violations and <0.3% false rejects.
KILL TEST: Run 100,000 inference samples from Thor, including 1000 intentionally corrupted adversarial outputs. Claim dies if >0 violations are missed, or >300 false rejects occur.
HARDWARE: Thor, Orin, Uno Q #1
PRODUCTION APPLICATION: Local unhackable safety guard for large remote GPU models that cannot be trusted.

---
## Experiment 7: Cross-device relam hysteresis prediction
CLAIM: The hysteresis operating gap measured on one edge node will predict the gap on an identical second node to within 12%, before the second node has ever been loaded.
KILL TEST: Sweep load curve up/down on Uno Q #1, measure gap. Predict gap for Uno Q #2. Run identical sweep on #2. Claim dies if prediction error >18%.
HARDWARE: Uno Q #1, Uno Q #2
PRODUCTION APPLICATION: Pre-deployment failure prediction for mass produced edge hardware, no burn-in required.
