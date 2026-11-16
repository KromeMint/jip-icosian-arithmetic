# The RTL clock's intrinsic two-plane decomposition and golden quartic

**Audit 2026-11-11 | Proven: exact matrix/finite algebra over golden quaternion coefficients.**

## Provenance and scope

Primary machine definition: `KromeMint/prime-framework/Compute Model/Architecture/Emulation/rtl/golden_tick.sv`. Audit witness: `verification/clock_invariant_planes_exact.py`. Companion: `corpus/audits/CLOCK_BIVECTOR_5_3_15_30_EXACT_2026-11-11.md` and the historical PrimeFramework_Foundation description of 84° and 156° invariant-plane rotations. This note derives those two angles from the actual stored generator values and the quaternion algebra, *not* by fitting an eigenspectrum.

The gate is an exact identity in the native algebra; there is no empirical assertion about how a physical field couples to the two planes.

## Generator values

With `phi²=phi+1`, the literal RTL pair coefficients and dyadic exponents give

\[
a=g_5=\tfrac12(-\varphi,-1,1-\varphi,0),\quad
b=g_6=\tfrac12(1,-\varphi,0,1-\varphi),
\qquad C=L_aR_b.
\]

The generators are unit quaternions, with scalar components `Re(a)=-phi/2` and `Re(b)=1/2`. Their vector parts have intrinsic squared lengths

\[
\bigl\|2\operatorname{Im}(a)\bigr\|^2=1+(1-\varphi)^2=3-\varphi,
\quad
\bigl\|2\operatorname{Im}(b)\bigr\|^2=\varphi^2+(1-\varphi)^2=3.
\]

These scalars follow from the stored golden coefficients and are not parameters chosen to match a desired physical result.

## Two fixed native skew maps

Define unscaled quaternion operators

\[
B_L=L_{-i+(1-\varphi)j},\qquad
B_R=R_{-\varphi i+(1-\varphi)k}.
\]

These are anti-symmetric real 4×4 operators, commute with one another and with the tick `C`, and satisfy

\[
B_L^2=-(3-\varphi)I,\quad B_R^2=-3I.
\]

Define the **derived, dimensionless involution**

\[
\boxed{F=\frac{B_LB_R}{\sqrt{3(3-\varphi)}}}.
\]

Its denominator is precisely the product of the two intrinsic vector magnitudes. It is not an externally injected normalization scalar. Since `B_L` and `B_R` commute and are skew-adjoint, `F` is symmetric, `F²=I`, `tr(F)=0`, and `[F,C]=0`.

Consequently

\[
\boxed{P_\pm=\frac{I\pm F}{2}}
\]

are **canonical, orthogonal, mutually complementary rank-two projectors**, fixed by the actual RTL clock. The projectors are canonical relative to the identified generator axes and the fixed quaternion orientations; they do not privilege an independently selected geometric basis.

## Exact rotation traces and eigenangles

Direct symbolic multiplication gives the induced trace of `C` on the two planes:

\[
\operatorname{tr}(CP_\pm)
=-\frac{\varphi}{2}\pm\frac{\sqrt{3(3-\varphi)}}{2}.
\]

Each plane supports a proper rotation, so its trace equals `2 cos(theta)`. The two positive principal angles are

\[
\boxed{\theta_+=\frac{7\pi}{15}=84^\circ,\quad
\theta_-=\frac{13\pi}{15}=156^\circ}.
\]

One direct proof requires no diagonalization: the unit-quaternion arguments are `4π/5` and `π/3`. Their sums/differences yield `7π/15` and `17π/15`; the latter has the same principal rotation-angle magnitude as `13π/15` in the real plane. An independent exact identity check equates each cosine with the golden-radical trace above.

The characteristic polynomial of the complete real 4D tick is

\[
\boxed{\chi_C(x)=x^4+\varphi x^3+\varphi x^2+\varphi x+1}.
\]

This polynomial follows exactly from `det(xI-C)` using the literal generator coefficients. The two invariant-plane characteristic quadratics multiply to it. The matrix satisfies `C^15=-I`, `C^30=I`.

## Why this refines the earlier 5+3 result

The prior audit proves that the tick acts separately on two three-dimensional bivector sectors with periods five and three, with their combined observable period fifteen. The present audit finds the **two invariant real planes in the four-dimensional state itself**: they rotate by 84° and 156°, and retain the full double-cover period thirty.

Thus:

| Native mathematical object | Clock response |
|---|---|
| Left self-dual quaternion-bivector triple | Order 5 |
| Right anti-self-dual quaternion-bivector triple | Order 3 |
| Complete six-dimensional bivector action | Order 15 |
| Two real invariant planes in quaternion state | Angles 84° and 156° |
| Full signed quaternion state | Order 30 |

This is **not** a claim that the two planes are the project's two plates or orthogonal-shadow carriers, nor that the six bivectors *are* its six orientation families. Those identifications must be grounded in the corresponding source definitions before evaluation.

## Exact arithmetic representability

The generator and quartic coefficients lie in `Q(phi)`. The normalized projector formula naturally introduces `sqrt(3(3-phi))`. This is **not an imported physical constant**; it is the magnitude of the existing quaternion operators. Distinguish an exact algebraic identity in the resulting real extension field from a claim that a finite dyadic golden-pair register can encode those projectors without extra representation. The native clock itself needs no such extension.

**Status:** symbolic matrix identities independently checked in an isolated Python/SymPy calculation and encoded as a committed verification witness. This note does not represent the witness as executed by a GitHub Actions worker or on FPGA.
