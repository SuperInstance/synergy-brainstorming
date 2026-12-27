# 2026-12-27 — obstruction-consensus (COMBINATIONS #9)

Built: [obstruction-consensus](https://github.com/SuperInstance/obstruction-consensus)
0.1.0 — agreement as measurement: disagreement = ||delta x||^2.
measure() Hodge-splits an edge flow into gradient (score-explainable) +
cycle (obstruction) parts, weighted, exact, disconnected-safe;
holonomy_affine/holonomy_angles compose transforms around cycles (NaN never
passes); Certificate::gossip gives lambda2, contraction and predicted
rounds-to-epsilon (None when disconnected — no fake number); Transport trait
+ Gossip/LeaderBroadcast + drive_to_zero trace (Raft as transport, protocol
serves measurement); ternary_vote_obstruction for the ternary reading.

Parity: hodge-consensus README flow is pure gradient (scores -1,0,1);
rock-paper-scissors is pure cycle (fraction 1.0); holonomy identity 5-cycle
deviation 0, one offset tile deviation exactly 0.25; ternary 3-accept/
1-reject vote energy 3.0; certificate rounds bound verified against gossip
simulation (path-4 lambda2 0.5857864376).
Proving checksum 12f0339cb957078b identical ProArt + Thor (16-ring cycle
energy exactly 4.0, lambda2 0.152240935, 546 gossip rounds). 8 parity tests,
clippy -D warnings + fmt clean, zero deps, MIT. Not BFT; gradient-shaped
lies are invisible to geometry — stated in README. Originals untouched.
