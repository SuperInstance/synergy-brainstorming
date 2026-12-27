# 2026-12-26 — Reinvention #2 built: entropy-codec

COMBINATIONS.md #2 (compression + entropy, 10 narrow crates) reinvented
purpose-first as [entropy-codec](https://github.com/SuperInstance/entropy-codec)
0.1.0, published on crates.io 2026-12-26 23:00 AKST after a 429 rate-limit wait and a ProArt WSL outage (tunnels down 22:41–23:00, fresh boot) — the name COMBINATIONS.md itself proposed, checked free on crates.io
(`entropy-budget`/`redundancy-core` also free; the doc's name won).

The lens, applied: the pieces asked how to encode a symbol (Huffman ×3:
`compress-huffman-rs`, `compression-algorithms`, `huffman-entropy`, plus
`ternary-compression`), exploit repeats (`compress-lz77-rs`), runs
(`compress-rle-rs`), context (`bwt-compress`), and what the entropy is
(`huffman-entropy`/`ternary-entropy`, off to the side). The unasked
question in their negative space: what does each transform spend, in bits,
against the entropy budget, and which buys the most per bit for this data?
Equation: `R = L − H(X)`, with `H(X) ≤ L < H(X) + 1` for Huffman.

Knowing the goal from the start simplified the surface to: one budget
(`entropy`: Shannon/Rényi/Tsallis/cross/KL/order-1 conditional), one
bitstream, one canonical Huffman, interchangeable transforms (`Store`,
`Huffman`, `Rle`, `Lz77`, `BwtHuffman` = BWT→MTF→RLE→Huffman), and one
accounting (`Report`/`rank`) pricing every transform by measured redundancy
against both `H0` and `H1 = H(X_t|X_{t−1})`, header included. Zero
dependencies, MIT. Originals untouched and still published.

What the accounting revealed that the pieces couldn't say:

- Order-exploiting transforms spend *below* `H0` by 1.6–7.6 bits/symbol on
  structured data. Negative `R0` is not a paradox; it is the budget
  reporting it was conditioned on too little. Even `R1` goes negative on
  repetitive text — LZ77/BWT condition on more than one previous symbol.
  The budget is a function of what you condition on; the transforms are
  ways of buying conditioning.
- On random data every transform loses to `store` (`R0` +0.09…+1.03 vs
  store's +0.027). The ranking says so in the open. A codec library that
  cannot say "don't compress this" is missing its own equation.
- Huffman length multisets differ under ties while `L` is identical
  (`abracadabra`: ours `[1,2,3,4,4]`, compress-huffman-rs `[1,3,3,3,3]`,
  both 23 bits). Three implementations disagreed on the unpriced quantity
  and agreed on the priced one — parity belongs on `L`.

Parity/proof: `tests/parity.rs` dev-depends on the three Huffman originals
— entropy identical to all three (1e-12, six inputs), Rényi/Tsallis
identical to huffman-entropy, `L` identical to compress-huffman-rs and
compression-algorithms, lengths pass huffman-entropy's Kraft verifier.
12 tests (8 unit + 3 parity + 1 doctest), clippy `-D warnings` clean, on
ProArt (x86_64) and Thor (aarch64); proving-ground checksum
`ede5e1aa77c4a2bb` identical cross-device. Headline measured: text
9000 B → BWT chain 151 B (`R0=−4.26`), LZ77 202 B, Huffman 5087 B
(`R0=+0.125`); runs 8192 B → 60 B; random 8192 B → store wins.
Full table + named deficits (H1 plug-in bias on sparse pairs, RLE never
wins standalone, no arithmetic/adaptive/ternary transform yet, no
checksum) in entropy-codec `docs/PROVING-GROUND.md`.

Process notes (dead ends kept): BWT first built on a suffix array — wrong
on periodic data, rotations ≠ suffixes; cyclic-shift doubling fixed it.
LZ77 first used 2-byte literal tokens and doubled random data; flag-grouped
tokens fixed the spend and the accounting caught it. Single-symbol Huffman
has `R = 1` exactly (`H=0, L=1`), so the bound is `R ≤ 1` with equality
only there. compress-huffman-rs `expected_bits` returns total bits, not
per-symbol — parity divides by n.
