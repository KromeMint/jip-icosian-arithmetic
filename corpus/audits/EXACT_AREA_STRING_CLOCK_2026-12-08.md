# Exact area: Base Strings and native h30 clock
**2026-12-08 · Aaron Stewart / Prime Framework IAM · mathematical audit.**
All rights reserved under the repository's existing terms. No new license is granted.

## Scope
Exact algebraic integration of declared polynomial strings, discrete h30
accumulation, and a specified continuous two-factor clock interpolation.
This is not a claim that arbitrary sampled curves are determined uniquely,
or that a geometric area is yet a physical field.

## A. Base String area operator
Let E be a unit tick and Delta=E-I. For a polynomial f(a+ht) of
degree d, Newton's finite expansion gives
f(a+ht)=sum_{k=0}^d binom(t,k) Delta^k f(a).
Therefore its signed integral over [a,a+h] is
h sum_{k=0}^d w_k Delta^k f(a), where
w_k=int_0^1 binom(t,k) dt. The coefficient generator is
W(z)=z/log(1+z), a formal power series; no infinite series needs evaluation
on a polynomial string. Equating coefficients gives w_0=1 and
w_n=-sum_{k=1}^n (-1)^k w_{n-k}/(k+1).
First coefficients: 1, 1/2, -1/12, 1/24, -19/720, 3/160, -863/60480.
The known degree (or another proved annihilator) is a necessary assumption;
one zero observed difference is not a proof of polynomial termination.

Golden coefficients and rational denominators remain exact in Q(phi).
Conjugation commutes with this formula as an oriented integral. Scaling
both coordinates by a positive lambda=phi^ell scales area by lambda^2.

## B. Discrete h30 inverse
Use the pre-existing clock polynomial
f(E)=E^4+phi(E^3+E^2+E)+1=0 from the 2026-11-11 audit.
Since f(1)=phi^4, division of f(E)-f(1) by E-1 yields
Delta^-1 = -phi^-4 [E^3+phi^2 E^2+phi^3 E+phi^4-1].
Here phi^-4=5-3phi is a golden unit. This identity acts on the h30
clock module, which has no eigenvalue 1; it is not a universal inverse on
constant strings. The primitive yields exact discrete sums by endpoint
difference, not continuous integrals by itself.

## C. Continuous interpolation (explicit branch)
The committed C(q)=g5 q g6 has
g5=(-phi,-1,1-phi,0)/2 and g6=(1,-phi,0,1-phi)/2.
Let J=L_U, K=R_V for the normalized imaginary axes U,V of these factors.
J^2=K^2=-I and JK=KJ. The path
q(t)=exp((4pi/5)t U) q(0) exp((pi/3)t V)
is the principal-log interpolation of the separate factors. Its generator
H=pi[(4/5)J+(1/3)K] has inverse (75K-180J)/(119pi).
Thus int_a^b q(t)dt=H^-1(q(b)-q(a)).
Every linear projection against the tick parameter has this exact endpoint
primitive. This is not an integral of y dx unless the horizontal variable
is the tick; projected geometric areas below use a separate bivector.
The two modal angles per tick are 17pi/15 and 7pi/15; the first is aliased
by discrete sampling to -13pi/15. The stated two-factor branch matters.
The conjugate shadow has generator angles 2pi/5 and pi/3, winding 11 and 1,
and inverse (75K-90J)/(11pi), with conjugate axes.

## D. Closed-loop geometric area
For a curve q in four dimensions define its swept area bivector
B = (1/2) int q wedge q' dt. In a coordinate plane (x,y), B_xy is
(1/2) int (x dy-y dx), and on a closed loop int y dx=-B_xy.
This is a winding-weighted signed area, not generally the unsigned union
area of a self-intersecting projection.

For a 30-tick loop, set P_plus=(I-JK)/2 and P_minus=(I+JK)/2.
Then B/pi=17(P_plus q wedge J P_plus q)+7(P_minus q wedge J P_minus q).
The cross-mode terms average to zero; the sample mean is the continuous
mean because the nonconstant bivector frequencies are not multiples of 30
in turns per full loop. The independent exact witness compares:
(1) summed q_n wedge Jq_n and q_n wedge Kq_n over the 30 nodes;
(2) closed modal coefficients;
(3) the polygon/chord version, kept distinct from continuous area.
In the real-i plane the native signature has the form
B/pi=P/sqrt(3-phi)+Q/sqrt(3), with:
A (seed 1): P=-8-2phi, Q=-1/2-4phi
B (seed 3): P=-4-2phi, Q=-3/2-2phi
C (seed 5): P=-8+2phi, Q=3/2-3phi
D (seed 19): P=-4+2phi, Q=1/2-phi.

## E. Verification record
See verification/iam_exact_area_probe_2026_12_08.py and
verification/iam_exact_area_probe_results_2026_12_08.txt.
200 polynomial cases (degrees 0..24), 200 conjugation checks,
200 positive golden lifts, 200 interval reassembly checks.
All 120 native and 120 shadow vertices pass recurrence, inverse discrete
primitive, continuous endpoint primitive identity, continuous closed
area coefficients, exact polygon identity, and antipodal invariance.
Execution time in recorded run: 2.210 s polynomial, 6.732 s native,
6.949 s shadow. Fraction arithmetic (no rounding); timing uses float.
The continuous proof uses the generator identity and exact coefficient
comparisons, not a claim of numerical quadrature or independent sampling
of an arbitrary continuum.

Committed carrier data inputs from KromeMint/icosian-lattice-computer:
sim/generated/vertices.hex blob 9c38876851867eb0fc4ef7823d7cd78227b38f62;
sim/generated/perm.hex blob 39e0c5bc1967571d83486e7ff22c2bb1db7d44a9.
The witness includes the exact tables so the test can run standalone.
Related existing audit: CLOCK_STRING_RECURRENCE_AND_GALOIS_PAIR_2026-11-11.md.
