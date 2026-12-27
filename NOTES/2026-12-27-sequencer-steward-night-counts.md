# Sequencer steward + night counts — 2026-12-27 ~03:45 AKST (third shift)

Process note, written as measured. Deficits first.

## Deficits / defects found

- **Two new crates published outside the sequencer after it took ownership:**
  `seqe-guard 0.1.0` (registry created 2026-12-27T12:11Z, a pre-sequencer
  finisher retry loop that survived the kill sweep; log
  `~/seqe-guard-publish.log` on ProArt) and `obstruction-consensus 0.1.0`
  (12:42Z, publisher not identified — no live cargo/finisher process on
  ProArt, Thor, or Oracle at 03:46 AKST). Cost: each consumed a new-crate
  rate slot; `pslq-stern-brocot` hit 429 at 12:18Z in consequence, and the
  sequencer's next slot (12:50Z) will likely 429 once and self-reschedule.
  No rogue process was live to kill. Sequencer skips both as ALREADY when
  it reaches them, so no duplicate-publish risk.
- **`pslq-stern-brocot 0.1.1` will fail again**: crates.io 400 — keyword
  `rational-approximation` is >=20 chars. It sits at the tail after
  FAIL-RETRY; attempt 2 will mark it FAILED unless the keyword is fixed in
  the repo and the local dir refreshed. Sequencer does no edits by design.
- **2 merged-remainder failures stand**: `plato-kernel-constraints 0.2.0`
  (git clone timeout x2) and `quilt-adapters 0.3.0` (test compile error,
  `GOLDEN_RATIO` not in `std::f64::consts`).
- **Qwen4 not landed yet** (see below); baseline not run by this lane.

## Sequencer state (verified live)

- One process: pid 399484 on ProArt (eileen), `python3 -u sequencer.py`,
  started 02:58 AKST, cwd `~/publish-sequencer-20261227`, lock held,
  `~/PUBLISH-SEQUENCER-ACTIVE.txt` present. No competing cargo/finisher/
  queue.py process on ProArt, Thor, or Oracle.
- STATUS.log last line 12:39Z: `entropy-estimators 0.1.1` PUBLISHED,
  registry_verify=OK. Next new slot 12:50:29Z (03:50 AKST).
- Done in state.json: 18 published (5 new + 13 bumps, all
  registry_verify=OK), 2 failed (above).
- Queue: NEW 45 total, 8 already live at queued version on the registry
  (5 via sequencer + `agent-perception` pre-sequencer 11:20Z +
  `seqe-guard` + `obstruction-consensus`), **37 pending** incl. doomed
  `pslq-stern-brocot` at tail. Bumps: 0 pending. Then sweep:
  `~/publish-queue/queue.py`, 269 total, state done=17 (sequencer requeues
  gauss-markov + linear-algebra-rs, so ~254 effective remaining, ~43-46h
  at the established pace).
- New-crate ETA: 36 publishable x ~11 min pace (660s from each publish
  completion, plus build time; entropy-estimators build alone took
  8m45s) => last new roughly **10:30-11:05 AKST** Dec 27, then sweep.

## Night counts (crates.io API, owner SuperInstance, verified 03:46 AKST)

- **765 crates owned** in total.
- Created since 2026-12-26 00:00 AKST: **76 new crates**; **307 crates
  updated** (new version) in the same window. (Window stated because
  "tonight" spans several lanes; attribution per lane is in STATUS.log /
  TSV, not the registry.)
- publish_merged TSV (`~/publish_results-final.tsv`, 207 rows):
  67 published / 138 already-there / 2 failed. Cross-checked against the
  registry owner list: all 67 published present with newest_version ==
  TSV version; all 138 "there" present.
- docs.rs sample (7 of tonight's new): anytime-valid, e-process,
  multivalued-logic, gaussian-eisenstein, entropy-estimators, seqe-guard,
  obstruction-consensus — all HTTP 200 at /crate/<name>/latest.

## Qwen4-35B-A3B (Thor, Ollama)

- `ollama pull qwen4:35b-a3b` running since Dec 26 evening (pid 446130).
  At 03:48 AKST: **93% of the 36 GB blob, 1.5-1.7 MB/s, ETA ~26 min
  (~04:14 AKST)** per run.log. Not in `ollama list` yet.
- Baseline watcher armed (pid 544705, polls every 600s, 12h cap): on
  landing it runs `~/constraint-qwen/qwen4_baseline.py qwen4:35b-a3b`
  (use-as-seat only, no training, no thor-ask default flip). Finisher
  watcher also armed. Baseline numbers vs Qwen3-Coder-30B 18.2 tok/s
  therefore land after this note; check
  `~/constraint-qwen/qwen4_baseline_watcher.log`.

## Box health

- Thor: GPU 97-98% util, 41C, load ~3.5-4.4, 122GiB RAM (54GiB avail),
  disk 80% (179G free). GPU busy is expected (llama-servers on
  :8001/:8002 plus fleet work).
- ProArt: load ~0.8, 15GiB RAM (12GiB avail), sequencer babysit gate
  (avail >=1.5GiB, load1 <=20) comfortably green.

## Near-miss routing (close, but not this)

- Want to publish a crate tonight? Do NOT run cargo publish / a finisher.
  Enqueue via the sequencer (append to NEW/BUMPS in
  `~/publish-sequencer-20261227/sequencer.py` + ENQUEUE note, restart
  between publishes; state.json is durable) — see lane-B/lane-C ENQUEUE
  files for the pattern. The seqe-guard stray above is what happens
  otherwise: it works, but it steals the sequencer's rate slot.
- Keyword/manifest fix for a queued crate (e.g. pslq-stern-brocot)? Fix
  in the GitHub repo AND refresh the sequencer's local dir; the sequencer
  verifies manifest name/version and edits nothing.
- Qwen4 training / thor-ask default flip? Not this lane, not yet:
  baseline eval gate first, use-as-is.

## Goes with

- `~/publish-sequencer-20261227/STATUS.log` + `state.json` (live truth),
  `~/publish_results-final.tsv` (merged batch record),
  `~/publish-queue/` (sweep), `~/constraint-qwen/` (Qwen4 baseline).

## Help improve / expand

- Fix the pslq-stern-brocot keyword and requeue it before it reaches
  attempt 2 at the tail.
- Hunt the obstruction-consensus publisher (12:42Z) — if it is a retry
  loop on a seat nobody checked, it will steal more slots.
- Add a pre-flight keyword-length check to the sequencer's publish path
  so a 400 like pslq's is caught before it burns a slot.
- Record the Qwen4 baseline numbers here once the watcher fires.
