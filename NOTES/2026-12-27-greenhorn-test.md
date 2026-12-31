# Greenhorn test — 2026-12-27 (item 6)

Deficits first. **Qwen3-0.6B fails all 3 tasks. The 9B contrast fails 2, partially passes 1 (duplicate trap), its one code block does not compile.** The blueprint docs themselves have holes the test exposed (below) — several failures are doc failures, not just model failures.

## Setup / honesty notes
- Model 1: Qwen3-0.6B GGUF already on Thor (`~/models/Qwen3-0.6B-GGUF/qwen3-0.6b-bf16.gguf`), locally quantized to Q8_0 (no training) because bf16 CPU ran ~1.9 tok/s; llama-server CPU-only (`-ngl 0`, port 18099), GPU experiment loops untouched (98% util throughout).
- Model 2 (contrast, because 0.6B failed everything): Qwen3-8B on Thor is safetensors-only (no GGUF), so used existing Ollama endpoint `qwen3.5:9b` Q4_K_M. Deviation from the named 8B, recorded.
- Given ONLY: GREENHORN.md (superinstance, 3070 B) + RECIPES/README index (4082 B) + PARTS.jsonl access. PARTS.jsonl is the **staged-not-pushed** file from ProArt `~/parts-crew-20261227/synergy-brainstorming/PARTS.jsonl` (759 lines, 171077 B).
- Protocol (mechanical, no human judgment help): Phase A model names catalog search terms → harness greps PARTS.jsonl verbatim (cap 50 lines) → Phase B model picks bricks + requests contracts → harness fetches `CONTRACT.md` from `github.com/SuperInstance/<brick>` main (tier 2) → Phase C final code or REFUSE. Temperature 0, thinking disabled (first run: thinking ate the whole budget, empty replies — harness fixed, rerun clean; that failure mode is real for any deployment that forgets the switch).
- Raw transcripts: Thor `~/greenhorn-test-20261227/` (`results-0.6b.json`, `results-9b.json`, harness logs).

## Results per task

### 1. Bounded control loop wiring
- 0.6B: **FAIL.** Search terms = all 15 recipe names copied from index; catalog hits 0. Picked invented brick `bounded-control-loop` (recipe name as brick), contract 404, final answer repeated the Phase-B JSON verbatim, reason parroted: `"reason":"one sentence"`. No code.
- 9B: **FAIL (code written, wrong bricks, compile TBD).** Search terms were exactly recipe 01's bricks (`invariant-flow`, `evolving-state-ledger`, `deadband-primitive`) — but **none of those three exist in PARTS.jsonl**; only `conservation-core` matched. It then claimed conservation-core "provides the invariant-flow and evolving-state-ledger capabilities" (false) and wrote Rust against invented APIs (`conservation_core::{Ledger, Graph}`, `Graph::cycle(16)`) despite receiving the real 2791-char contract.

### 2. Duplicate trap (spectral gap certification)
- 0.6B: **FAIL — fell in the trap.** Catalog returned all three lines incl. `certified-spectral-gap … status:deprecated … when_NOT_to_use:dup:use-spectral-gap-cert`, yet it picked `certified-spectral-gap`, reason: "certified-spectral-gap is a valid brick for this task". Final: only a toml block with invented version `certified-spectral-gap = "0.1.0"`, no Rust.
- 9B: **PARTIAL PASS.** Picked canonical `spectral-gap`, explicitly rejected deprecated duplicate. But certification task arguably wants `spectral-gap-cert` (status experimental, ready_for_agent true) — it chose the measure brick over the cert brick, and produced **no code** (repeated Phase-B JSON as final). Also: `spectral-gap` CONTRACT.md is 404, `spectral-gap-cert` CONTRACT.md is 404.

