# R4 precision audit: the complete native left-invariant bilinear space

**2026-11-11 · independent algebraic review · addendum, not an amendment to the historical source**

## Provenance and source

Original source: `KromeMint/prime-framework/_sidecars/The Seven Books/The Work/Old Data For Reference/CurrentNewTheoryV_7(Dynamo)/C-PrimeFramework_ProofLadder.docx.md`, rung **R4 — Inner product** (derived sidecar of the primary DOCX).

R4's **statement** calls `Re(conj(a)b)` the unique *left-invariant real bilinear form*, whereas its **derivation** correctly says the only invariant **symmetric** bilinear form, up to scale. The latter is the intended and valid claim. This note records an algebraic refinement; it does **not** suggest the native Euclidean inner product is invalid or imported.

## Exact proof

Let `H` be real quaternions, `g(a,b)=Re(conj(a)b)`, and `L_u(q)=uq` for each unit quaternion `u`. Let `B` be an arbitrary real-bilinear form satisfying `B(ua,ub)=B(a,b)` for all `u` in `2I` (or in all unit quaternions).

Because `g` is nondegenerate, there is a unique real-linear operator `T` such that `B(a,b)=g(a,Tb)`. Left invariance implies `T L_u=L_u T` for all `u in 2I`. Since `i,j in 2I` (among the 24 Hurwitz units) and they generate left multiplication by all quaternion basis elements, `T` commutes with `L_i` and `L_j`, hence with every left multiplication `L_q`. Put `h=T(1)`. Then `T(q)=T(L_q1)=L_qT(1)=qh`. Thus `T=R_h` and

```
B_h(a,b)=Re(conj(a) b h),  h in H.
```

Conversely, each `B_h` is left-invariant by `conj(ua)(ub)=conj(a)b`. The map `h -> B_h` is injective by nondegeneracy of `g`, so the invariant bilinear space has **real dimension four**.

For real `h`, `B_h` is symmetric. For imaginary `h`, `B_h` is alternating because right-multiplication by an imaginary quaternion is skew-adjoint relative to `g`. Conversely the symmetric/antisymmetric decomposition of `R_h` forces the imaginary/real part, respectively, to vanish. Therefore

```
Inv Bilin(H,2I_left) = R·g ⊕ span_R{omega_i,omega_j,omega_k}
dim symmetric = 1
dim alternating = 3
omega_l(a,b) = Re(conj(a)b l)
```

Positive-definite symmetric inner products invariant under left multiplication are exactly `c g`, `c>0`. Fixing the native unit-quaternion convention `g(1,1)=1` selects `c=1`. This establishes the R4 intended uniqueness **without** assigning a preferred physical unit.

## Importance and limits

The three alternating forms are native to the quaternion observer algebra. This provides a mathematically forced triple of nondegenerate skew forms, each compatible with the same Euclidean metric. They are a possible *mathematical resource* for checking the project's ternary-axis and orientation structures; this note does **not** identify them with any specific hardware clock, field, observer role, or measured physical quantity.

Correct minimal wording for R4's statement: “The unique positive-definite **symmetric** left-invariant real bilinear form, normalized by `g(1,1)=1`, is `g(a,b)=Re(conj(a)b)`.”

**Status:** exact algebraic proof. No empirical observations, interpolated constants, or numerical tolerance needed. Historical primary proof and original companion files remain unchanged.
