# IAM clean rebuild — repository-wide verification audit
**Date:** 2026-11-16  
**Verified source snapshot:** `b4fb9e12e541cf02a511ac1ce89cafe240c6bc0e`  
**Scope:** executable and documentary hygiene across the active mathematics repository; **NOT a physical-theory or entire-seven-book proof certification**.

## Executable results: independently reviewable receipts

Three completed GitHub Actions workflows on the SAME commit:

| Workflow | Run | Outcome | Covered checks |
| --- | --- | --- | --- |
| [Rebuilt exact icosian foundation](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43864290993) | 43864290993 | **SUCCESS** | Source recovery integrity, corpus link/structure audit, clean 2I group verifier, Book I exact String/Golden arithmetic, repaired *full historical* foundation verifier, clean Book III extension, independent native 2I and H24 reference, mutated j-row negative control |
| [Native separate witnesses](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43864291085) | 43864291085 | **SUCCESS; six jobs** | Quintet, Hurwitz subgroups, original/shadow seam, signed relative transport fields, incidence String arithmetic, finite nested bus model |
| [Symbolic separate witnesses](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43864291030) | 43864291030 | **SUCCESS; six jobs** | 5+3 bivector clock, eight rational golden lanes, cyclotomic-30/Galois pairing, invariant 2-planes, bounded exact order-four String clock, expanded exact String proof program |

**21 Python programs** under `verification/` appear in the named CI workflow wiring (19 mathematical/negative witnesses plus two structural/provenance auditors). All 21 parse under the branch CI runtime. Each actual Python run requires a successful process exit; matching a line containing the word `PASS` does not constitute certification.

### Foundation defect and mutation control

The old archived verifier's j-row is `wY+xZ+yW-zX`; the ordinary Hamilton product in the same basis requires `wY-xZ+yW+zX`. The original full program with corrected row and pre-execution basis/associativity gates has now **actually executed**, including the R29a arbiter, the 720 indexed edge-link products and the R17/R40 algebra counterchecks.

- Good Hamilton: **14,400 / 14,400** carrier products remain in the 120 unit icosians.
- Historical mutation: **4,352 / 14,400** remain in the carrier; basis orientation and associativity reject it.

The finite 120-set group closure is **not** an amplitude-space/representation closure requirement. Distinguish 2I group products, 4D quaternion-vector arithmetic, linear combinations in representations, and physical measurement correspondence.

### Historical source-integrity gate

`verification/verify_recovery_integrity.py` checked **234/234 historical paths** against the frozen pre-retirement history: **226 original Git blobs are byte-identical**, and **eight deliberately altered source files are separately recorded by *their exact reviewed blob hashes*** in `provenance/retired_main_blobs_manifest.json`. This prevents an arbitrary change to a path in the allowlist from passing undetected.

The frozen original stays at `archive/retired-uncertified-main-2026-11-16`; the original `main` is marked retired. A clean Git branch is not automatically repository-level branch protection; the retirement notice states this.

## Whole-corpus structure and link checks

`verification/audit_repository_structure.py` executes in required foundation CI.

- All active authored Markdown relative file links checked for existing repository targets. Initial run identified **eight genuinely broken links**, all in `seven-books/README.md`; these were repaired. New run: **zero broken file-like links**.
- Mathematical `[expression](expression)` shorthand is not treated as a filesystem hyperlink, avoiding changing valid formulas to satisfy a naive text parser.
- Across **25 shared chapter filename families**, **22 families are exact duplicate texts**; the other **three** have distinct single introductory paragraph but byte-identical remaining proof bodies across Book I, Book II and Bridge I. No current substantive duplication drift was detected.
- Eight verifier programs may print stage-level PASS messages before subsequent assertions. Those messages are **not** terminal success receipts. The CI process exit and source commit constitute the result.

## Mathematical scope: what the tests actually cover

