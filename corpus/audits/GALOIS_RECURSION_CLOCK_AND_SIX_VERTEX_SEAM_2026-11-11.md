# Cold clock-recursion test: finite native return, infinite ambient composition, and six seam-safe core vertices

**2026-11-11 | Exact-arithmetic audit.** This document tests a proposed recursive clock; it does not promote an untyped ambient transform to an IAM carrier clock.

## Source provenance

- Literal clock constants: `KromeMint/prime-framework/Compute Model/Architecture/Emulation/rtl/golden_tick.sv`.
- Existing native 600-cell and Galois shadow: `corpus/BOOK_III_ICOSIAN_GEOMETRY.md`, `corpus/research/NATIVE_600_CELL_COMPLETE_OPERATOR_TOOLBOX_2026-11-11.md`.
- Companion exact polynomial proofs: `corpus/audits/GALOIS_SHADOW_CLOCK_CYCLOTOMIC30_2026-11-11.md`.
- Executable independent stdlib exact-golden-pair witness: `verification/galois_alternating_clock_seam_exact.py`.
- No external physical constants, normalization of measured data, fitted periods, or numerical eigenvalue oracle.

## Definitions and exact arithmetic

The field is `K=Q(phi)`, `phi²=phi+1`, with automorphism `sigma(phi)=1-phi` and `sigma²=I`.

The literal unit-quaternion clock `C=L_g5 R_g6` acts on `K^4` and satisfies `C^15=-I`, `C^30=I`. Its coefficientwise Galois conjugate `Cs=sigma(C)` also satisfies `Cs^15=-I`, `Cs^30=I`. The matrices do not commute.

## Experiment A: use the SAME original clock matrix before every seam conversion

Define the semilinear map on the *ambient* golden quaternion space, `S(q)=sigma(Cq)`. Then
\[
S^2(q)=C^\sigma C q=Tq,\qquad T=C^\sigma C.
\]
Compute `T` from the RTL coefficients using rational golden-pair multiplication and determine its characteristic polynomial by exact matrix traces:

\[
\boxed{\chi_T(x)=x^4+\frac34x^3+\frac12x^2+\frac34x+1.}
\]

Its exact trace is `-3/4`, and `C C^\sigma != C^\sigma C`. The two factors each have order 30; nevertheless **T has infinite order**. Proof: if a complex matrix has finite order, its eigenvalues are roots of unity, hence algebraic integers, and its trace is an algebraic integer. A rational algebraic integer must be an ordinary integer. But `tr(T)=-3/4`. Contradiction. This proof applies globally, not merely over a finite tested range.

The two real rotation angles of `T` satisfy
\[
2\cos(\theta_\pm)=\frac{-3\pm\sqrt{105}}{8}
\]
(or equivalently `cos(theta)=(-3±sqrt105)/16`). These radicals follow from the exact characteristic polynomial.

**Critical domain condition:** `S` acts on the **ambient** `K^4`; reusing the original `C` on the shadow sheet does NOT generally preserve the shadow 120-vertex carrier. For example, `Re(T(1))=(phi-1)/4`, not one of the nine scalar values allowed on either native carrier. Thus this result is a genuine infinite-order quaternion transformation, **not yet a valid carrier permutation** or discovered physical IAM clock.

## Experiment B: transport typed states with the native rule on EACH sheet

Let `V=2I`, `W=sigma(V)`. Let the carrier-specific clocks be `C_V=C` on `V` and `C_W=C^\sigma` on `W`. Their native seam intertwining identity is
\[
\sigma(C_Vv)=C_W\,\sigma(v).
\]
Tagging states by sheet, define one step
\[
F(v,V)=(\sigma(C_Vv),W),\qquad
F(w,W)=(\sigma(C_Ww),V).
\]
Then on `V`,
\[
F^2(v,V)=(C_V^2 v,V),
\]
and similarly `F²(w,W)=(C_W²w,W)`. Hence `F^{15}` exchanges sheets and applies the antipodal sign; `F^{30}=I` on the tagged union. The same 30-step clock survives. There is no new period induced merely by switching to the **correct** shadow clock.

## Experiment C: the 24 shared-core vertices do not automatically erase sheet labels

The original and shadow carriers share the 24 Hurwitz-unit coordinates
\[
K=V\cap W=
\{\pm1,\pm i,\pm j,\pm k\}
\cup
\left\{\tfrac12(\pm1\pm i\pm j\pm k)\right\}.
\]

Because each of these coordinates is rational, `sigma(q)=q` on `K`. In a **216-vertex untagged identification**, the two sheet-specific next-state rules agree at a core coordinate only when
\[
C(q)=C^\sigma(q).
\]
Exactly **6 of the 24** shared core vertices satisfy the equality; the other **18** have distinct destinations.

The six are
\[
\boxed{
\pm j,\quad
\tfrac12(a-ai+bj+ak)\quad(a,b\in\{-1,1\}).
}
\]
They form the intersection of the 24 Hurwitz vertices with the kernel plane of `C-C^\sigma`, characterized by
\[
q_1=-q_0,\qquad q_3=q_0,
\]
with `q_2` free under the carrier constraints. All six agreed destinations also belong to `K`. **This set of six need not be invariant as a set under the next clock step:** safe input and safe output are different conditions; do not invent a six-period orbit from its cardinality.

### The six agreements are one native H6 coset — exact independent closure

Let `h=(1+i+j+k)/2` in the Hurwitz 24-cell. Exact multiplication yields `h³=-1` and `h⁶=1`, so `H6=<h>` is a cyclic order-six subgroup. Multiplying the six elements by `-j` on the left gives exactly the six previously enumerated agreement coordinates:

\[
\boxed{K\cap\ker(C-C^\sigma)=(-j)\,\langle(1+i+j+k)/2\rangle.}
\]

The verification constructs the coset from quaternion multiplication independently of the linear kernel test and compares it as an unordered set, with **6/6 exact equality**.

Thus the 24 Hurwitz points partition into four right cosets of this particular `H6`, and precisely one is the original/shadow clock-agreement set. This is not yet proof that this particular `H6` is identical to the author's *named* right-service fiber; that requires the exact generator and orientation labels from the hardware clock-family corpus. Nor does an H6-coset label make the six-agreement set itself an invariant six-step orbit under `C`. An additional exact test found that their six common destinations are distributed **2+2+2** across three other/right H6 cosets (with zero in the fourth); the six-image set is therefore **not itself a right H6 coset**.

The remaining 18 shared positions have a real **branch distinction** for these two particular clock rules. A single-valued clock map on the untagged 216-vertex gluing requires an actual seam transport or branch-resolution prescription. Recording sheet/orientation context is one mathematically valid approach, but it must not be silently assumed to be the user's existing 216-node silicon rule. The present result is a constraint to compare with the actual hardware seam description.

## Audit verdict

- **Exact theorem:** `sigma²=I`; native clock period 30; correct typed original/shadow recursion also period 30.
- **Exact theorem:** if the same original clock acts on both embeddings in the ambient quaternion space, the two-step operator has infinite order by the rational nonintegral trace witness.
- **Exact finite calculation:** at the shared 24 Hurwitz coordinates, exactly six native clock-action branches agree and eighteen disagree.
- **Not established:** a new closed finite IAM clock; a physical long-period clock from the infinite ambient transformation; identification of these six vertices as one of the user's H6 service fibers; equivalence of this typed toy construction to current 216-node hardware clock scheduling.

**Research significance:** mere geometric return to a mirrored copy is not the same as dynamical return. The exact seam/clock commutator and its typed domain determine whether recursion closes, branches, or develops infinite-order ambient motion.