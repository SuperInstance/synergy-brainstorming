# 2026-12-27 — Agent perception: when is a dimension

Casey 01:08 AKST: "think about what this means for the agents pov when
it comes to perception checks and understanding that when is important."

- Theory landed: AGENT-PERCEPTION.md — perception check as sample,
  aliasing, deadband waste, stale action; budget/deadband/tell/
  staleness/ledger as the four mechanics + record. Agent-side twin of
  the sensor snap work: same sampling problem, but the agent acts on
  the sample, so sampling errors become world errors.
- Built: `agent-perception` 0.1.0 — zero deps, no_std core, textbook
  README. Proving ground (regime-flip world, equal budget cap 200,
  identical ProArt/Thor, checksum 10611031888): reliable tell 0 stale
  ticks on 55 checks vs fixed-500 10,611 stale on 200; missed tells +
  lazy deadline worse than fixed (0.1570 vs 0.1061) — deadline is a bet
  on world speed, state it; no tell = fixed-interval with extra steps.
- CONSTRAINT-NATIVE-QWEN.md §14: [PERCEPTION] frame line, trained
  behaviors (name next check, refuse stale action, spend at snaps).
- Traces: `perception` family in constraint-traces, 300 train / 40
  eval, ~46% adversarial, Fraction-re-verified, discards counted.
- Interconnection: budget = conservation-core law on attention;
  deadband/tell = sensor primitives pointed at agent POV; refusal =
  by-bearing/which-way stance applied to time. Negative space: checks
  ask "what is the state?"; the unasked question is "when is it worth
  asking, and when is my answer too old?" — scheduler is the equation.
- Deficits: scalar-per-scheduler composition law stated not mechanized;
  tell quality not yet estimated online (adaptive deadline next);
  simulation flips regimes, real worlds drift and lie.
