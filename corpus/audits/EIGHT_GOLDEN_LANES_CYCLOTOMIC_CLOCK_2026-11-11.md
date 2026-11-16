# Eight golden coefficient lanes and the native order-eight rational clock

**2026-11-11 independent exact arithmetic audit.** Source generator coefficients are *verbatim* from `KromeMint/prime-framework/Compute Model/Architecture/Emulation/rtl/golden_tick.sv`; companion mathematical proof `corpus/audits/CLOCK_STRING_RECURRENCE_AND_GALOIS_PAIR_2026-11-11.md`.

## Arithmetic representation, not a new geometric axiom

The quaternion state is `q=(z0,z1,z2,z3)`, each `zk=ak+bk*phi` with `phi²=phi+1`. Restricting to the native golden field `K=Q(phi)`, the state space has dimension four over `K`, equivalently dimension eight over `Q`. The eight lanes `(a0,b0,...,a3,b3)` are already used in golden-pair arithmetic. This does not add degrees of freedom or impose a normalization.

The exact implemented clock `C(q)=g5 q g6` acts `K`-linearly. Expanding its coefficients in the basis `1,phi` yields an 8×8 **rational** matrix `T`—in this specific case the matrix entries have denominators at most two. This is not a claim that a raw fixed-width integer lane alone implements every rational matrix coefficient: the machine's scale exponent and dyadic arithmetic are essential representation details.

## Characteristic polynomial, minimal polynomial and recurrence

Direct reconstruction gives

\[
\boxed{\det(xI_8-T)=x^8+x^7-x^5-x^4-x^3+x+1=\Phi_{30}(x).}
\]

The cyclotomic polynomial `Phi30` is irreducible over the rationals. Thus `T` is a cyclic, irreducible rational linear operator on the whole eight-dimensional state space. For **every nonzero** golden-quaternion state, its first eight consecutive clock states form a basis over `Q`.

A deterministic independent witness starting at `q=1` produced

\[
\det[\,v\quad Tv\quad T^2v\quad\cdots\quad T^7v\,]=-1/16\ne0.
\]

The exact integer-coefficient String recurrence is

\[
\boxed{
q_{n+8}+q_{n+7}-q_{n+5}-q_{n+4}-q_{n+3}+q_{n+1}+q_n=0.
}
\]

It is the *minimal* rational-coefficient recurrence for every nonzero Golden initial state under this clock. This is the same mathematical clock whose minimal recurrence has degree four when coefficients are allowed in `Q(phi)`. These two degrees reflect the choice of base field, not different motions.

## Relation to original/shadow splitting

The clock's degree-four characteristic polynomial over `Q(phi)` is

\[
f(x)=x^4+\varphi(x^3+x^2+x)+1.
\]

The Galois conjugate polynomial `f^sigma` obeys `ff^sigma=Phi30`, so passing from four-dimensional golden coefficients to eight-dimensional rational coefficients effectively collects the original and shadow algebraic conjugates into one rational characteristic polynomial.

This is a **field restriction / algebraic norm** statement, not an assertion that the 216-state double-carrier hardware is interchangeable with the eight lanes of one quaternion register.

## Verification and boundaries

* Independent exact SymPy calculation reconstructed `T` from the original RTL quaternion constants, checked the 8×8 characteristic polynomial, `T^15=-I`, `T^30=I`, and the nonzero 8-vector Krylov determinant.
* Reproducible source: `verification/clock_eight_lane_rational_irreducible_exact.py`.
* The result is about the *fixed-clock action on native golden quaternion states*. It does not claim the general String Mathematics Base operation or the full finite FPGA machine is reducible to eight state words, nor that clock history must be stored.
* No physical constants, fitted scales, eigenvalue interpolation or externally imposed basis normalization entered the calculation.

**Proof grade:** exact theorem about the specified linear representation; hardware resource/area/power inference is explicitly outside the result.
