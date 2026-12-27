# Lane D — textbook ternary slice + greenhorn test (2026-12-27)

## Sequencer enqueue (doc patch-bumps pushed, NOT published by this lane)

One publisher only (Lane A sequencer). Please enqueue:

| crate | version | commit | verify |
|---|---|---|---|
| ternary-core | 0.1.1 | 16886dd | test 2 + doctest 1, clippy -D warnings, fmt, rustdoc -D warnings: clean |
| ternary-entropy | 0.1.3 | e6b766b | test 38+5 + doctest 1, clippy/fmt/rustdoc: clean |

DOCS-COVERAGE ledger rows deliberately NOT added: ledger counts only
registry-verified publishes. Add ternary Done +2 after sequencer
publishes and registry shows 0.1.1 / 0.1.3. Note ternary-types and
ternary-hash also got textbook passes 2026-12-27 01:17 AKST from a
sibling lane and are likewise absent from the ledger — recount
ternary family before declaring progress (freeze said 0/84; at least
4 textbook READMEs now exist in-repo).

## What the textbook pass corrected (wrong claims, not just missing sections)

- ternary-core: README formula for `Tryte::to_balance` had the sign
  inverted vs code (`False→+1, True→−1` as shipped; documented and
  doctest-pinned, convention flip flagged as maintainer decision).
  `consensus` was called lattice meet — it is agreement
  (`consensus(True,False)=Unknown`, meet/`and` gives `False`).
  Quick-start `bool::true_value()` did not compile. "Every ternary
  crate imports it" was false. License/repo metadata aligned to MIT /
  SuperInstance. Added `#![forbid(unsafe_code)]`, `ops::Not` impl
  (inherent `not()` kept, documented clippy allow), README-as-doctest.
- ternary-entropy: worked numbers asserted in doctest
  (H=1.370951, normalized 0.864974, D(P‖uniform)=0.214012,
  sliding trace 0.918296/1.584963/1.584963 for `+,+,−,0,+`).
  `entropy_rate` honestly relabelled first-order Markov estimate.
  Empty-input convention split and unclamped mutual-information
  rounding documented.
- Both: thesis, why/negative-space, theory, API guide, honest
  limitations, near-miss routing (pending-registry parts labelled),
  what-also-goes-with, help-improve invitation, references.

## Catalog state seen by this lane (deficits first)

- CONTRACT.md canonical 20/20 and RECIPES 15/15 compile+run exist
  (sibling lanes, synergy NOTES 2026-12-27-contract-lego-studs /
  -recipes-greenhorn), but upstream `superinstance` `contracts/`,
  `recipes/`, `parts/` are still pointer READMEs only — mirror not
  landed. `parts/PARTS.jsonl` absent upstream; sibling parts crew
  has PARTS.jsonl + maturity script locally on ProArt, maturity run
  crashed on a quilt clone timeout after 7 stamps (4 ready=true).
  This lane did not duplicate that crew's generator.

## Greenhorn test — measured failure (Qwen3-0.6B, Thor CPU)

Setup: `qwen3-0.6b-bf16.gguf`, llama-cli `-ngl 0 -t 4` (GPU at 97%
with fleet loops), temp 0, given ONLY a 24-entry PARTS.jsonl subset
(~40 tokens/entry, when_NOT_to_use, canonical|experimental,
ready_for_agent; built from the canonical-20 + recipe bricks since
canonical PARTS.jsonl has not landed) plus one task: sensor loop,
transmit-on-change + bounded drift proof + transmission budget +
balance audit. Expected core bricks: deadband-filter, fuel-meter,
conservation-core (invariant-flow acceptable).

- Attempt 1 (`-n 420`): FAIL, no answer emitted — thinking consumed
  the whole budget (117 s, 3.9 tok/s CPU). Reasoning had picked the
  right three bricks before truncation.
- Attempt 2 (`/no_think`, `-n 500`): format obeyed, zero invented
  parts, REJECTED correctly named deadband-primitive via its
  when_NOT_to_use — but BRICKS over-selected 13 of 24 (including the
  rejected part), precision ~3/13, and WIRING was nonsense loops
  (flux-vm-core feeding everything). 77 s, 4.1 tok/s.

Verdict: PARTS.jsonl alone lets a 0.6B model *recognize* relevance
and near-miss routing, but not *select sparingly or wire*. The
recipe tier (tier-2 contracts / assembly kits) is load-bearing for
minimal agents, not optional garnish. Next test should give
PARTS + one matching recipe and measure wiring against it, and
re-run on Qwen4 when its pull lands (still pulling at 03:40 AKST,
not landed; no training done).

Synergy: ternary-entropy's sliding trace + deadband-filter is a
regime-change detector neither crate advertises; ternary-core
consensus vs `and` distinction is exactly the kind of near-miss
PARTS entries must carry (`when_NOT_to_use` should name the sibling).
