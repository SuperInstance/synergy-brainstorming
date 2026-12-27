# Greenhorn retest — which tier carries? (2026-12-27, third shift)

Deficits first: the contract-standard tier barely moves a 0.6B greenhorn;
the recipe tier carries selection+wiring naming almost completely — and
anchors it wrong when the recipe is only the closest match. REJECTED
near-miss routing failed in 19/20 0.6B runs. Wiring *semantics* stay
shallow even at score 9/10 (see failure modes); the deterministic scorer
credits naming+order, not meaning. Qwen4-35B-A3B had not landed by
~03:50 AKST (ollama pull still running), so no Qwen4 numbers. No training.

## Setup

- Model: Qwen3-0.6B Q8 GGUF on Thor CPU (`llama-server -ngl 0 -t 8`,
  GPU was at 96–98% with fleet loops), temp 0, `/no_think`, max 420 tok.
  Bigger model: qwen3.5:9b via Ollama, best condition only, then stopped.
- Catalog: the original lane-d 24-entry PARTS subset (~40 tok/entry),
  verbatim — not the 759-line staged PARTS.jsonl on Thor, for
  comparability with the first measured FAIL (13/24 bricks picked).
- CONTRACT tier = the CONTRACT.md standard excerpt from synergy
  `STANDARDS.md` (~195 words). Caveat: this is the contract *standard*,
  not per-brick contracts; per-brick contracts for all 24 would exceed a
  minimal context and contracts for only the right bricks would leak
  selection. That variant is untested.
- RECIPE tier = the full matching recipe file from synergy `RECIPES/`
  (01/05/06/08; identical mirror claimed in superinstance). T5, the
  original sensor-loop task, has no exact recipe; it got recipe 08
  (closest) on purpose, to test transfer vs copying.
- Tasks (5, same all conditions): T1 bounded loop (01), T2 spectral-gap
  certificate (06), T3 conservation audit (05), T4 snap-sampled sensor
  (08), T5 original sensor loop (closest: 08).
- Scoring per task, /10, deterministic: 5×selection-F1 vs expected core
  slots (named alternates accepted) + 3×wiring (core bricks named in
  WIRING, coverage × order) + 1 correct REJECTED near-miss not also
  selected + 1 format (sections present, no invented bricks, sparse).
  Single greedy run per cell; no variance estimate.

## Results — Qwen3-0.6B, mean /10 over 5 tasks

| condition | mean | precision | recall | wiring | bricks picked (of 120 slots) | rejected ok | format ok |
|---|---|---|---|---|---|---|---|
| a PARTS alone | 3.79 | 0.35 | 0.63 | 0.57 | 27 | 0/5 | 0/5 |
| b PARTS+CONTRACT | 4.48 | 0.37 | 0.77 | 0.60 | 27 | 0/5 | 1/5 |
| c PARTS+RECIPE | 8.20 | 0.90 | 0.87 | 0.87 | 12 | 1/5 | 5/5 |
| d PARTS+CONTRACT+RECIPE | 8.00 | 0.90 | 0.87 | 0.87 | 12 | 0/5 | 5/5 |

Per task (a/b/c/d): T1 3.0/3.0/9.0/9.0 · T2 3.0/5.9/9.0/9.0 ·
T3 5.9/5.9/9.0/9.0 · T4 2.6/3.2/9.0/9.0 · T5 4.5/4.5/5.0/4.0.

Bigger model, condition c only: qwen3.5:9b mean **8.66/10**
(T1 8.5, T2 9.0, T3 8.5, T4 9.0, T5 8.29). The telling cell is T5:
the 9B adapted the closest recipe and added the missing
fuel-meter+conservation-core (recall 1.00); the 0.6B copied recipe 08's
two bricks and dropped the budget+audit requirements (recall 0.33).

## Failure modes (verbatim-short)

- a/b over-selection with catalog-order chains, e.g. T1a picks 7 bricks
  incl. entropy-codec+spectral-gap; wiring is a conveyor belt:
  "conservation-core: receives real change, hands on to deadband-filter".
- a T2 invents a misspelling as a brick: "spectal-gap".
- REJECTED is usually a brick it also selected, or deadband-filter by
  reflex: "REJECTED: deadband-filter" on tasks where it is irrelevant —
  near-miss routing does not survive at 0.6B in any condition.
- c/d wiring semantics lag selection: T3c scores 9.0 while describing
  "conservation-core: holds last sent value; send only when change
  exceeds deadband" (that is deadband-filter's job, copied sideways).
- c/d T5 anchoring: closest-recipe copying beats the task text at 0.6B.
  A recipe index that returns a near recipe without a "not this job"
  fence is a hazard for minimal agents.
- b vs a: recall up (0.63→0.77), precision flat, same 27 bricks. The
  contract standard reads as permission to pick more, not as a fence.
  d vs c: contract adds nothing once a recipe is present (−0.20, within
  single-run noise).

## Verdict

Recipe tier is load-bearing for a minimal greenhorn: +4.4/10 over
catalog alone, sparse exact selection on every matched task.
Contract-standard tier is not load-bearing at 0.6B (+0.7 alone, ~0 on
top of recipe) — untested whether per-brick contracts (signatures,
refusals, when-NOT) do better; that is the next cell to run, ideally
two-stage (pick from catalog, then fetch only picked bricks' contracts,
as the sibling Thor harness in ~/greenhorn-test-20261227 already does).
Catalog alone reproduces the original FAIL shape at smaller scale
(27 bricks for 13 core slots, precision 0.35). Scale helps exactly
where recipes stop: adapting a near recipe to the actual job (T5).
Next: per-brick-contract condition, recipe-index retrieval (not
hand-matched recipes), REJECTED routing as its own measured skill, and
Qwen4 as greenhorn when the pull lands. Harness+prompts+raw results:
Thor ~/greenhorn-retest-20261227/ (prompts.json, run_and_score.py,
results-0.6b.json, results-qwen3.5_9b.json). MIT.
