# synergy-brainstorming

Notes on how all of this fits together — kept as the work proceeds, not reconstructed after.

## The arc

**Dependent → independent → interdependent → invisibly essential.**

- **Dependent** — a piece only works inside the thing that made it.
- **Independent** — it stands alone: own repo, own tests, own published package, usable by a stranger.
- **Interdependent** — independent pieces compose: shared names, shared links, shared logic, differences modularized instead of duplicated. Each one makes the others more useful.
- **Invisibly essential** — the interconnection becomes infrastructure. Nobody notices it; everything assumes it.

The direction of travel for every project in this fleet is along that arc. Publishing a crate moves it from dependent to independent. Standardizing its name, metadata, docs, and interfaces — and wiring its handoffs to its neighbours — moves it toward interdependent. The end state is not a pile of repos; it is a fabric.

## How we get there

- **Standardize names** — predictable prefixes and crate names, so a developer can guess what exists and find it.
- **Standardize links** — every package points at its repo, its docs, and its siblings; cross-links are part of the deliverable, not decoration.
- **Standardize logic** — the same patterns (metadata, examples, proving grounds, publish rules) applied everywhere, so learning one piece teaches the rest.
- **Modularize the differences** — where pieces genuinely differ, isolate the difference behind an interface or an optional extra instead of forking the whole thing.
- **Grow best practices by interconnecting** — every handoff between two pieces is a test of both. What survives contact becomes the standard; the standard gets written down here.

## Standing instruction for every lane

**Every crew, agent, and lane appends dated synergy notes here as it goes.** When your work touches another piece — a handoff, a naming collision, a shared pattern, a compatibility that worked or broke — add a dated note under `NOTES/` (one file per day, `NOTES/YYYY-MM-DD.md`, append if it exists) and update `INTERCONNECTIONS.md` if the map changed. If a lesson generalizes, propose it in `STANDARDS.md`. Notes are written in the body of the work, as it happens — process first, polish later.

## Contents

- [`NOTES/`](NOTES/) — dated synergy notes, appended as work proceeds.
- [`STANDARDS.md`](STANDARDS.md) — the growing best-practices checklist.
- [`INTERCONNECTIONS.md`](INTERCONNECTIONS.md) — living map of families, handoffs, and compatibilities.

Public by default: the push history is the timestamped record of the fabric being woven.
