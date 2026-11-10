# 600-cell holonomy atlas — verification / status manifest (2026-11-10)

**Full manuscript:** `corpus/audits/NATIVE_600_CELL_HOLONOMY_ATLAS_V1_2026-11-10.md`; independently complete copies in Books I, II, and Bridge I. Historical primary sources were not overwritten.

**Companion downloadable source archive:** `native_600cell_holonomy_atlas_2026-11-10.zip`; SHA-256 `194ae0c63262a55d14f3484088e2fc444abb7166cc700c382906e45007d78a54`. ZIP integrity passed; all 20 static payloads and the separate manifest payload were checked against the included `SHA256SUMS.txt`.

## Five completed scripts — Python, exact coefficient arithmetic
- `atlas_exact.py` SHA-256 `7f894b0a6b88b826dff606060db77c37a8d1b7914861667b43d91b1ba03e9e98`: 120 golden quaternions, full nine shortest-path classes, Galois shadow classes, all 480 two-sided candidate maps, 1,920 oriented orbits, all five coset bundles.
- `class_algebra.py` SHA-256 `4d7a0aeeb8c9db95b519d7ab95fa7ea03ddc3a8b0efe9f65cf97ee58d8f52611`: nine group conjugacy classes, all 729 integer class structure constants, mixed-class two-step routes, exact degree-nine minimal polynomial and nine spectral multiplicities. SymPy used only for *exact* integer/radical matrix algebra.
- `independent_atlas.py` SHA-256 `ef705ca1990966b5b7c99fb3ce6d4a72af82b5ae5d4386c5b8d0f9ddbe122e58`: independent golden quaternion multiplication, 24-rational-core H24 conjugates, ten Dic3 normalizers of C6, 14,400 original/shadow Q-pair transforms, all 729 class constants, all 480 two-signature candidates, all 480 H12/H24 bundle profiles.
- `fiber_holonomy.py` SHA-256 `cef85c9e2f5dc0f50ccb4d36b3037c5fd139b183054a3918f3e5ca9753c6506f`: entire 30-orthogonal-neighborhood transport and coset internal return permutations.
- `make_tables.py` SHA-256 `cf72a66046cb13f8f911f24b61ecb6bc4dde37f860db0b51381919dda92bae9c`: 120 vertex records, 480 candidate maps, all 1,920 complete ordered 30-vertex circuits.

The underlying two **different** icosian arithmetic generators are archived as `native_incidence.py` SHA-256 `cccfde99689fcfd19c608b7ee879fc6384614b160c3876f5a8e74bdb05b5ae67` and `native_icosian_exact.py` SHA-256 `884e9706a3000f23095c4957bf9c6de373dbe66acb6dcfb1a196187aa30074f9`. Five actual execution logs are included. All five scripts completed at exit 0, and the archive's SHA256SUMS.txt verified.

**Machine-readable outputs:** `class_algebra.json` 9×9×9 class coefficients, `results.json` exact coset and Q-pair counts, `vertex_120_ledger.csv`, `candidate_h30_480_maps.csv`, and `candidate_h30_1920_circuits.csv`, each covered by its own checksum.

### Explicit negative controls and scope
- Galois maps original nearest-neighbor class K1 to the shadow K4 three-hop class. It is **not** a nearest-edge graph automorphism.
- All nine class averages commute, so they **cannot** independently establish noncommutative physical holonomy.
- A coset returning as a set does **not** imply its quaternion members have returned.
- The 480 tested maps `q→aqb` are **not** the author's complete four-clock/1080-tick definition.
- The original source screenshot still reports `rho_hat_moments` and `curv_e_edge_graph` as failures, *not* solved regressions.
- No routed physical measurements, physical field derivations, or silicon implementations are asserted.

**Vertex numbering warning:** The 1–120 index in the output ledger is sorted doubled golden quaternion coordinate order; it must be mapped by *full quaternion value* to hardware or historical node numbering. Never apply the atlas numeric labels directly to Hailo's 81/120 host gate.
