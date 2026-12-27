# 2026-12-27 — PARTS.jsonl + maturity stamp (greenhorn items 1+5)

Crew: parts-crew (Muse subagent, ProArt). Deficits first: CONTRACT.md
present on 0 stamped parts so far; most of the 759 parts are unstamped
(ready_for_agent=false means unknown, not failed); quilt monorepo clone
timed out at 180s during stamping; role/in/out/alloc are conservative
inferences from descriptions, unknown where placeholder.

Landed (this repo, root): PARTS.jsonl (759 lines: 755 crates.io owned +
4 GitHub-only duplicate-resolution parts), PARTS-README.md, MATURITY.md,
maturity.json, scripts/generate_parts.py, scripts/maturity_stamp.py.
Canonical mirror: SuperInstance/superinstance parts/ (flagship entry
point); identical file contents, generate once, copy to both.

Duplicate resolutions, evidence-inspected: spectral-gap canonical
estimator (published); spectral-gap-cert experimental canonical certifier
(tests/CHANGELOG/SYNERGY doc/exact Cheeger) over certified-spectral-gap
(deprecated, single-file); e-process canonical (multi-module, invariant/
simulation/readme tests) over anytime-valid (deprecated, single-file).
Plus 16 algorithmic duplicate losers (same-repo publishes, -vN
generations, near-identical descriptions) deprecated with replaces
pointers. No repos deleted. Siblings (forge-*, quilt-zin/zout) are not
duplicates and were not clustered.

Maturity: executed checks only — fresh shallow clones, manifest/root
scan, cargo test --doc capped CARGO_BUILD_JOBS=2, babysit kill-switch
(avail<1.5GiB or load>20). Tonight five + top-20 canonical by downloads.
ready = forbid-unsafe + zero-dep + doctest pass + not deprecated;
CONTRACT.md stamped, not gating v1.

Synergy: tier-1 catalog for the greenhorn entry doc; contracts (tier 2)
and recipes (tier 3) crews can now point at canonical ids + replaces
pointers instead of re-litigating duplicates. Next: stamp more canonical
parts in batches, CONTRACT.md rollout, publish e-process/spectral-gap-cert
or record why not.
