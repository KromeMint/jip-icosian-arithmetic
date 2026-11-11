# Exact two-sided clock on the six native quaternion bivectors

**Audit date:** 2026-11-11. **Grade:** exact mathematical theorem about the specified implemented RTL clock; no claim of an additional physical field or an identification with an unspecified orientation schedule.

## Primary source and reconstruction provenance

* Native clock: `KromeMint/prime-framework/Compute Model/Architecture/Emulation/rtl/golden_tick.sv` defines `C(q)=g5 q g6`, using eight signed golden numerator lanes and `s=1` for each generator.
* Historical algebra: the V7 Proof Ladder (rungs R3, R4, R11, R22), especially its left/right `SO(4)` pair, the three imaginary quaternion Clifford operators, and unit-quaternion inner product.
* Previously recorded exact construction: `corpus/audits/R4_BILINEAR_INVARIANTS_RECONCILIATION_2026-11-11.md`.
* Independent test: `verification/clock_bivector_5_3_exact.py` (SymPy, symbolic exact `Q(sqrt(5))`). The mathematical computations were also performed independently in the analysis environment before committing the test.

The RTL generators decoded from the numerator pairs are

\[
g_5=\tfrac12(-\varphi,-1,1-\varphi,0),\qquad
g_6=\tfrac12(1,-\varphi,0,1-\varphi).
\]

Both have quaternion norm 1 and orders 5 and 6 respectively. On the four-component state `H`, the matrix `C=L_{g5}R_{g6}` satisfies exactly `C^{15}=-I`, `C^{30}=I`.

## Algebraic object: the six native alternating forms

Equip `H\cong R^4` with `g(a,b)=Re(conj(a)b)`. There are two quaternionic triples of skew-adjoint, orthogonal maps:

\[
K_\alpha=L_\alpha,\qquad J_\alpha=R_\alpha,
\quad \alpha\in\{i,j,k\}.
\]

Each triple squares to `-I` and satisfies the imaginary quaternion anticommutators; every `K` commutes with every `J`. The six matrices form a basis of `so(4)`, hence are linearly independent over the reals. With the orientation `(1,i,j,k)` and the standard Hodge star on bivectors:

\[
* K_\alpha=+K_\alpha,\qquad *J_\alpha=-J_\alpha.
\]

These identify the *self-dual* and *anti-self-dual* three-dimensional sectors (orientation conventions may interchange their labels, but not their existence). This is the intrinsic `so(4)=su(2)_L\oplus su(2)_R` decomposition, not a new postulated field.

## How the implemented clock acts

Conjugation on skew forms by `C` preserves their Frobenius inner product and commutes with Hodge star. Because left and right quaternion multiplications commute:

\[
C^{\mathsf T}K_\alpha C=L_{g5}^{\mathsf T}K_\alpha L_{g5},
\qquad
C^{\mathsf T}J_\alpha C=R_{g6}^{\mathsf T}J_\alpha R_{g6}.
\]

Thus the six-dimensional clock action is block diagonal: one `3×3` exact golden rotation on `K`, one on `J`. In the ordered bases `(i,j,k)`, let `S` be the left-triple matrix and `D` the right-triple matrix. Exact symbolic evaluation yields

\[
S=\begin{pmatrix}
 \varphi/2&(\varphi-1)/2&-1/2\\
 (\varphi-1)/2&1/2&\varphi/2\\
 1/2&-\varphi/2&- (\varphi-1)/2
\end{pmatrix},
\qquad
D=\begin{pmatrix}
 \varphi/2&(\varphi-1)/2&1/2\\
 (1-\varphi)/2&-1/2&\varphi/2\\
 1/2&-\varphi/2&(1-\varphi)/2
\end{pmatrix}.
\]

The six exact checks are:

\[
S^{\mathsf T}S=D^{\mathsf T}D=I,\quad
\det S=\det D=1,\quad
S^5=D^3=I,\quad S\ne I,\ D\ne I.
\]

\[
\operatorname{tr}S=\varphi,\qquad \operatorname{tr}D=0.
\]

The characteristic polynomials are `(X-1)(X²+(1-\varphi)X+1)` for `S`, and `(X-1)(X²+X+1)` for `D`. Thus the left triple has exact order five, and the right triple exact order three. Their direct sum has order 15, whereas the signed four-component quaternion state requires order 30.

\[
\boxed{\text{left bivectors: }5\quad\text{right bivectors: }3
\quad\text{all bivectors: }15\quad\text{signed quaternions: }30.}
\]

The antipodal sign at tick fifteen is invisible under conjugation on two-forms. This provides a rigorous representation-theoretic distinction between a full signed clock and its derived bilinear observables.

## Boundary of the claim

This **does not** equate six bivector basis directions with six spatial orientation families, nor claim these are four h30 holonomies, a physical Dirac field, or observed particles. It identifies an *intrinsic mathematical six-dimensional operator bundle* and computes exactly how the already-implemented clock acts upon it. Any proposed identification with the user's larger clock-family schedule must be checked by matching its actual generator, vertex numbering, and action.

The orientation choice, `i,j,k` ordering, and whether forms are represented by `M` or `-M` can alter coordinate signs. Periods, spectra, and dimensions remain invariant. No externally fitted normalization is used.
