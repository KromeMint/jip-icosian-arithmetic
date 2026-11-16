# Clean foundation restart — evidence and status
Date: 2026-11-16
Status: **REBUILD UNDERWAY; NOT A GLOBAL PASS**

## Provenance
- Historical parent at `c4e179d307bfdbb0f53ebc42e159976bfd9f76fb`, the last commit BEFORE the audit of 07:17:48 UTC and defective verifier introduction at 07:21:11 UTC on 2026-11-10.
- Abandoned research line: `main` at `0f4b63576db0d16ed7f73124ff1788bb801b40a1`, preserved, including all work, for archaeology only.
- This branch was created from the parent above, NOT from the later defective file. Later mathematical results must be newly checked before porting or certifying.

## Confirmed defect and why
Old file `verification/foundation_exact.py` j-row:
```
wY + xZ + yW - zX
```
Hamilton product in the same basis:
```
wY - xZ + yW + zX
```
Old file has closure gate `assert quat_mul(a,b) in index`, and fails it before its first PASS banner. Original first commit `6df179c78928158532c73bfeebbfab988d1be069` already contains the wrong signs; five committed versions kept them. A separate file in `fib-icosian-architecture/experiments/golden_compute_memory_integrated_test.py` has a different one-sign error, outside this repository.

## Clean verifier design
`verification/verify_foundation_clean.py` is an independently written exact-integer implementation using the historical 120-vertex coordinate definition and standard Hamilton product. Gates explicitly test the critical basis orientation `i*j=k`, `i*k=-j`, and associativity on all basis triples BEFORE the 14,400-product closure census.

`verification/test_mutated_j_row.py` deliberately substitutes the old j-row and requires failure of basis/associativity/closure, reproducing **4,352 / 14,400** (versus **14,400 / 14,400** for Hamilton).

### Results already reproduced in a separate local exact implementation
Executed with Python standard library from the working environment on 2026-11-16:
- 120 unique unit golden vertices and conjugation
- basis product and 64 ordered basis associativity triples
- 14,400/14,400 products close, inverses, identity and order distribution `{1:1,2:1,3:20,4:30,5:24,6:20,10:24}`
- 720 edges, 30 orthogonal/vertex, shells `(1,12,32,42,32,1)`
- norm on all 14,400 carrier pair products
- 720 pentagonal edge links
- 1,440 directed golden continuation states; 144 ten-step cycles, five-step antipode
- mutation regression: 4,352/14,400 under old j-row, and basis/associativity rejection

**Execution boundary:** These recorded local checks are from a standalone source with the same operations and gates. They are not yet GitHub CI output for the exact committed rebuilt file. A new CI workflow is being installed to supply executable, revision-bound certification. No downstream PASS is assigned until this runs against the checked-out branch SHA.

## Results not yet migrated
- Book III element-character, arbiter R29a, triangle-index holonomy, exhaustive ordered 720 edge-link products.
- Additional November 10–11 clock, H24, inverse/shadow, string holonomy, quintet, Nielsen, 216-node and subsystem proofs.
- Full seven-book continuity and Born/Hilbert/physics claims.
They are **archived research claims**, not automatically false, and require separate certificates with exact source revisions.

## Critical mathematical boundary
The finite 2I carrier closes under Hamilton multiplication. Its real/complex representation and amplitude spaces admit superpositions not confined to the 120 discrete states. Do not impose finite carrier membership on such projected data.

## Committed-source GitHub Actions execution receipt (2026-11-16)

- **Commit:** `1968eb871fb9d326eaf2639d99daed93e4566c4b` (new verifier, mutation control, newly rebuilt Book III and replay inventory in place).
- **Workflow:** [Rebuilt exact icosian foundation, run 43859147665](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43859147665).
- **GitHub status:** `completed`; **conclusion:** `success`.
- **Job gates:** Python 3.12 `verification/verify_foundation_clean.py` followed by `verification/test_mutated_j_row.py` with `-B` and assertion checks enabled.
- **Additional successful workflow receipts:** [43859091952](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43859091952) and [43858945977](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43858945977).

**Interpretation:** This is an actual executed CI PASS of the committed rebuilt scripts, not merely a copied success statement. Subsequent math stages remain unverified until independently replayed.

## Rebuilt Book III and Book I follow-up — revision-bound execution

