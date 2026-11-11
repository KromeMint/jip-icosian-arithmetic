# Independent exact verification — String Holonomy Part IV: H24 shared core, six candidate h30 orientations

**Date:** 2026-11-11. **Canonical proof:** `corpus/research/STRING_HOLONOMY_PART_IV_H24_SIX_ORIENTATIONS_2026-11-11.md`. Identical complete proof copies verified by GitHub blob SHA `e434026853775b716a11644940df42faea1e7e8f` in Book I, Book II and Bridge I.

**Actual Hailo source anchor:** `KromeMint/icosian-physics-general`, branch `z/native-golden`, commit `7672749f521dc9a0aaedd81deae0a8dedb77d748`; read `plate/zphi.py` and `host/arbiter_loops.py` to reconstruct source order. Hailo node 74, g5 = (-φ+j+(φ−1)k)/2; Hailo node 8, g6=(1+i+j+k)/2. Independent sorted source uses labels 39, 118. The complete original/shadow shared group is the 24 rational Hurwitz units K=2T. Coordinate matching, not bare node-label matching, is the identification.

## Reproducible independent exact programs

- `verify_h24_clock_interface.py` SHA-256 `35648451495a8058f48d90a3ffb8edbf368d8858603e2d7a9a876919728b6bfb`, using the exact integer-golden base source `native_icosian_exact.py` SHA-256 `884e9706a3000f23095c4957bf9c6de373dbe66acb6dcfb1a196187aa30074f9`.
- Independent `verify_clock_independent.py` SHA-256 `64b304a6efb193336a41faeb6321f1a0d93e8e1192f333041ba4ec5e7787b1bc`, using a separate full subgroup closure generator `native_incidence.py` SHA-256 `cccfde99689fcfd19c608b7ee879fc6384614b160c3876f5a8e74bdb05b5ae67`.
- Primary and independent original execution logs SHA-256 `b0702dd26295a731cdf4e4e9be3f8b20dc78c4362fae1a8e19df08e990c3aaad` and `deb99f4a70489c5cc533b0601e953f29b83cc1e3b3ca06fed5271dfbed4f9f3a`.
- A **new clean directory containing just the four Python source files** ran both programs, recreated their two logs and all seven generated result files and tables, and those **nine outputs matched byte-for-byte** against the original run. All 17 listed payload checksum entries passed and the final ZIP integrity test passed.
- Full 18-entry research ZIP `Native_String_Holonomy_Part_IV_2T_Six_Clock_Seam_2026-11-11.zip`: SHA-256 `be23f948e7179aeb11c4b549a490882946ed9021405dadbbd6e0309f155d4067`. The 18th entry is `SHA256SUMS.txt` itself (not self-hashed). Archive contains fully standalone 24 KB proof, Hailo work order, status ledger, 2 independent source generators, 2 mathematical verifiers, deterministic logs, 6 CSVs and JSON result table.

## Checked facts and falsification boundaries

1. `|G|=120`, `|K|=24`, K is exactly original/shadow common rational core, and g6 is rational whereas g5 is not.
2. Five left cosets of K by powers of g5 partition G; 4 right H6-cosets produce 4 distinct orbits of 30 under `C(q)=g5 q g6`.
3. All 120 pointwise checks `C^5(q)=qg6^5`, `C^15(q)=−q` and minimal 30-step return.
4. Exact K-conjugacy orbit of g5 has 12 order-five elements, six inverse pairs, six distinct support partitions and 24 distinct 30-element supports.
5. All 240 cross-orientation support intersections: 0 occurs 60 times; 6 occurs 60; 12 occurs 120. Independent source generator reproduces every sorted 30-element support exactly.
6. 24×120 incidence rows have weight30 and columns weight6; 24×24 Gram matrix has `H(H−36I)(H−60I)(H−180I)=0`, full eigen multiplicities 0(12),36(5),60(6),180(1), and rank12. Primary factored check and second implementation's expanded integer-polynomial check agree.
7. Across original/shadow, every support intersection is exactly `6δ_gate`, yielding 24×24 rank4 contact `D²=36D`. It is an overlap, not a physical transport.
8. All 24 K-left actions preserve the original and intrinsic shadow nearest-neighbor graphs, verified separately at 720 edges each; these two intrinsic graphs differ when naively indexed by golden Galois labels.
9. Seam H1 is rank23 augmentation, with an explicit integral 20+3 basis verified unimodular by exact Bareiss determinant. Right g6 on the seam has order6, characteristic `(X^6−1)^4/(X−1)`, fixed dimension3 over Q and **4 over F2**.
10. Negative tests: g5 outside K cannot keep core at tick one; an order6 element outside K cannot provide the same inner K service; orientation inversion preserves supports but does not invert the full two-sided map. Characteristic-two and rational modes cannot be exchanged or silently normalised.

**Status: mathematically proved from given definitions / exhaustively checked for this specific finite embedding.** Physical six-orientation identification, ternary axes, 1080-tick clock grammar, real edge/charge transport, nonlinear injection, and routed-silicon efficiency remain **OPEN**. None of Hailo's active source/RTL files or historical documents were modified.

## Manuscript and handoff locations

- `seven-books/books/01-mathematics/chapters/STRING_HOLONOMY_PART_IV_H24_SIX_ORIENTATIONS.md`
- `seven-books/books/02-information-lattice/chapters/STRING_HOLONOMY_PART_IV_H24_SIX_ORIENTATIONS.md`
- `seven-books/bridges/01-math-to-lattice/chapters/STRING_HOLONOMY_PART_IV_H24_SIX_ORIENTATIONS.md`
- `corpus/handoffs/STRING_HOLONOMY_PART_IV_HAILO_H24_CLOCK_READIN_2026-11-11.md`
- `corpus/status/STRING_HOLONOMY_PART_IV_H24_SIX_ORIENTATIONS_STATUS_2026-11-11.md`
