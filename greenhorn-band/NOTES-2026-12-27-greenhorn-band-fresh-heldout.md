# Greenhorn REJECT band — fresh held-out v2 verdict (2026-12-27, day-coord lane)

**Verdict: do NOT adopt the 0.09–0.12 band. Keep ABS_MIN = 0.12.**
The band does not separate on a fresh set; every guard variant either
false-accepts a no-match or withholds the same matches the plain band
rescues. A clean negative: the proposed fix is measured-wrong, so the
honest current behaviour (false REJECT = clean refusal a bigger model
can override) stands.

## Method

- Fresh set authored and frozen BEFORE scoring: `tasks-v2.json`
  (15 match, one per recipe, new scenarios/vocabulary; 8 no-match),
  sha256 `6f5cd76440d9c45d8971b56aa89fa6c80425219ffe3ebfe234e1ed3e11112221`
  recorded in `tasks-v2.sha256` before `score_band.py` ran.
- Honest weakness: the author knew the recipe titles (not
  independent-blind like the H-set). Match scores therefore run high;
  the no-match side and the band-boundary cases are the evidence that
  matters, and they are unfavourable to the band.
- Scored with the current selector (33-brick prompt catalog). Note the
  catalog growth already moved H-set scores (H04 now tops at recipe 10
  with 0.120; H06 0.1069) — thresholds are catalog-relative, another
  reason not to hard-tune a band to one catalog snapshot.

## Numbers (v2 set)

| rule | match correct-accept | wrong accept | withheld | no-match false-accept |
|---|---|---|---|---|
| current ≥ 0.12 | 14/15 | 0 | 1 (V06, 0.1198, correct recipe on top) | 0/8 |
| plain band ≥ 0.09 | 15/15 | 0 | 0 | **1/8** (VN1 photo-captioning, 0.1134) |
| band + margin ≥ 0.02/0.03 | 14/15 | 0 | 1 (V06 margin 0.0185 fails the guard) | **1/8** (VN1 margin 0.067 passes it) |
| band + no-uncovered | 14/15 | 0 | 1 (V06 has uncovered clauses) | 0/8 |

No variant dominates the current rule. The single rescued case (V06)
and the single false-accept (VN1) sit in the same score band with the
guards pointing the wrong way on both. Combined with the H-set
(H06 0.1069 correct vs N3 0.0876 / VN1 0.1134 no-match), the overlap is
structural at this selector quality, not a threshold-placement error.

## What would actually fix it

Selector quality, not the cut: synonym/field coverage for the
spectral-gossip vocabulary (V06/H06 are both recipe 06) and the
captioning false-positive (VN1 tops recipe 12 on generic agent/VM
words). Until ranking improves, 0.12 + short-circuit REJECT is the
measured-best policy. Revisit only with a new selector revision and
another fresh set — never by tuning on v2 or H.

Files: `tasks-v2.json`, `tasks-v2.sha256`, `score_band.py`,
`results-v2.json`, `score_hset.py` in this directory (workspace
`day-coord-20261227/greenhorn-band/`, mirrored into synergy-brainstorming
`greenhorn-band/`).
