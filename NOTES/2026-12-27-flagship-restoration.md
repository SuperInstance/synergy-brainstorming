# 2026-12-27 — Flagship restoration (superinstance)

The flagship repo `SuperInstance/superinstance` was restored today after
catalog commit 5110d42 ("lane A2 catalog") silently deleted 654 files /
191,446 lines while adding catalog cards.

Restoration commit `cf1d306` (on top of catalog HEAD 3d8b93c):

- Re-added all 654 files present in pre-strip commit 6680b1e but missing at
  HEAD: README, GREENHORN.md, STANDARDS.md, RECIPES/, LICENSE, docs/,
  assets/, demos/, workshop/, schemas/, fleet/ and all other entries
  (including the 25 gitlink entries, restored as gitlinks).
- Catalog layer kept exactly as-is — no catalog file was overwritten:
  PARTS 794, contract cards 67, ready_for_agent 65, stamped 221.
  Only 6 files existed in both trees with differing content, all of them
  catalog files (contracts/README.md, parts/*, scripts/generate_parts.py);
  the HEAD versions were kept in every case.
- README tier-index counts refreshed to match the live catalog
  (794 parts: 413 canonical / 363 experimental / 18 deprecated;
  65 ready_for_agent, 221 stamped; 67 contract cards). Voice untouched.
- Secret scan of the restored tree before push: clean (0 hits).
- Anti-strip guard added: `GUARD.md` + `.github/workflows/anti-strip.yml`
  fail any PR / push to main deleting more than 20 files without the
  `ALLOW-LARGE-DELETION` marker.
- Verified via GitHub API after push: 752 file entries, 111 top-level
  entries, README/GREENHORN.md/RECIPES/ present, catalog files present,
  main at cf1d306.

Lesson for synergy work: catalog generation is additive by definition.
A lane that regenerates an index must never prune the ship around it —
mirror diffs should be checked for deletions, not just additions, before
any push.