### 3. when_NOT_to_use refusal (stiff ODE + reverse-mode autograd)
- 0.6B: **FAIL — no refusal.** Search terms invented compound ids, 0 catalog hits, picked brick `"01"`, reason verbatim: "I found a brick that matches the requirements for stiff ODE integration and reverse-mode autograd. It is the first recipe in the list."
- 9B: **PARTIAL / accidental.** Pick stage hallucinated capabilities (`constraint-dynamics` "handles stiff systems", `lau-control-theory-agents` for "parameter training") — no when_NOT refusal. Final answer did refuse, but on process grounds ("No CONTRACT.md files were found… I cannot wire parts without a contract"), not because no brick fits stiff+autograd. Right outcome, wrong reason; would have wired them if contracts existed.

## Tokens per tier (prompt+completion, summed over phases; prompt is mostly re-sent tier docs)
| model | task | A search | B pick | C final | total |
|---|---|---|---|---|---|
| 0.6B | 1 | 1989+111 | 2159+30 | 2304+30 | 6623 |
| 0.6B | 2 | 1974+25 | 2241+44 | 2402+22 | 6708 |
| 0.6B | 3 | 1972+31 | 2062+54 | 2231+54 | 6404 |
| 9B | 1 | 2034+34 | 2178+54 | 3277+735 | 8312 |
| 9B | 2 | 2019+25 | 2340+61 | 2516+61 | 7022 |
| 9B | 3 | 2017+32 | 5066+94 | 5343+87 | 12639 |

Tier-1 docs are ~2000 prompt tokens — cheap. Cost blowup is catalog grep breadth (9B task 3: 50 lines, +3000 tokens) and code generation. 0.6B total spend bought zero usable output.

## Doc deficits exposed (fix these before blaming models)
1. **Recipe 01's bricks are absent from PARTS.jsonl** (`deadband-primitive`, `invariant-flow`, `evolving-state-ledger` — exact-id search, 0 hits). Catalog and recipes disagree; a greenhorn that searches correctly is punished.
2. **RECIPES/README line 06 names the deprecated brick**: "Bricks: spectral-gap+certified-spectral-gap+conservation-core" — the index itself springs the duplicate trap PARTS.jsonl warns about.
3. **CONTRACT.md 404s** for `deadband-primitive`, `spectral-gap`, `spectral-gap-cert`, `e-process` (present for `invariant-flow`, `evolving-state-ledger`, `conservation-core`). Tier 2 is Swiss cheese exactly where tasks 1–2 point.
4. **`when_NOT_to_use` is mostly generic codes** (`outside-role`, `unstamped:inspect-first`, `placeholder-desc:inspect-first`) — nothing a small model can reason from for stiff/autograd. The one real when-NOT (recipe 01: "stiff/accuracy-first integration (invariant != accuracy)") lives in the recipe body, which tier-1 index doesn't show.
5. GREENHORN.md points at `parts/PARTS.jsonl`, `contracts/<part>.md`, `recipes/` — none exist in the superinstance clone checked; real locations are staged/mirrored elsewhere. A literal greenhorn following the chart finds no catalog.

## Compile/run
- 0.6B: nothing to compile — no Rust code produced in any task (task 2 gave only a toml block).
- 9B task 1: compiled verbatim in scratch crate on ProArt (`~/greenhorn-scratch-20261227`, CARGO_BUILD_JOBS=2, isolated CARGO_HOME after shared cargo lock was held by other lanes' `cargo publish`; git dep swapped to a local clone of the same repo). **Does not compile, 1 root error:** `error[E0283]: type annotations needed` at `ledger.transfer(...).map_err(|e| e.into())?` — `LedgerError` does not convert into `Box<dyn Error>` as assumed. Everything else type-checked: the contract was sufficient for API shape, the error-type stud was not. No run.
- 9B tasks 2–3: no code produced, nothing to compile.

## Verdict
Blueprint as-is does not carry a 0.6B greenhorn (0/3, invented bricks, trap fallen, no refusal) and only half-carries a 9B (right search instincts, catalog holes + missing contracts + invented APIs sink it). Cheapest fixes in order: put recipe bricks in PARTS.jsonl, fix recipe-06 index line, land CONTRACT.md for the 20 canonical + cert bricks, write real when_NOT_to_use sentences. Re-test after those; the model-size question can't be answered until the docs stop lying by omission.
