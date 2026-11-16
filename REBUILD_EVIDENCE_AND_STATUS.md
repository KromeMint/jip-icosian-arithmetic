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
