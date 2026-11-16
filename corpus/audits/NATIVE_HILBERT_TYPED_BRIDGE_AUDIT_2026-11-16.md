# Exact native mathematical audit — typed edge fields, 2I Hilbert frame, and Born contexts

**Run date:** 2026-11-16.  
**Scope:** reconstruction of previously written native mathematical definitions, verification of exact consequences, and explicit counterexamples to over-strong inferences. Physical measurement, energy, and time laws are not imported as assumptions.  
**Review source revisions:** historical `R4_BILINEAR_INVARIANTS_RECONCILIATION` Git blob `43446a088ba9f5a4f310d37fda203ccf9709af77`; edge-field chapter Git blob `02f2cae6cb6be4e25acc9ec4b21414b188b4d4d5`; September Hilbert/Born source Git blob `7a3f63f543d46f16cbad640230296603bae47fe5`; November non-injection/Born correspondence source Git blob `3c806c3fa558e8b4ea92cf2ae841ad550cd52660`.

## Runtime proof evidence, NOT printed-document PASS assertions

- [CI 43866578596](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43866578596): independently executed exact `verify_typed_bridge_exact.py` with PASS for all positive gates and required negative controls.
- [CI 43866940414](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43866940414): exact `verify_hilbert_frame_exact.py` run; all 14,400 two-sided-unitary metric comparisons and native tight-frame conditions passed.
- [CI 43867189484](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43867189484): exact `verify_hilbert_contexts_exact.py` run; 60 ray / 75 orthogonal tetrad enumeration, 9,000 Parseval checks and positive nonquadratic counterexample passed.
- [CI 43867671599](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43867671599): the strengthened `-3` eigenvalue uniqueness gate succeeded with modular rank 104 and the exact 16-dimensional projector subspace.

Every link is an actual GitHub Actions workflow execution; the stated conclusions were inspected from the execution records, not inferred from source comments. A successful CI run verifies the exact finite/linear algebra implemented there, not every proposition elsewhere in the source chapter.

## Audited claim ledger

| ID | Claim under test | Verified domain / exact positive gate | Deliberate failure control or scope limit |
| --- | --- | --- | --- |
| IAM-A-R4 | Left-invariant real-bilinear forms on `H` | Real dimension 4: one symmetric metric + three alternating forms; unique normalized symmetric metric | Claim of *unique general* invariant bilinear form is false |
| IAM-A-PH2 | Injected covariant Fibonacci String | 6-step noncommuting Q8 transport, arbitrary source residual and gauge changes, exact Green reconstruction | Reversing `U_(n+1)U_n` or deleting nonzero `r_n` fails |
| IAM-A-PH5 | Native 25-cell `B` incidence | All five H24 conjugate subgroups; 25 supports; 100 empty + 200 six-vertex intersections; `Q²=30Q+90J` | Incidence matrix is not a universal inverse for 120 vertex registers |
| IAM-A-PH6 | Exact vertex and edge projector sector | `A b=3(1-b)` for each 24-cell, rank-16 `Π=(Q-J)/30`, 4/5 restricted response; rank`_F101(A+3I)=104` proves no other rational `-3` eigendirections | Does not equate `A/12` with a physical clock or prove a routed hardware cost |
| IAM-A-PH9 | Flat connections and 23 interface freedoms | Globally pure-frame path products telescope to `1`; independent based interface inputs `i,j` have commutator `-1` | Nontrivial seam holonomy is possible but not forced by bare shared vertices |
| IAM-A-H2 | Native 120×4 frame geometry | `FF^T=30I_4`, `rank F=4`, `G²=30G`, coherent `P=G/30`, 116-dimensional null space | Raw `G` is NOT positive definite on all 120 independent regular-basis directions |
| IAM-A-H3 | Unitary two-sided carrier permutations | All 120 labels permuted and 14,400 real metric comparisons preserved; coherent sector invariant | Candidate `aqb` period is not identity with four native H30 clock maps |
| IAM-A-H4 | Native geometric squared overlap | Exact nine real overlaps → five squared values; rank-one geometric orthogonal projection yields `(u·v)²` | Physical relative-frequency identification is not an algebraic consequence |
| IAM-A-H5 | Native finite orthogonal contexts | Exactly 60 rays, 75 tetrads, `rank_Q A=42`, 18-dimensional affine frame solutions, 10-dimensional quadratic span | 75 contexts alone admit strictly positive, normalized, provably nonquadratic frame functions |

### Explicit nonquadratic witness

The exact source `verification/verify_hilbert_contexts_exact.py` constructs the 60-entry rational measure by canonical ray ordering, rational nullspace basis selection, and a deterministic small positive perturbation of `1/4`. The successful run produces:

```text
epsilon                 1/20
minimum value           7/40
maximum value           13/40
tetrad sums              75/75 = 1
strict positivity        60/60
quadratic feature rank  10
augmented rank           11   (therefore not a quadratic form)
SHA-256 of 60 fractions  725e8135adbd995e8014be99550d78e81d8024ca6cd7719df996b8f9ce9e15ea
```

This is NOT a refutation of the native quadratic overlap. It is an exact discriminator: the square is geometrically obtained from **rank-one orthogonal projection**, but finite-context normalization and positivity alone do not rule out every other frame function. The September historical source itself records this non-uniqueness numerically; the rebuilt result gives a deterministic exact-rational witness.

## One important reconstruction completed: the 120→4 mapping is explicit

Set `F e_g=q_g`, where `e_g` is the regular 120-state label and `q_g` is the native unit quaternion. The 120×120 regular representation is a Hilbert space under its counting-measure inner product; it **does not** have the geometric nine-value overlap between distinct `e_g`. The image of `W=F^T/sqrt(30)` is a canonical four-dimensional coherent subspace, carrying the native nine-value overlap. The remaining 116 dimensions form the orthogonal kernel sector.

This gives an exact way to retain both views and test their relationship; it prevents a false equation between independent delta states and nonorthogonal geometric carrier vectors. A two-sided Hamilton carrier permutation `P_C` satisfies `F P_C=C F`, and hence preserves the decomposition. Complexification gives honest finite Hilbert spaces; linear superpositions need NOT remain in the finite carrier group.

## Remaining Hailo review gates (not certified)

1. Inspect both independently derived implementations (native-frame and typed-field) and recompute each exact count without using their helper functions.
2. Check the object types at the source→target bridge: `R^120` regular labels, `R^4` quaternion carrier fiber, `C^120` complex amplitudes, 720 edge cochains, and the native physical field `rho_hat_e` are **not interchangeable**.
3. Re-derive the four genuine native H30 clock maps instead of substituting a convenient two-sided group action. Test lag, inverse, handedness and original/shadow tags independently.
4. Reconstruct the native specific F1–F19 and R1–R40 physics maps, including `curv_e`, coupling and source-response, without back-solving from empirical targets.
5. Source-check the historical Born discovery, abstract-route assumptions and native probability correspondence separately; no finite-context uniqueness claim may be adopted as a theorem.
6. Regenerate device test receipts from the actual RTL/hardware branch before assigning any physical compute-cost or interference conclusion.

## Current verdict

**Native Golden/String, 2I, H24 projector, covariant noncommuting transport, and a precise 120-to-4 Hilbert representation interface are now reproduced with new exact tests and negative controls.** They are not a substitute for field-specific dynamics or the observed Born correspondence. Keep all three levels—algebraic theorem, executable witness, physical identification—separate in subsequent books and bridges.
