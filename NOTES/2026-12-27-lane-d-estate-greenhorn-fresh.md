# 2026-12-27 — lane D estate beginnings #5–#7 + entropy-code; greenhorn fresh-context cell

## Estate beginnings finished (deficits/bugs first)

Next four from ESTATE-BEGINNINGS.md ranking, all pushed GitHub public,
MIT, textbook README + CONTRACT.md + example, fmt/clippy/test green on
ProArt, enqueued to the publish sequencer ONLY (ENQUEUE-lane-d-estate-
20261227.txt; sequencer restarted pid 514639, new=62). Not yet on
crates.io — sequencer pace decides; registry-verify is its job.

- **lau-scheduling-theory** (#5) b764871, 72 tests. Theorem audit vs
  brute force (SPT/EDD/WSPT/Johnson/Moore–Hodgson/LPT bound/B&B).
  Bugs: RCPSP released resources instantly (capacity violated while
  claiming feasibility) → real serial SGS; preemptive EDD wasn't
  preemptive and idled for early-due jobs → event-driven EDF;
  SPT-with-precedence double-Reverse heap popped the *longest* ready
  job; max_lateness folded from 0 erasing slack; order evaluation
  ignored release dates; agent fleet least-loaded instead of
  earliest-finish + silently dropped unassignable tasks; Moore/B&B
  ignored releases (now panic — theorem scope); unused nalgebra dropped.
- **ternary-pareto** (#6) da2bbfb, 33 tests. Bugs: conflict sign
  ignored direction (perfect speed/energy tradeoff scored −1
  alignment); hypervolume Monte Carlo in 3D+ and weight-scaled →
  exact recursive slicing, weight-invariant; missing/NaN strategies
  joined the front, rejected inserts could evict members; optimizer
  fed objective values back as parameters + stale tournament
  evaluation → NSGA-II elitist rank/crowding, spaces separated;
  γ+η=C README fiction cut.
- **tropical-algebra → crate `tropical-semiring`** (#7) c2b3b16 +
  f8e292c CI clippy, 14 tests. crates.io name `tropical-algebra`
  belongs to another author, hence rename. Bugs: README called
  nonexistent `m.multiply()`; acyclic eigenvalue returned 0.0 (now
  −∞); "eigenvector" satisfied no equation → Kleene-star critical
  column, equation pinned (critical-node criterion itself needed the
  strict star — identity diag fooled the first fix); root
  multiplicities dropped; from_relu(&[]) was constant 0, non-scalar
  layers silently truncated; conservation ratio/Fiedler retracted;
  ReLU claim cut to exact scalar-chain statement. CI added (none existed).
- **entropy-code** (runner-up) 10e81d2, 47 tests. Bugs: cross-entropy
  /KL silently skipped q=0<p terms (now +∞); Shannon lengths called
  "optimal" → renamed + true Huffman; fake package-merge capped then
  exceeded its own cap → real package-merge, both brute-force pinned;
  arithmetic coding had no decoder and a fake roundtrip test →
  explicit FrequencyModel encode/decode roundtrip; short-stream
  decoder misalignment; duplicate-symbol overwrites; hello-world
  binary removed.

Pattern across all four (same as lane F's first four): the sketch's
README/API claimed one step more than the code — optimality,
preemption, feasibility, equivalence. Finishing = shrinking claims
to what tests pin, or building the missing machinery where the
theorem is real (package-merge, serial SGS, exact hypervolume).

Synergy: tropical-semiring is the max-plus timing dual of
lau-scheduling-theory's precedence graphs; entropy-code is the
length-accounting instrument under entropy-codec's choices;
ternary-pareto's exact hypervolume is the comparison metric
bayesopt-core-style search lacks. Next estate picks: sheaf core
(#8, combine three sketches), crdt core (#9), algebraic-geometry
audit (#10), spectral-deadband runner-up.

## Greenhorn fresh-context cell (Qwen3-0.6B Q8 CPU, temp 0, same 5 tasks/scorer)

Stage 1 picks from PARTS (as lane C); stage 2 in a FRESH conversation
(no stage-1 history, no catalog): recipe only vs recipe+contracts of
the recipe's bricks. Both retrieved-recipe (by pick-overlap) and
hand-matched variants, to separate retrieval poison from contamination.

| cell | mean /10 | per task |
|---|---|---|
| fresh retrieved-recipe | **2.80** | [4,0,5,1,4] |
| fresh retrieved-recipe+contract | **2.80** | [4,0,5,1,4] identical |
| fresh hand-recipe | **7.40** | [6,9,9,9,4] |
| fresh hand-recipe+contract | **7.20** | [7,7,9,9,4] |
| (prior) contaminated two-stage retrieved f | 3.75 | |
| (prior) catalog+hand-recipe c | 8.20 | |

Verdicts:
1. **Fresh context does not rescue retrieval.** Retrieved recipe was
   wrong for 4/5 tasks (recipe 06 via laundry-list picks, same poison
   as lane C) and fresh stage 2 scored *worse* than contaminated
   (2.80 vs 3.75): without the catalog there is nothing to fall back
   to, and the wrong recipe anchors completely. The poison is
   retrieval, not stage-1 commitment in history.
2. **Contract tier adds nothing on top of recipe at 0.6B** — identical
   scores retrieved, −0.20 hand, at ~3× prompt tokens (hand mean
   prompt ~660 → ~2000 tok). T2 hand+contract dropped
   certified-spectral-gap (its contract is still a missing
   placeholder — 8/24 contracts missing, incl. deadband-filter,
   fuel-meter, certified-spectral-gap) and fell 9→7; T1 gained
   format/wiring but dropped a brick, 6→7. Contracts neither rescue
   a wrong recipe nor improve a right one at this scale.
3. **Catalog contributes +0.80 over recipe alone** (8.20 vs 7.40
   hand): REJECTED/format/wiring scaffolding lives in the catalog
   tier, not the recipe. Recipe-only fresh T1 wiring degenerated
   ("WIRING: 1, 2, 3, 4, 5").
4. Qwen4 cell not run: not free (GPU 98%, qwen3-coder loaded;
   Coder-Next pipe untouched). 0.6B CPU server stopped after run.

Harness: run_fresh.py + results-fresh-0.6b.json on Thor
~/greenhorn-twostage-20261227/ (reuses run_twostage scorer/tasks).
Single greedy run per cell, no variance estimate. MIT.
