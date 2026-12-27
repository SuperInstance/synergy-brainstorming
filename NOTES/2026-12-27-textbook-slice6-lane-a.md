# Textbook slice 6 (lane A, 2026-12-27): lau/plato/flux, 15 crates

Upgraded + enqueued via publish sequencer (ENQUEUE-textbook-lpf6-20261227.txt):
lau-algebraic-topology 0.1.1, lau-lie-algebra 0.1.1, lau-network-science 0.1.1,
lau-stochastic-processes 0.1.1, lau-graph-theory 0.1.1, lau-closure 0.1.1,
plato-tile-core 0.1.5, plato-tile-cache 0.1.2, plato-tile-dedup 2.1.1,
plato-tile-priority 0.1.1, plato-threshold 0.1.1, flux-vm-core 0.1.5,
flux-autoscale 0.1.1, flux-ephemeral 0.1.1, flux-keeper 0.2.1.
Recount at start (crates.io, SuperInstance repository): lau 99 published /
89 remaining, plato 61/52, flux 35/26 after slices 1-3.

Errors corrected with regression pins (tests/textbook_invariants.rs each):
- lau-closure eigenvalues_symmetric returned [1,1] for [[1,-1/2],[-1/2,1]]
  (QR iteration cycled); now nalgebra symmetric_eigen. "14 theorems share
  one spectrum / conservation law" claims replaced with honest labels;
  Fokker-Planck drift cancels under symmetrisation (pinned).
- lau-algebraic-topology: pi1(S1/T2/RP2) marked non-abelian; Kuenneth
  dropped free(x)torsion; cohomology_z2 missed Ext term + odd torsion.
- lau-network-science: betweenness centre of 3-path was 2.0; closeness
  now Wasserman-Faust.
- lau-graph-theory: Cheeger bounds used unnormalised Laplacian (false on
  irregular graphs); now normalised/conductance. Bellman-Ford empty panic.
- lau-stochastic-processes: Brownian hitting CDF >1 for a<0; OU stationary
  variance negative for theta<0, div0 at theta=0; Ito verify flaky max-error
  -> seeded RMS.
- plato-tile-priority: drain_level(P0)/reprioritize stranded P2 forever.
- flux-autoscale: backpressure at max fell through to ScaleDown; thresholds
  not configurable (README corrected); licence MIT aligned.
- flux-ephemeral: "sandboxed" is a bool label, no sandbox (README corrected).
- plato-threshold: licence MIT aligned, unused uuid dep removed.
- lau-lie-algebra: description/license/repository were under [lib] (ignored
  by Cargo); moved to [package]. sl_n_root_system(0) underflow.

Skipped: flux-bridge and plato-tile-store repos are Python; their crates
publish from elsewhere. flux-census 0.1.1 (slice 3) failed sequencer publish
with 413 Payload Too Large - still unpublished at slice-6 start.
