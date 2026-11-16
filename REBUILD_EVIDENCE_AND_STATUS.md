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
