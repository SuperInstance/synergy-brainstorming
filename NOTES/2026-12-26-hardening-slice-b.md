# 2026-12-26 hardening slice B (20 crates)

Audited against STANDARDS.md: eight fixups (si-homomorphic-hash,
si-zero-knowledge, si-commitment-scheme, flux-algebra,
conservation-sheaf-flow, edge-conservation, ergodic-transport,
west-african-math) + batch-1 twelve (lau-free-probability-agents,
lau-harmonic-analysis, lau-information-geometry, witness-topology,
difftop-rs, ternary-tensor, simulated-anneal, line-sweep-rs, topo-merge,
convex-rs, huffman-entropy, heat-spectral).

Findings that generalize:

- The batch-1 finisher's two failures (difftop-rs 0.3.1, convex-rs 0.1.2)
  were both dirty-Cargo.lock publish aborts after the bump was already
  pushed — registry lagged manifest by one patch until this slice
  (0.3.2 / 0.1.3). Publish from a clean tree or the bump strands.
- conservation-sheaf-flow-rs master is branch-protected (required `test`
  check, enforce_admins): direct push rejected GH006. Route is branch +
  PR + merge, then publish. Its CI also caught what local clippy missed:
  adding `clippy --all-targets` lints test code, and CI clippy (1.101)
  flags needless_range_loop in tests that the ProArt toolchain passed.
- crates.io update bucket is account-wide and shared: publish_merged
  (207-crate sweep), the new-crate queue, slice A and this slice all drew
  429s from ~23:20 AKST. Version bumps are not exempt in practice once the
  burst is spent; retry-after rolled +1 min per attempt. Fix/push first,
  publish from a patient retry queue, never race the same crate.
- homepage == repository in 4 manifests (si-homomorphic-hash,
  si-zero-knowledge, ergodic-transport, west-african-math): removed per
  STANDARDS. Batch-1 homepage = crates.io URL left as-is.
- Cross-links: 18/20 READMEs named no sibling crate. Related-crates
  sections added with handoffs named (crypto trio; conservation pair +
  heat-spectral diffusion; lau trio; witness/topo/difftop topology;
  anneal/ergodic/convex optimization; huffman/info-geometry entropy).
- Teaching-toy warnings in the si-* trio untouched, verbatim.
- Library-path unwrap()s were rarer than grep suggested (most are tests):
  3 real ones removed (lau-free-probability-agents x2,
  lau-harmonic-analysis denoise).

Remaining vs STANDARDS: examples/basic.rs absent in most batch-1 crates
(proving_ground.rs present and compiling everywhere; docs are
THOR-PROVING-GROUND.md, not PROVING-GROUND.md).
