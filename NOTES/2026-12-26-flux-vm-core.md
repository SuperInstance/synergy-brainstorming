# Reinvention #4 built: flux-vm-core 0.1.0 (2026-12-26)

Pieces read: flux-isa (Python register machine, 153/256 slots),
flux-isa-mini (21 ops, no_std, 32×f64 stack), flux-isa-std (jump/call/ret,
max_instructions 1,000,000), flux-isa-edge (34 ops, async/axum, documented
NaN contract), flux-isa-thor (repo is license-only; the thor crate inside
flux-vm has batch ops + simulated GPU timing), flux-vm (self-auditing
collection of independent VMs), flux-vm-v3 (58 ops, hash chain, halt-or-fail),
cocapn-glue-core (tier wire protocol — the glue tell). flux-vm-tests and
fluxvm have no GitHub repo under those names. flux-algebra untouched
(music PLR, not the VM).

The negative space: every piece re-asked "what is the machine?" per target
and answered with a different opcode numbering (ADD = 0x01/0x10/0x09).
None asked what the constraint semantics is such that targets are budgets.
Equation: state' = step(state, opcode) under a per-profile budget, with
fuel conserved — #1's ledger inside the VM.

Built purpose-first, not glued: one 50-opcode table, one step function,
Profile::{MINI,STD,EDGE,THOR} = tier + budgets. Tiers gate resources/
effects (control flow, IO, host effects, batch width), never arithmetic —
that is the simplification knowing the goal buys. Cargo features
mini/std/edge/thor compile in tiers; core is #![no_std], zero deps always.

Proving: 10 parity tests from documented original programs (42 everywhere,
NaN contract, std loop/call 55, fuel bound, mini budgets, halt-or-fail,
bytecode round-trip) + doctest; identical checksums ProArt x86_64
(556.8M instr/s) and Thor aarch64 (316.7M instr/s), bench checksum
0x97783aa5a82d3731 on both. Published from ProArt, registry-verified
flux-vm-core 0.1.0. Originals untouched.

Deficits: no thumbv6m link run; no GPU backend (original's was simulated);
edge networking is host-side by design; parity is documented-contract
vectors, not differential execution of the originals.
