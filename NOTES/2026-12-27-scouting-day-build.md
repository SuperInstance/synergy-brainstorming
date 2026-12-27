# Scouting/estate daytime build (2026-12-27 ~08:30-08:40 AKST)
Claim e359ce9 first. Built remaining TRENDING queue + estate runner-up as
7 zero-dep MIT crates, textbook README (near-miss/goes-with/help-improve/
absence/limitations) + CONTRACT + proving example + docs/PROVING-GROUND +
CI green 7/7, fmt/clippy -D warnings/test+doctest green Thor aarch64 AND
ProArt x86_64 with identical proving numbers/checksums, GitHub public,
enqueued ENQUEUE-scouting-day-20261227.txt (STATUS ENQUEUE-ADD new x7).
No direct publish; sequencer sole publisher.
- effect-handler-core (#16): Ask/Spend/Emit/Random handlers, overspend
  refusal charges nothing, trace replay cert; value=43 spent=21
  checksum 43b1b5921c620199.
- ivm-core (#17): join/group-by delta maintenance, verify==recompute;
  50k deltas join_rows=340579 rows_examined=1045674 verify=true/true.
  Bug caught by fuzz: zero-count group pruning lost running sum when
  deletes preceded inserts; fixed + regression.
- abm-core (#25): SoA SIR, per-agent seeded draws, conservation audit;
  peak=165 final S84/I0/R916 audit_failures=0 checksum 005201862baddbcf.
  O(n^2) scan stated.
- synthetic-tabular (#29): Gaussian copula + DP epsilon ledger kept as
  separate claims (samples NOT DP, stated); corr 0.8036->0.8109,
  KS 0.018/0.012, DP mean err 0.0025 @eps=0.5, overspend refused.
- durable-workflow-core (#30): hash-chained event log, crash-at-every-
  prefix cert, forged-consistent-chain fails audit; recovered 1335,
  effects exactly 5.
- transfer-entropy-est (estate): surrogate significance + sparsity
  refusal; 10%-flip channel TE 0.5232 vs analytic 0.5310, p=0.005,
  reverse 0.0004 p=0.085.
- math-anim-core (#18): exact-endpoint morphs to deterministic SVG;
  hexagon area dip 2.598->2.424->2.598 measured/stated, endpoints exact.
Rejected: CAS #28 (egg Rust-native), conserved-capacity (IP caution),
quasi-uniform/minorized-TV (papers lane), sheaf/CRDT cores (overlap
built), headless browser #27 (XL).
Remaining TRENDING: #27 only. ESTATE next: spectral-deadband,
warp-vote-consensus, algebraic-geometry audit (#10), si-diagnostics core.
Local/Thor/Oracle estates cleaned; ProArt clones kept for sequencer.
