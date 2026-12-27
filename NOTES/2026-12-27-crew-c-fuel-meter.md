# fuel-meter — synergy note (Crew C, 2026-12-27)

- **What:** runtime-free fuel metering — atomic charge-before-work,
  hierarchical split/refund budgets with conservation invariant,
  deterministic cost tables, metered iteration, atomic SharedFuel.
  Zero deps. crates.io + github.com/SuperInstance/fuel-meter
- **Synergies:** budget primitive under agent loops / mcode seats
  (split a slice per sub-agent, refund unused, audit conserved);
  deterministic cost table = replayable run accounting for
  constraint-budget / gamma+H=C ledger work; pairs with
  deadband-filter (whether to spend x how much); SharedFuel for
  worker pools sharing one token/time budget without overdraft.
- **Checksum:** proving ground d752361c9afaf2e1, identical Thor/ProArt.
