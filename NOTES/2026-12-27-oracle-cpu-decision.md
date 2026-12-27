# 2026-12-27 oracle cpu decision models

Casey: keep wide on platforms; CPU decision models on small Oracle box, constraint-aware, SuperInstance-native.

Measured on Oracle aarch64 (4 cores, load 0.1): every estate decision primitive runs always-on rates CPU-only (deadband 3.4ns, e-process 12.1ns, alloc+cert 317ns, GBDT 3.1us, MPC 4.4us; Shapley MC 142us is the only budget-needing one). RSS 2.5MiB whole bench.

Governor proving ground: unconstrained greedy 93,998 cap violations/300k ticks; constraint governor 0 at 0.9998 utility, 58ns/tick. Snap deadband must be sized to volatility.

Innovative prototypes: e-value currency false-alloc 0.046 vs peeked-p 0.407; holonomy disagreement detection 1.000 vs vote margin 0.472; ternary abstention error 0.286->0.167 at 0.509 coverage; conservation alloc 0.913 greedy (honest negative static); sheaf residual tied pairwise (honest tie).

New crates public, publish queued via sequencer: e-currency, constraint-governor (textbook README + CONTRACT, tests/doctest/clippy clean). Full doc: ORACLE-CPU-DECISION.md incl open questions. Feed decision paper, do not duplicate.