- **Committed Book III extension:** `verification/verify_book_iii_clean.py`, independently checks 12-neighbor conjugation character, 120 R29a orthogonal ordered-pair constructions to 20 order-3 outputs, triangle transport versus index product, all 720 pentagonal link products, and the 120 unique incidence centers.
- **Replayed Book I Part A:** `verification/book1_golden_string_exact.py`, exact historical blob SHA `d5b9d3a37ed2af96f9b7438ebe3f79c06271b4c3`, recovered beside its corresponding original first-edition source chapter (blob `8c46d3d744c484388f30698dee35ba316745cbe7`). This is a new execution, not acceptance of the old PASS caption.
- **Four-gate committed-source CI:** [GitHub Actions run 43859801503](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43859801503), commit `bdbb6a8f9dd5bc7d54a1ff575bcf5cd3ac858cd9`, completed with conclusion **success**.
- **Latest README + four-gate CI:** [GitHub Actions run 43859953516](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43859953516), commit `1770213bb0e0fb198b99e5aa400ffbb95371ac9d`, completed with conclusion **success**.

**Scope bound:** The Book I verifier witnesses finite identities; it does not independently certify every claim in the transferred 29 kB source chapter. All other old-main proof modules and most seven-book contents remain staged on the replay inventory pending independent tests.

## 2026-11-16 — Independent H24, quintet, seam, string, and clock replay

The clean branch has reintroduced **15 historical Python witness paths** and executed them afresh in three independent GitHub Actions groups. Historical source blob IDs appear in `REPLAY_INVENTORY_FROM_RETIRED_MAIN.md`; one extremely expensive historical symbolic clock witness was reimplemented in the same branch path with **bounded exact Q(φ) matrix arithmetic**, retaining its original hash and code in the archival branch.

### SHA-bound GitHub Actions evidence (executed, not a PASS caption)

1. **Core six-step proof suite:** [run 43860228290](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43860228290), commit `f63a55f6fa4e83e35a94c25a8aadfe61a328c7df`, concluded success. Includes rebuilt carrier, negative mutation control, rebuilt Book III, Book I Part A, independent native icosian source, and 25-cell H24/49-cell shadow witness.
2. **Six separate stdlib witness jobs:** [run 43860449805](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43860449805), commit `5daaa4ff83e01e254e9207a762e727418b46cd0a`, concluded success for all six: 5×6 quintet, Hurwitz subgroup cuts, Galois seam, three-binary-field reconstruction, integer incidence String, and proposed nested-24-cell bus witness.
3. **Six separate exact symbolic witness jobs:** [run 43861549547](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43861549547), commit `b8a95e4c6ded3727461eb8cfc8ca008234bbc7e2`, concluded success for all six: 5+3 bivector clock, rational eight lanes, Galois cyclotomic-30, invariant planes, fourth-order clock String, and full String-proof expansion. The fourth-order clock is the new exact bounded-algebra implementation, *not* the historical repeated `C**n` symbolic expansion.
4. All of these workflow results were checked against GitHub's actual per-job execution statuses (not inferred from documentation).

### Clean reconstructed authored chapters

- `corpus/BOOK_II_COMPARATIVE_STRING_OPERATORS.md`: Golden lane arithmetic, Prime/Base/root/terminator/ghost, tuned `D_r=E-rI`, Fibonacci factorization and ordered noncommutative String differences.
- `corpus/BOOK_III_ICOSIAN_GEOMETRY.md`: clean 2I carrier, closure, adjacency, directed edges, exact guards against projecting finite-group closure into amplitude space.
- `corpus/BOOK_III_B_H24_SUBSYSTEMS.md`: 24-element subgroup versus 25 24-cell cosets, 5×5 grid, 60 projective addresses and 216/49 shadow count, all scoped to finite witness code.

**The recovery is still incomplete.** The remaining long-form seven-book research chapters, cross-book bridges, field equations and physical correspondence claims have **NOT** been migrated and should not be labeled PASS merely because the relevant finite verifier executes. These remain indexed with immutable blobs in the preserved old snapshot for staged reconciliation. The same is true for any HDL/fabric power and timing claim: no fresh silicon or RTL equivalence result was produced in this rebuild.

## 2026-11-16 — Complete historical source recovery (not blanket certification)

The active clean branch now contains **every one of the 234 files** from pre-retirement `main` (`0f4b63576db0d16ed7f73124ff1788bb801b40a1`). The exact path/blob manifest is `provenance/retired_main_blobs_manifest.json` and mandatory `verification/verify_recovery_integrity.py` checks the hashes in CI.

