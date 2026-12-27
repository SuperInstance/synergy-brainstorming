# Relam as a community function — what arXiv:2610.27951 actually did with our repos, and what to learn from its project

*2026-12-27. Sources: arXiv:2610.27951v1 full text (PDF, 20 Oct 2026) and v2 (23 Nov 2026); the three SuperInstance repos named in it (read directly, 2026-12-27); SuperInstance/relam README/ROADMAP; Codeberg + GitHub APIs for the author's project. Every claim about the paper is quoted with its location. Where we infer, it says so.*

## The paper

**Carlson Moses Büth, "infomeasure-rs: A High-Performance Rust Library for Information-Theoretic Measures and Estimators"**, arXiv:2610.27951v1 [cs.IT], 20 Oct 2026; v2 23 Nov 2026. Affiliations: IFISC (CSIC-UIB), Palma de Mallorca, and Dept. of Computational Linguistics, University of Zurich. Submitted as a Technical Note to *Entropy* (Special Issue "Entropy-Based Time Series Analysis"). It presents a Rust reimplementation of the Python `infomeasure` package: entropy, MI, CMI, TE, CTE, cross-entropy, KLD, JSD across discrete (plug-in + bias-corrected), kernel, ordinal, and kNN/KSG estimator families, with significance testing, continuous parity validation against the Python reference (1,521 tests, 1,071 of them parity tests), and a cross-language benchmark run on identical inputs, identical parameters, one CPU thread.

## (a) How our repos were used — verbatim evidence

First, the framing correction: **the paper did not build on, depend on, or benchmark our code.** It *surveyed* crates.io and catalogued three of our crates in its ecosystem census, then explicitly excluded them from its runtime comparison. That is still a real form of use — an independent academic census is how an ecosystem learns what exists — but the distinction matters for what we do next.

The survey method (§2, v1 p.2):

> "To situate infomeasure-rs honestly we surveyed crates.io, Rusts central package registry, on 2026-10-01 using the search terms entropy, Shannon entropy, Rényi entropy, Tsallis entropy, mutual information, transfer entropy, and information theory, then inspected every plausible hit. Because the search is keyword based it is a bounded observation rather than an exhaustive census, but the picture is clear and is summarised in Table 1."

Table 1 ("Representative information-theoretic crates on crates.io… 'Estimators' describes what the crate actually implements, and it is not a completeness claim") lists, with GitHub links:

| Crate | Measures (per Table 1) | Estimators / scope (per Table 1) | Updated |
|---|---|---|---|
| `lau-information-theory` | H, MI, channel capacity | discrete plug-in | 2026-06 |
| `channel-capacity` | MI, channel capacity | discrete memoryless channels | 2026-06 |
| `huffman-entropy` | H, Rényi, Tsallis | distribution-level, coding oriented | 2026-06 |

The exclusion, §2 (v1 p.3):

> "Of these, only logp and entropium implement measures that are directly comparable to ours (a KSG mutual-information estimator and plug-in discrete entropies, respectively) and are candidates for the runtime comparison of Section 5. The remainder are byte-string entropy utilities, single-purpose or stale crates, or address a different problem (algorithmic complexity, channel capacity, clustering scores, or a broad general-purpose statistics library), and fall outside the benchmark's scope for the same reasons the Python survey excludes analogous packages."

And §5.2 repeats the reason:

> "The other Rust crates in that table are absent because they offer no estimator that can be timed fairly on these measures, being single-purpose, stale, or outside the scope of the comparison (Section 2)."

Our crates appear in Table 1 with links, **not** as numbered bibliography references. v2 (23 Nov 2026) keeps the same three rows. The surrounding prose characterises the whole Rust ecosystem, ours included: "The Rust ecosystem is young and fragmented… each covers only a narrow slice" (§2).

## (b) Accuracy check — Table 1 vs the repos themselves

Checked against the repos as they stand (all three MIT, created 2026-05-31 / 2026-06-07 / 2026-06-07; current crates.io versions 0.1.1 / 0.1.1 / 0.2.2):

