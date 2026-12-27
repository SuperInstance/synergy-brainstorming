# 2026-12-27 sensor geometry

Snap sampling measured: tilt ZOH RMSE ~0.6x fixed at equal budget, max error bounded by construction; range snap+confirm 1.5-5x, edge latency ~14ms vs up to 360ms. Losses: offline interpolation, outlier magnet without confirm, noise chatter sigma>delta/3, burst budget blow-up, proximity-adaptive lost to fixed. Exact rotors buy determinism not accuracy (f64 2e-12 rad best; exact zero norm drift). Crate: sensor-geometry 0.1.0 (no_std, zero deps, 34+7 tests, CI green), publish finisher armed vs 429. Full write-up: SENSOR-GEOMETRY.md.