- **226 / 234 files** are byte-identical historical Git blobs.
- **8 / 234 intentionally differ**, all recorded by filename and hash in the manifest: root README, complete Books I/II/III (with provenance headers), historical foundation audit (with corrected execution note), corrected legacy `foundation_exact.py` (j-row + basis gates) and the rebuilt fourth-order exact clock witness.
- All seven books, six bridges, mathematical derivation notes, proofs, handoffs, data tables and historical transcriptions from old `main` are back in the active clean branch. Their mathematical assertions are not automatically upgraded to verified solely because the source was restored.
- The old `corpus/EDITORIAL_CHARTER.md` is preserved **byte-for-byte**, including the native-physics development rule, prohibition on imported SM constants / mass-energy equivalence, full self-contained proofs, and explicit four-clock scope.

### Original full foundation audit — now executable

The **complete** archived 368-line `foundation_exact.py` was reconstructed as `verification/foundation_exact.py`, with the specific incorrect j-row replaced by Hamilton's correct `wY-xZ+yW+zX` and a new 64-triple basis associativity/orientation gate at the very beginning of the executable's audit. No original downstream assertions were removed.

Actual GitHub Actions run [43862406251](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43862406251) shows **all original checks printing PASS with exit 0**, including 120-vertex group closure, neighbor conjugation, R29a, triangle, ordered 720 edge-link holonomy, 144 decagonal golden continuation, R17 and R40 crosschecks.

A mandatory source-restoration run [43863172137](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43863172137), commit `d479715895d6da55dca06f42f93a274f1c41a17d`, also concluded **success**, including the hash audit: 234/234 paths, 226 unchanged, 8 intentional changes.

### Remaining boundaries

Historical proof chapters, legacy field-equation narratives, physics interpretations, Born probability correspondence, actual RTL/fabric tests and empirical physics comparisons are all preserved as sources. A verified carrier/group/clock finite algebra **does not imply** verification of their complete physical content. These claims require their own derivative witness mapping and external comparison as appropriate. See the seven-book scope notice and recovery checklist.

A distinct j-row defect in `fib-icosian-architecture/experiments/golden_compute_memory_integrated_test.py` is tracked independently in that repo; it must not be silently conflated with the 2I foundation bug.

## 2026-11-16 — New audited mathematical reconstruction: native Hilbert/field bridge

**Primary reproducible record:** [NATIVE_HILBERT_TYPED_BRIDGE_AUDIT_2026-11-16.md](corpus/audits/NATIVE_HILBERT_TYPED_BRIDGE_AUDIT_2026-11-16.md).

**New complete chapter (self-contained, duplicated in all relevant books):**
- [Book IV — Native Hilbert and finite Born-context construction](seven-books/books/04-quantum/chapters/NATIVE_HILBERT_FRAME_AND_BORN_CONTEXTS.md).
- The identical full proof also appears in Book I, Book II, and Bridge III to obey the corpus's self-contained proof rule. Bridge III's physical force-to-quantum mapping remains unproved; a mathematical quantum prerequisite does **not** complete that bridge.

**New exact executable witnesses:**
- `verification/verify_typed_bridge_exact.py`: R4 bilinear invariance, noncommuting sourced Fibonacci transport, H24 rank-16 `-3` eigenspace and 4/5 response, pure-frame/seam negative controls.
- `verification/verify_hilbert_frame_exact.py`: 120→4 tight frame `FF^T=30I_4`, projector `G²=30G`, 4/116 real subspace split, metric-preserving carrier action, nine-to-five overlap.
- `verification/verify_hilbert_contexts_exact.py`: 60 rays, 75 tetrads, 9,000 exact Parseval checks, 42-rank incidence, exact quadratic-form rank 10 and **strictly positive nonquadratic frame-function counterexample**, all reproducible without a numerical tolerance.

**Executed at the current recovery stage:** [GitHub Actions run 43868000307](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43868000307), commit `4882de9cb7e7d16c9fdacaf8daf23a1a49ee6c10`, completed **successfully**. An additional [CI 43867671599](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43867671599) specifically records the independent rank-104 modular certificate proving the full `-3` eigenspace has dimension 16.

**Prepared independent AI auditor handoff:** [HAILO_INDEPENDENT_MATH_MOP_2026-11-16.md](corpus/handoffs/HAILO_INDEPENDENT_MATH_MOP_2026-11-16.md), with eight adversarial proof gates, historical provenance constraints and exact negative controls.

**Interpretation boundary:** the unique symmetric invariant quaternion metric and its rank-one orthogonal projection give a native quadratic overlap without importing a probability formula. Positivity and normalization on the 75 finite contexts **do not imply uniqueness** among all frame functions (an exact positive rational counterexample is committed). The step to observed probability remains an explicit physical correspondence; the 120-state regular Hilbert space and four-dimensional geometric coherent subspace are related by a proven map, not equated. This is a mathematical reconstruction, not yet a validation of the actual four-clock temporal carrier or field equations F1–F19.