- **channel-capacity — accurate.** Repo: BSC/BEC/Z-channel/generic discrete memoryless channels, mutual information, Blahut–Arimoto capacity, plus water-filling and coding bounds (Table 1 doesn't mention the last two; omission, not error).
- **huffman-entropy — accurate.** Repo: Shannon, Rényi, and Tsallis entropies over caller-supplied distributions, plus optimal/adaptive/canonical Huffman coding and Kraft verification. "Distribution-level, coding oriented" is a fair one-liner.
- **lau-information-theory — mostly accurate, one mislabel.** Table 1 says "discrete plug-in." The crate computes *exact formulas over distributions the caller supplies* — entropy, KLD/JSD/cross-entropy, MI and conditional entropy, Blahut–Arimoto channel capacity, Huffman code lengths, two rate–distortion functions, Fano/data-processing bounds. Its README is explicit: "it does not estimate them from samples (no plug-in bias correction, no Bayesian entropy estimator)." "Plug-in" is the name of a *sample estimator*; this crate has no samples. The measures column also omits the divergences and rate–distortion. Minor, but it is the difference between "estimator library" and "exact-quantity library" — the very distinction the paper's benchmark turns on.
- **"Updated 2026-06"** was correct at the 2026-10-01 survey date (first crates.io releases). All three have moved since (textbook pass, Dec 2026), which the one-shot census cannot see.
- **"a few have not been updated in years"** (§2) describes the table's tail (2020–2022 rows), not ours: at survey time our three were among the freshest entries in Table 1.
- The exclusion itself is methodologically defensible: you cannot fairly time an exact-formula crate against sample estimators on estimator tasks. The lesson is not that we were misjudged; it is that we were **incomparable** — no estimator interface, no shared task, no harness — so the comparison that generates citations had no slot for us. (Our inference, stated as such.)

## (c) The author's project, repo by repo — and the lessons

The author works as **cbueth**, mostly on Codeberg, with GitHub mirrors:

- **`cbueth/infomeasure` (GitHub, Python, AGPL-3.0, 84★)** — the reference implementation (companion paper [6] in the note's bibliography). One year after introduction it is cited in use across neuroscience, transport-delay analysis, energy/industrial monitoring, biology, security/privacy, complex systems, and estimator methodology — the paper lists ~17 such uses (§1). This is the centre of gravity: everything else orbits it.
- **`cbueth/infomeasure-rs` (Codeberg primary, GitHub mirror; crate `infomeasure` 0.7.0; dual MIT/Apache-2.0 with REUSE licensing)** — 312 tracked files: `src` (94), `tests` (96), `benches` (31), `scripts` (48), Woodpecker CI with separate pipelines for test, nightly, GPU test, lint, release — and `bench-packages.yml`, which **re-runs the competitor benchmark in CI and checks for upstream package updates**. Ships `CITATION.cff`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, CHANGELOG, docs.rs documentation with an estimator-choosing guide.
- **`cbueth/infomeasure.org` (Codeberg)** — the landing-page repo: language-independent site, a guide to choosing Python vs Rust, and **interactive benchmarks** (infomeasure.org/benchmarks). The paper pins its benchmark snapshot precisely: "The snapshot used here is the pages commit 7c73725, produced with version 0.5.0 and collected by scripts/bench_packages/run_all.sh through .woodpecker/bench-packages.yml" (Data Availability Statement).
- **`cbueth/delaynet` (GitHub + Codeberg, BSD-3)** — a domain application (transport delay propagation) built on the toolkit: the project feeds its own downstream science.
- Software archived on **Zenodo with a version DOI and a concept DOI** (Data Availability Statement); the paper itself submitted to a journal special issue.

**Lessons, good:**

1. **One reference implementation + parity testing makes validation transferable.** 1,071 of 1,521 tests check the Rust code against the validated Python reference; correctness is a CI property, not a claim. When the second implementation appeared, it inherited the first's credibility.
2. **The benchmark is a living artefact, not a table in a PDF.** Public harness, identical inputs/parameters for every package, caveats recorded for third-party semantic differences, CI that re-runs it and watches for upstream updates. The comparison *regenerates itself*, so being the centre of the comparison is a durable position.
3. **A deliberate citability stack:** CITATION.cff, Zenodo DOIs, docs.rs, a journal submission, a landing page with interactive results. Each is cheap; together they make citing the work the path of least resistance.
4. **Honest scoping as a style:** the survey labels itself "a bounded observation," Table 1 disclaims completeness, benchmark caveats are written down. It costs nothing and makes the strong claims believable.
5. **Licensing split by role:** AGPL for the Python package, permissive dual MIT/Apache for the Rust library meant to be embedded. The licence follows the intended use.

**Lessons, bad / limits:**

1. **Bus factor 1.** "The author carried out this work in his own time and in a personal capacity… no external funding" (Funding statement). The whole stack is one person.
2. **Discoverability tax:** Codeberg-primary keeps the GitHub mirror at 7★ and Codeberg at 4★ — the work is far more cited than starred; the community surface is thin relative to the scientific surface.
3. **The census is one-shot and keyword-bounded** (by the author's own label): a 2026-10-01 snapshot with seven search terms. Anything published after, or named differently, is invisible — already true of our December crates. A survey like this is a photograph, not a feed.
4. **One-line characterisations flatten.** The "discrete plug-in" mislabel above is the small price of census compression — worth remembering when we write one-liners about other people's crates.

## (d) Proposals — relam as a community function

Relam's connection to this paper is direct, and it is ours to make: relam *is* an information-channel research programme (SuperInstance/relam: "Relaminarization as an Information Channel" — entropy, transfer entropy, and cross-domain channel capacity measured across the laminar↔turbulent transition), and its measurements are exactly this paper's domain. Concretely:

1. **The estimator swap (first, cheapest, highest value).** Relam's own README caveat 2: "Estimators are plug-in with known finite-sample bias… Numbers will move as estimators improve." Re-run relam's three headline results through the infomeasure/infomeasure-rs estimator families with its permutation significance tests: (i) exp05's cross-domain capacity peak — 1.74 bits at L=8π vs 0.05 at 16π, 65× the shuffled null; (ii) the exp02/exp08 dTE arrow and its laminar artifact floor; (iii) exp04's hysteresis memory gap. Publish which numbers survive estimator change, in SuperInstance-papers, as a relam entry. This hardens relam's science *and* is the natural reciprocal move: a survey author gets a real transition system stress-testing his toolkit; we get validated numbers instead of plug-in numbers. (Proposal only — no contact has been made.)
2. **Ship `relam-audit` as a tool.** Today's governor result generalises: up-sweep, down-sweep, wiped control, gap report (85-percentage-point refusal gap at matched θ, ledger-carried). Package that protocol as a small standalone tool — input: any system with a swept parameter and an observable; output: the hysteresis gap curve in a standard JSON schema — packaged the way infomeasure-rs is: single portable artefact, no runtime dependency, one-command run.
3. **Take the two cheapest citability items we lack.** Relam already commits its result JSONs with config + seed recorded. Add `CITATION.cff` to SuperInstance/relam and archive a versioned release of the hysteresis/capacity curve dataset on Zenodo for a DOI. An afternoon's work; it converts "a repo Casey maintains" into "a citable artefact."
4. **Be comparable on purpose.** The census lesson: work gets cited when it shares a task and a harness. Relam's KS/CML reference systems should ship with fixed seeds and a one-command runner, so another group can put *their* estimator or *their* system beside ours on identical inputs — the exact move that made infomeasure the centre of its ecosystem. Our crates were catalogued but unbenchmarkable; relam should not repeat that at the level of a whole research programme.
5. **One landing page.** A single page (in SuperInstance-papers) with the interactive gap curves — up/down branches, capacity peak, audit results — modelled on infomeasure.org/benchmarks. People cite what they can see.

*Standing note: this note corrects the shorthand "the paper used our repos." It catalogued three of them in a census and excluded them from its benchmark, accurately in two cases and with one mislabel in the third. The opportunity is not grievance — it is that the best-validated estimator toolkit in our exact measurement domain now exists, is permissively licensed on the Rust side, and relam's headline numbers are precisely the kind that estimator choice can move.*
