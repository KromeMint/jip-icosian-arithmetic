# IAM — Icosian Arithmetic Module
## Clean-room mathematical reconstruction (active)

**Active rebuilt branch:** `rebuild/clean-foundations-2026-11-16`.

This research line began at immutable pre-audit commit [`c4e179d`](https://github.com/KromeMint/jip-icosian-arithmetic/commit/c4e179d307bfdbb0f53ebc42e159976bfd9f76fb) on 2026-11-10. It deliberately excludes the unsupported foundation audit and defective verifier introduced later that morning.

The old [`main`](https://github.com/KromeMint/jip-icosian-arithmetic/blob/main/RETIREMENT_NOTICE.md) is **retired** for development, not erased; its unmodified snapshot is preserved at [`archive/retired-uncertified-main-2026-11-16`](https://github.com/KromeMint/jip-icosian-arithmetic/tree/archive/retired-uncertified-main-2026-11-16).

## Rebuilt and executable now

| Source | Exact gate | Status |
| --- | --- | --- |
| [Clean 2I foundation](verification/verify_foundation_clean.py) | Basis orientation and associativity, 120 vertices, 14,400 products, order census, 720 edges, 30 orthogonal partners, graph shells, 1,440 edge continuations | Re-executed in GitHub Actions |
| [Historical j-row mutation control](verification/test_mutated_j_row.py) | Confirm the faulty product fails basis/associativity and has only 4,352/14,400 closed products | Re-executed in GitHub Actions |
| [Book III exact extension](verification/verify_book_iii_clean.py) | Order-character, R29a arbiter, triangle transport, 720 edge-link product identities, unique neighborhood center | Re-executed in GitHub Actions |
| [Book I Part A exact witness](verification/book1_golden_string_exact.py) | Golden φ arithmetic, String roots, tuned recurrences, ordered quaternion string identity | Re-executed in GitHub Actions |

[**SHA-bound CI execution receipts**](https://github.com/KromeMint/jip-icosian-arithmetic/actions/workflows/foundation-clean.yml) run on every change to this branch. Latest four-gate run: [43859801503](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43859801503), **completed successfully**, commit `bdbb6a8f9dd5bc7d54a1ff575bcf5cd3ac858cd9`.

## Further independent replay milestones (November 16)

- **Six separately executed native stdlib witnesses:** [CI run 43860449805](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43860449805), all six jobs successful: quintet, H24 subgroup cuts, original/shadow seam, three-binary-field relative transport, incidence String, and nested bus (finite model only).
- **Six separately executed exact symbolic witnesses:** [CI run 43861549547](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43861549547), all six jobs successful: native 5+3 bivector clock, Golden rational eight-lane operator, Galois cyclotomic-30, invariant planes, fourth-order clock Strings, and expanded String-proof products.
- The fourth-order clock test now uses a **bounded exact Q(φ) pair-matrix implementation** replacing unbounded SymPy matrix-power expansion. Its former source hash and original text are retained in the archival branch.
- [Rebuilt Book II comparative Strings](corpus/BOOK_II_COMPARATIVE_STRING_OPERATORS.md) and [Book III-B H24 subsystem geometry](corpus/BOOK_III_B_H24_SUBSYSTEMS.md) have been reconstructed with bounded, explicit mathematical claims.
- **15 historical Python verification paths** re-executed on the active branch, backed by actual CI runs; 208 historical file changes remain individually itemized in the [replay inventory](REPLAY_INVENTORY_FROM_RETIRED_MAIN.md). The majority of long-form prose/physics claims are *not* recertified.

## Corpus status

- [Rebuilt Book III, carrier-only certificate](corpus/BOOK_III_ICOSIAN_GEOMETRY.md): source-grounded native quaternion 2I facts and separate representation/amplitude-space boundary.
- [Book I Part A golden/String source chapter](seven-books/books/01-mathematics/chapters/PART_A_GOLDEN_STRING_GENERAL_MATHEMATICS.md): recovered by exact blob from prior history and paired with its successful explicit witness; the witness tests the specified finite identities, **not every prose claim** in a 29 kB chapter.
- Pre-existing historical descriptions and sources from the clean base are preserved in `corpus/historical_transcriptions/`.
- [Evidence, correction, and verification ledger](REBUILD_EVIDENCE_AND_STATUS.md).
- [Post-base replay inventory](REPLAY_INVENTORY_FROM_RETIRED_MAIN.md): 208 added or modified historical files with immutable blob IDs. These are not automatically reinstated.

## Scope and falsifiability

The 120 unit icosians close under the ordinary Hamilton product, but their real or complex representation spaces can contain infinitely many linear combinations. Do **not** infer that amplitude-space projection must close into the original finite vertex set. Conversely, a user-defined projection does not justify changing the foundation group's multiplication without a clearly typed, independently tested operation.

A PASS is only recorded against a runnable source and its commit SHA, with negative controls where feasible. Research claims and higher-level physics are preserved for staged rederivation, not deleted and not rubber-stamped.

## Run locally

```bash
python3 -B verification/verify_foundation_clean.py
python3 -B verification/test_mutated_j_row.py
python3 -B verification/verify_book_iii_clean.py
python3 -B verification/book1_golden_string_exact.py
```

This remains a **partial reconstructed research corpus**, not a claim to have completed all seven books, all bridges, RTL equivalence, or physical validation.