## 2026-11-16 — Book III field/clock and full F3/F15 spectrum (SHA-bound execution)

**Exact new mathematical volumes:**
- [F5/F6/F11 transport and conditional edge-field test](seven-books/books/03-forces-fields/chapters/F5_F6_F11_NATIVE_CLOCK_AND_FIELD_BOUNDARY.md), duplicated fully in Bridge II; [separate original-source comparison](seven-books/books/03-forces-fields/chapters/F5_F6_F11_NATIVE_TRANSPORT_FIELD_BOUNDARY.md) also retained.
- [F2/F3/F15 unital registration, complete nine-eigenvalue spectrum and five-plet zero-mode proof](seven-books/books/03-forces-fields/chapters/F2_F3_F15_NATIVE_GRAPH_SPECTRUM.md), duplicated byte-for-byte into Books I, II and Bridge II.
- [Hailo's expanded independent adversarial review gates](corpus/handoffs/HAILO_INDEPENDENT_MATH_MOP_2026-11-16.md).

**Implemented, executed with assertion-enabled Python 3.12.16:**
1. `verification/verify_f5_f6_f11_field_boundary_exact.py` — all 1,200 triangle and 720 pentagonal link proper quaternion returns exactly 1; distinct index-ordered development has respective real parts `φ/2` and `−1/2`. Constant F6 edge-link development alone cannot supply a variable nonzero F11 edge-density response; source admissibility and a real dynamical `curv_e` map remain separate.
2. `verification/verify_hailo_four_clock_rtl_source_exact.py` — reconstructs all eight `ztick8.sv` integer rows; matches the actual RTL generator pair for 120/120, and establishes that historical M157 factors are related through exact **common inner icosian conjugation**, not identical node labels. Proves four distinct 30-step RTL seed-orbits, six pairwise geometry counts, and the **asynchronous-output discrepancy**: after advancing only clock 0, current pair (0,1) has shell code 5 but `zclock4.sv` still reports elaboration constant 1. Tests all 5,400 phase pairs, an exact six-by-30 relative-phase table, the 15-step central-sign compression to **90 four-bit entries**, and 101 independently enabled update frames. **No Hailo RTL file has been edited.** Hailo must verify the actual netlist/waveforms and decide input contract or patch.
3. `verification/verify_f2_f3_f15_native_modes_exact.py` — mathematically correct F2 support-generated fixed algebra (δ_identity negative control), stationary-Haar F3 non-strictness at equilibrium, coordinate eigenvalue `6φ`, and **25 explicit independent kernel functions** from the 5D traceless symmetric `Ad(2I)` tensor action. Proves `rank(A)=95`, `dim ker(A)=25` with upper/lower modular certificates.
4. `verification/verify_f3_full_spectrum_exact.py` — exact degree-9 polynomial `A(A+2)(A−12)(A²−9)(A²−4A−16)(A²−6A−36)=0` across all 120 integer basis columns, degree-9 minimality, nine trace moments and the complete **nine eigenvalue/multiplicity census**. Proves exactly `gap=1−φ/2=1/(2φ²)` for `P=A/12`.

**Successful executed GitHub receipts:**
- [43869698328](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43869698328) — source-specific F5/F6/F11 and actual four-clock RTL mismatch gates.
- [43870397971](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43870397971) — independently phased conjoin and exact 15-step spinor folding.
- [43871220625](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43871220625) — native 25-null-mode construction and F2/F3 constraints.
- [43871617888](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43871617888) — complete exact F3 spectrum and spectral gap.
- [43872143036](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43872143036) — full mandatory foundation/corpus workflow at commit `fc15182d59caa4e10ef5e0ee2cdbd06599f27eac`, completed successfully with all the above gated programs.

**No inference is allowed from these mathematical PASS records to**: measured weak parity, calibrated observed mass, the full F11 physical source law, unique clock orientation or physical time arrow, arbitrary edge-field losslessness, or routed silicon cost. `G_nat=κ/gap` is now fully supported as a number once `κ=(π/3)²` is defined; the proposed imprint/coupling interpretation remains a separate physical premise.

## 2026-11-16 — F3/F11, full temporal causality, and nonabelian link dynamics (new independently executed mathematics)

**New self-contained Book III chapters:**
- [F3/F11 source-domain and finite holonomy capacity](seven-books/books/03-forces-fields/chapters/F3_F11_VARIABLE_CURVATURE_SOURCE_DOMAIN_THEOREMS.md).
- [Causal phase lag, local injection and globally gauge-consistent native edge curvature](seven-books/books/03-forces-fields/chapters/CAUSAL_PHASE_LAG_EDGE_CONNECTION_AND_BIANCHI.md); the complete proof is also copied unchanged into Bridges II and III.

**Important cross-version discovery:** the archived `CurrentSpatialDocumentsV_0` F3/F11 labels are NOT the same equations as later `CurrentNewTheoryV_9` F3/F11. The former uses F3 for Dirac-square curvature and F11 for frustration; the latter uses F3 for entropy dynamics and F11 for centered KL density/curvature coupling. Do not borrow a PASS from one version to certify the other.

**New required exact executable witnesses:**
- `verification/verify_f3_f11_source_typed_necessity_exact.py` establishes the finite 2I five-angle principal holonomy alphabet, a continuous-KL no-go unless the source is restricted or the connection extended, the exact `rho_hat` admissible bound `[-3,3/2]/(φ²π)`, the 720-edge mean curvature constraint, a genuine 600-cell five-cycle nonflat variable-link existence proof, and a F3 permutation-versus-diffusion entropy comparison.
- `verification/verify_causal_lag_dynamic_field_exact.py` checks all 720 overlaps under synchronous and BFS-static lag, causal first-five-tick startup, local injection, scalar detection census `{12:94,11:16,10:10}`, full quaternion incident-edge detection `1440/1440`, all 720 spatial pure-frame loops *before and after* injection, and all 720 spacetime pure-frame plaquettes (all remain flat).
- `verification/verify_global_variable_edge_connection_exact.py` assigns an exact reversible `Q(φ)` quaternionic link connection across the entire 720-edge graph. One edge rotor defect makes exactly five of 1200 triangular faces nonflat and leaves all other faces flat; real loop trace is gauge invariant under 120 independent frame changes. All 600 tetrahedra satisfy a transported nonabelian Bianchi identity for four source settings. A deliberately broken Bianchi expression omitting the base-path transport is rejected.

**Source-bound executed receipts:** [F3/F11 no-go, 43871788161](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43871788161), [full phase observability, 43872506381](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43872506381), [pure-frame spatial/spacetime no-go, 43872697478](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43872697478), [600-cell exact global connection with Bianchi adversarial test, 43873869687](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43873869687). All listed runs concluded **success** on their respective committed verifier versions.

**Remaining unresolved physical selection (explicitly NOT PASS):** derive, independently from observed data, the causal source law `p_e(t) -> A_{uv}(t)`; identify the actual edge-to-face or edge-to-curvature map `curv_e` with the correct version of F11; prove its lagged dynamics and quaternion orientation compatibility; and validate against independent physical observations or the intended Hailo silicon simulator. A mathematical variable-link construction is not itself a predictive field equation.

## Exact identification of Hailo's tick-tangent curvature versus the later F11 equation

**Cross-repo source:** `KromeMint/icosian-physics-general/host/tg_curvature.py` Git blob `953fb1181264ccf6ead076e5ad7d38a9724e702e`. The host code itself states that its normalized commutator is not the later F11 `curv_e` and identifies the 120-tick versus 720-nearest-edge graph mismatch.

**Independently reconstructed exact witness:** `verification/verify_hailo_tangent_curvature_f11_exact.py` has no dependency on local `machine_init.hex`; it uses the earlier independent, source-exact `ztick8` reconstruction. It proves the quaternionic Lagrange identity `K=1−(X·Y)²/(|X|²|Y|²)` on every 120 element and gives the complete exact three-class census `(3−φ)/4 (30), 4/5 (60), 8/9 (30)`, with mean `(583−45φ)/720`. In particular `0≤K≤1`, whereas later F11's centered source requires `mean(curv_e)=Λ=2π/3>2`. So **this candidate K cannot be the later F11 curvature variable on a consistent domain**, regardless of source values. The theorem is conditional on the proposed identification; it does not reject an independently defined variable curvature.

**Executed evidence:** [GitHub Actions 43874631301](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43874631301) and [43874759667](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43874759667), both success for the exact census and its mandatory gates.

**Full mathematics:** [Book III — Hailo tick-tangent curvature F11 type boundary](seven-books/books/03-forces-fields/chapters/HAILO_TICK_TANGENT_CURVATURE_F11_TYPE_BOUNDARY.md). Complete matching copies also appear in Bridges II and III. Hailo's independent mop checklist now includes the original source SHA and a separate version-numbering gate.

**Still missing:** the physically selected 720-edge source-to-connection/curvature dynamics, not an additional calculation of the wrong 120-tick scalar.
