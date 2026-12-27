# Paper Scout — science with no repo, built in many languages

2026-12-27. Casey: "scout papers that have no repos built for their science yet and make in many languages."
Absence = exact-title/method/arXiv-ID GitHub search negative + no code link on paper page. Search evidence, not proof.

## Built tonight (Rust + Python + TypeScript each)

| Crate | Paper | Verdict |
|---|---|---|
| [escrow-budget](https://github.com/SuperInstance/escrow-budget) | Zhu & Wang 2026, arXiv:2610.00349, fault-tolerant budget conservation in multi-agent delegation | Six invariants held under fault injection: 100k ops Rust, 57,747 fault ops rejected, 0 violations; Py/TS 40k ops each, 0. Authors' evaluation not reproduced (no traces). crates.io publish finisher armed (429 pacing). |
| [harmonic-entropy](https://github.com/SuperInstance/harmonic-entropy) | Mesner 2025, arXiv:2505.20153 | Rate claim holds in efficiency regime (Zipf s=3: n·MSE 1.58 vs bound 1.55); fails at boundary s=2 and heavy tails as hypothesis requires. Loses finite-sample MSE to Miller-Madow everywhere tried — value is worst-case guarantee. crates.io finisher armed. |
| [seqe-guard](https://github.com/SuperInstance/seqe-guard) | Fischer & Ramdas 2024/25, arXiv:2407.15733 | **Published crates.io 0.1.0.** Validity P(d>0)=0.0253≤0.05 global null; shortcut = brute-force closed testing 600/600; 2-10x Holm count under numerous weak signals, loses sparse-strong. Paper Example 2 reproduced: d=337 (paper ≥306). |

PyPI/npm: no credentials on ProArt — ports in-repo with tests, noted in READMEs.

## Scouted, ranked, not yet built

Lane B: PCN-Rec proof-carrying negotiation (arXiv:2601.09771); distributed sparsest cut via eigenvalue estimation (2508.19898); operator-valued free probability inner rank (2308.03667, prestige math); minorized TV-chi2 mixing envelopes (AIRR 2026, verify formulas first); HNF integer-relations lattice (2605.07784, exact small version only).
Lane A: partial identification via conditional LPs (Ben-Michael 2506.12215, flagship honest-uncertainty); **BUILT lane-D: partial-identification-lp (bounds+certificates; inference layer open).** rapid mixing PSD certificate (2504.03406); conserved capacity two-level allocation (2608.07747, Salesforce authors — IP caution); sheaf Laplacian learning (2501.19207); multi-agent submodular coordination MA-OSMA (2502.05028); quasi-uniform designs exact rational (2610.41592, direct-stream subset first); finite free convolutions regularity (2505.15575).

Excluded, code exists: PolyNSD, Sheaf-FMTL, copid, Proof-Carrying Numbers, PCCC, SNF Lean.
