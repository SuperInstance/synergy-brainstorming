# 2026-12-27 — trit-algebra (COMBINATIONS #6, first slice)

Built: [trit-algebra](https://github.com/SuperInstance/trit-algebra) 0.1.0 —
`trit-core` was taken on crates.io (0.11.0, three-valued-logic semantics/AST),
so the purpose name is trit-algebra. One shared algebra: Trit (Z3, Kleene +
Lukasiewicz, lattice meet/join, full adder), exact arbitrary-precision
BalancedInt (no float, digitwise negation, checked to_i128, div_rem_small),
pack5/unpack5 (5 trits/byte, bytes >=243 rejected), TritVec (dot/distances/
meet/join/consensus/entropy), Z3 poly/convolve/det3 (silo-core seed surface),
TritTrie (data-structure parity slice). Applications are examples.

Parity: silo-core documented dot=Neutral, Manhattan=2, entropy example=1.5
bits; ternary-types P+P=N, v.v=N; exhaustive Z3 tables; BalancedInt vs i128
sweep incl. 3^k boundaries; all 243 pack5 patterns roundtrip.
Proving checksum 5946851b5d11b02f identical ProArt x86_64 + Thor aarch64
(100k trits -> 20,000 bytes; 5,000 trie keys). 9 parity tests, clippy
-D warnings + fmt clean, zero deps, MIT.

Remaining #6 families (ML, consensus, scheduling...) stay downstream
applications until their parity tests land. Originals untouched.
