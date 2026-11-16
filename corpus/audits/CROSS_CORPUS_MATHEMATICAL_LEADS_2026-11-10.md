# Cross-corpus mathematical opportunities — 2026-11-10

**Purpose:** isolate mathematical developments worth independently testing against the existing IAM books and field equations. This is an authored IAM worklist, not a copied source or endorsement of another manuscript. A contemporary, independently developed proof spine was consulted; no contributor identities or repository identifiers are included here. Reproduction in IAM requires original derivations and independent checks.

## Independently re-derived and admitted

**X-01 — Golden directed-edge continuation.** `T(u,s)=(s,φs-u)` preserves the 600-cell's 1,440 directed edges, with 144 decagons and exact `T⁵=-I`, `T¹⁰=I`. The full algebraic development and 1,440-edge exact audit are now in `BOOK_III_A_GOLDEN_EDGE_CONTINUATION.md` and `verification/foundation_exact.py`. The carrier phase polynomial `E²−φE+1` is different from the Fibonacci growth polynomial `E²−E−1` in Book II.

## Genuinely useful additional mathematical directions not yet in authoritative IAM books

**X-02 — Face-incidence (curl) operator.** On the 600-cell, assign an oriented variable to each of the 720 edges and define a face-boundary/curl map `S_F: C¹→C²` on 1,200 triangles. The source spine reports the matrix `M=S_Fᵀ S_F` has 119 gradient/gauge zero modes, rank 601, lowest nonzero eigenvalue `5−2√5` with multiplicity six, and a higher eigenvalue family splitting at a formerly merged 70-dimensional block into 30+40. This could be a substantial native field/operator foundation. **To do:** independently construct `S_F`, prove `ker S_F=im d₀` using the carrier's simplicial topology, reproduce the spectrum, and examine its relationship to the historical F10/F11 curvature operators. No physical field identification is assumed.

**X-03 — Representation-theoretic seven-degree threshold.** A separate source computation finds the defining spinor representation `2` first occurs inside `Symⁿ(2′)` at `n=7`, not n≤6, with a later occurrence at n=13. This is distinct from the historical R25 neighbor-character decomposition `1⊕3⊕3′⊕5`. **To do:** reproduce character sums with exact golden arithmetic; only then consider relationships to icosian polynomial string degrees, mode kernels, or later field equations.

**X-04 — Discrete gauge continuity and Wilson-loop dynamics.** A coupled edge-phase and spinor-history action was explored on the same 600-cell incidence complex. It supplies candidate fully specified gauge transformations, face fluxes, an explicit covariant history difference, and continuity/Gauss calculations. These are potential mathematical operators for comparing with F2/F3 and F11, **not yet the missing derivation of IAM's native F11 response law**. Note especially the separation of full quaternion transport and imaginary Clifford transport, a distinction already central to our R11/R12 reconstruction.

**X-05 — Nested carrier layer recurrence.** A reported transverse-mode energy model leads to the exact stationarity recurrence `f_{n+1}+f_{n−1}=(2+μλ/μ_r)f_n`, hence `cosh γ=1+μλ/(2μ_r)`. In particular, for `λ=5−2√5` and `q=φ`, specified target exponents 2 and 3 correspond to definite, exactly expressible ratio choices. This is a useful comparator for golden-string difference operators. **Caution:** the layer coupling and scale rule are additional assumptions; they are not forced by the 600-cell vertex set alone.

**X-06 — Ambient subdivision census.** The simplicial subdivision vertex count is
```
V_n = 120 + 720(n−1) + 1200·C(n−1,2) + 600·C(n−1,3),
```
with leading behavior `100n³`. It derives by counting strictly positive barycentric coordinate tuples in each simplex dimension. The resulting three-dimensional subdivision exponent is not automatically identical to the separate intrinsic graph-volume/counting exponent of two found elsewhere.

**X-07 — Spectral mode/physics benchmark.** Recent gauge-ring, Zeeman/magnetic moment and hyperfine comparisons use explicit further modeling and external experimental values. They may be useful **later** for physical consistency comparisons. Do not import their textbook formulas, tuned parameters or approximated scaling as premises for the foundational String Mathematics, the carrier, or IAM field equations. A compiled reproduction ledger is not the same as an independent proof of each model claim.

## Reproducibility cautions from the comparative material

- Some computational scripts were reported to differ or fail to export cleanly; their results need fresh reproduction from source.
- Several cited historical formal theorems were not compared statement-by-statement against the full prose claims.
- Numerical eigenvalue approximations are not substitutes for exact polynomial derivations.
- A parameter selected to reproduce an exponent is not automatically an independently predicted coupling.
- The source explicitly distinguishes an instrument's charge-current gauge coupling from a still-absent native spin-magnetization coupling.
- The existence of similarities in `2I`, spinor representation theory and spectral geometry does not imply the two research models have identical field equations.

## Integration order

1. Complete exact edge continuation and its relationships to ordered quaternion strings (X-01).
2. Independent face-incidence and representation theory (X-02/X-03).
3. Compare the resulting canonical operators with F1–F19, especially F6/F10/F11/F12.
4. Only then consider a native action or phase dynamical law; keep later measurements and calibration as independent tests.

**Status:** X-01 independently recovered. X-02–X-07 are audit leads, not incorporated proofs.
