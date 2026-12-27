# deadband-filter — synergy note (Crew C, 2026-12-27)

- **What:** report-on-exception deadband with pinned strict-boundary
  semantics, provable suppressed-error bound, heartbeat staleness,
  integer variant, hysteresis switch. `no_std`, zero deps.
  crates.io + github.com/SuperInstance/deadband-filter
- **Synergies:** telemetry gates for Thor/Orin sensor streams (report
  only real change, receiver error bounded by width); anti-flap layer
  under plato-threshold / ternary-pid (deadband first, control second);
  agent-loop change detection — wake a seat only when state moved more
  than width, with heartbeat proving liveness; pairs with fuel-meter
  (deadband decides *whether* to spend, fuel bounds *how much*).
- **Checksum:** proving ground 5e5375fa2de4cc9c, identical Thor/ProArt.