| Domain | Verified finite witness | Not justified by that witness alone |
| --- | --- | --- |
| Golden and Prime/String arithmetic | Exact golden pairs, Fibonacci/tuned differences, ordered noncommutative strings | All arbitrary recursive String domains or compiler performance |
| 120-element 2I / 600-cell | Unit norm, 14,400 Hamilton products, group orders, shells, nearest-neighbor and orthogonality structure | Carrier's unique selection from physical first principles |
| 24-cell incidence and shadow | 5 conjugate H24 subgroups, 25 cells, 5×5 incidence grid, 60 projective addresses, 216/49 original/shadow census | Hardware-specific lossless store or a forced physical clock |
| Arbiter and index transport | R29a exact construction, triangle and 720 edge-link transport, proper vs index product distinction | The full measurement/force field interpretation of the index holonomy |
| Selected C(q)=a q b clocks and shadow | 15-step antipode, 30-step return, rational 8-lane and bivector/plane exact calculations | Identity with the author's separate native four-clock equatorial holonomy |
| Abstract String-holonomy / incidence proofs | Finite witnesses and exact algebraic maps within typed models | Unique physical observables, Born probability correspondence, electromagnetism or gravity |
| Simulated registration/memory | Finite-route and comparator witnesses | ASIC/FPGA measured throughput, energy, RTL equivalence or arbitrary fault-tolerant memory |

## Seven-book and bridge completeness

These numbers count current chapter *files*, not independently proved theorems or complete coverage:

| Book | Chapters |
| --- | ---: |
| 1 Mathematics | 24 |
| 2 Information lattice | 24 |
| 3 Forces and fields | 2 |
| 4 Quantum structure | **0** |
| 5 Atomic and material physics | **0** |
| 6 General physics | **0** |
| 7 Relativity and astrophysics | **0** |

Bridges 1 through 6 have chapter counts **23, 2, 0, 0, 0, 0** respectively. Empty chapters are *absent here*, not necessarily absent from historical repositories or prior research. Until integrated with complete definitions, proof ladders, tests and verified source lineage, these volumes **must not be declared complete or globally verified**.

In particular, the native Hilbert/Born work exists in the separate historical icosian-lattice/physics research but is **not yet implemented as a complete, independently tested Book IV chapter** of this clean seven-book directory. Importing it is a separate proof task, not a consequence of 2I closure or of these group tests.

## Remaining verification obligations — explicit, not concealed

1. **Source-to-theorem mapping:** tie individual claims in each of 24+24+2 recovered chapters and the 25 bridge chapters to exact proof IDs and an independently executed test or complete deductive argument. A running verifier does not automatically cover all prose in a long chapter.
2. **Native clock identification:** derive a typed correspondence between tested two-sided `C(q)=a q b` candidates and the user's **four distinct H30 equatorial circulations**, including inverse, orthogonal-shadow and lagged transport. No identification by matching period alone.
3. **Quantum and Born:** reconstruct the exact native Hilbert-space objects, invariant inner product, amplitude representation, overlap measure, and extra assumptions (if any) identifying squared overlap with observable probabilities. Test separately from carrier-group closure.
4. **Field equations:** rebuild F1–F19 and R1–R40 with explicit typed objects, exact derivation, counterexamples and evidence for every physical mapping. Do not reintroduce mass-energy equivalence or unproved normalizations.
5. **Atomic / general / astrophysical books and Bridges 3–6:** these require substantive source reconstruction and their own reproducible acceptance gates.
6. **Silicon/physics implementation:** separate GitHub repositories and simulations must be pinned to source SHAs with actual RTL synthesis and timing evidence. These were **not** run as part of this mathematics-repository audit.

### Decision

**The clean repository is runnable, source provenance is intact, finite icosian arithmetic is reproduced, and author-index structural checks pass. The seven-book mathematical-and-physical corpus as a whole is not yet independently verified.**

Treat this as a measured checkpoint, not a blanket certification. Keep unsupported physical claims explicitly open until demonstrated.
