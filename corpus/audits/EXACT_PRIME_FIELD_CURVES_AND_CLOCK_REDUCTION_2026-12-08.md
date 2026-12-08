# Exact prime-field curves and native clock reduction
**2026-12-08 · Aaron Stewart / Prime Framework IAM · mathematical audit.**
All rights reserved under the repository's existing terms. No new license is granted.

Continuation of EXACT_AREA_STRING_CLOCK_2026-12-08.md and
EXACT_CURVE_AREA_ROUTE_SOLVER_2026-12-08.md. This is finite-field geometry,
not a claim of real area, an ECC discrete-log shortcut, or a factorization
speedup. Prime moduli here are known inputs; no cryptographic target is used.

## 1. Golden reduction
Set A_p = F_p[X]/(X^2-X-1), writing phi for the image of X.
For p != 5, the discriminant is 5. If (5/p)=1 the algebra is F_p x F_p;
its two projections phi -> r and phi -> 1-r are distinct. If (5/p)=-1,
A_p is F_(p^2), with conjugation equal to the nontrivial Frobenius.
At p=5 the algebra is F_5[epsilon]/(epsilon^2), phi=3+epsilon;
the residue field projection sets epsilon=0. Although p=2 is inert,
the native half-coordinate encoding requires 2 invertible, so p=2
is excluded from the native reduction theorem.

Multiplication and conjugation are exactly the native pair operations:
(a,b)(c,d)=(ac+bd,ad+bc+bd);
sigma(a,b)=(a+b,-b);
N(a,b)=a^2+ab-b^2.
For a field element or an algebra unit, inverse = sigma(x)/N(x).

## 2. Golden norm-one conic and modular area
For odd p != 5, G_p = {a+b phi : N(a+b phi)=1} is cyclic of size
M=p-(5/p). Proof: split algebra norm is xy, kernel is isomorphic to
F_p^*, size p-1; inert algebra norm is x^(p+1), kernel in the cyclic
multiplicative group of F_(p^2) has size p+1.

Let g=a+b phi generate G_p, and v_j be the coefficient-pair vector of
g^j, starting at (1,0). Golden multiplication by g has matrix
[[a,b],[b,a+b]] and determinant N(g)=1, so
det(v_j,v_(j+1))=det(v_0,v_1)=b for every j.
The closed affine-polygon residue A=(1/2) sum det(v_j,v_(j+1)) is
therefore 2A=M b=-b(5/p) in F_p.
It recovers the quadratic character using b!=0 for a generator
of order greater than 2. This is an algebraic oriented shoelace
measure for the declared traversal, not an unsigned Euclidean area
or an alternative fast computation of the Legendre symbol.

45 primes (3..199 excluding 5, plus 229): exhaustive norm-one census,
generator-order certificate, traversal closure, constant determinant,
and normalized area residue all verified. The ramified p=5 full
algebra is a distinct case: 10 norm-one units (two choices of
a+3b=+/-1 and five nilpotent coordinates), cyclic order 10, closed
area residue 0.

## 3. Universal native node injectivity and clock reduction
Each actual committed vertex q is represented by half golden integers.
For distinct q,r, form d_i=2(q_i-r_i) in Z[phi], i=0..3.
The exact exhaustive certificate on all 7,140 unordered pairs gives
gcd_i |N(d_i)| = 1 for 6656 pairs, 4 for 480, 16 for 4.
If both vertices coincided in any residue-field embedding of odd
characteristic p, each d_i would map to zero. Each integer norm
N(d_i)=d_i sigma(d_i) would then be divisible by p, contradicting
the gcd certificate. Therefore all 120 native vertices remain
distinct in EVERY odd residue characteristic (including either split
projection and the ramified p=5 projection).

The original quaternion update C(q)=g5 q g6, adjacency of algebraic
operations and the committed h30 permutation reduce exactly as they use
only powers of 2 in denominators. In particular exact carrier
injectivity preserves all four 30-cycles. The prior quartic clock
recurrence and inverse difference identity reduce identically:
f(E)=E^4+phi(E^3+E^2+E)+1,
Delta^-1=-phi^-4(E^3+phi^2 E^2+phi^3 E+phi^4-1).
phi is a unit in every characteristic since phi*(phi-1)=1.
All 8040 vertex cases checked in 67 field realizations passed vertex
uniqueness, norm, permutation, quartic and inverse accumulation checks.

## 4. Universal chord-diamond nondegeneracy
For the same commuting factors from the continuous area audit let
a=L^m q, b=R^n q, c=L^m R^n q, q unit. The polygon route q->a->c->b->q
has oriented bivector D=(1/2)(a-b) wedge(c-q).
This is a CHORD polygon, not the preceding continuous arc integral.

Let alpha=4pi/5, beta=pi/3, and gamma the dot product between the
normalized left and right imaginary-axis actions at q. Expanding
the wedge norm by the Gram determinant gives
||D||^2=sin^2(m alpha) sin^2(n beta) (1-gamma^2).
Indeed, with x=Re(g5^m), y=Re(g6^n), and z=gamma sin(m alpha)sin(n beta),
||a-b||^2=2(1-xy-z), ||c-q||^2=2(1-xy+z), and
<a-b,c-q>=2(y-x). The Gram identity yields the stated formula.
All terms are exact in Q(phi) via quaternion factor scalar parts,
no angles evaluated numerically.

Exhaustive exact census across q in the committed 120, m=1..4, n=1..5:
0: 480, precisely n=3 (right antipode)
phi^-2/4: 480
1/4: 960
phi^2/4: 480.
The 1920 nonzero squared norms are units in Z[phi,1/2]; their
algebraic field norm equals 1/16 in every case. Hence those bivectors
and their quadratic norms remain nonzero in every odd residue-field
embedding, not just the tested primes. The other 480 chord bivectors
are identically zero already in characteristic zero because c=-a and
b=-q. Their continuous arc bivectors in the prior audit were nonzero.
This is not a contradiction: the path convention changes the integral.

67 field realizations x 2400 = 160800 modular reductions checked,
32160 expected inherent zeros, 128640 nonzero, no isotropic nonzero
cases. This last result is restricted to these native chord diamonds;
general finite-field vectors can be isotropic. No ordinary positive
metric or magnitude ordering is inferred over F_p.

## 5. Exact polynomial integrals in positive characteristic
For characteristic p and degree d<=p-2, each denominator in the
Newton-basis area weights and monomial primitive is invertible
(the falling-factorial denominators use at most d!, and integration
requires k+1<=d+1<p). Thus the finite String operator reduces
exactly for this degree range. 3348 random polynomial panels validated
against independent monomial antiderivative reductions.
The degree bound is essential: derivative of t^p is zero and t^(p-1)
has no polynomial antiderivative in characteristic p. Discrete sampled
functions and formal polynomials also differ (t^p=t on F_p).
No finite-field Riemann integral/order structure is assumed.

## 6. Golden elliptic curve
Declared test curve E_phi: y^2=x^3+phi*x+1, seed P=(0,1).
For p odd, discriminant is -16(4phi^3+27)=-16(31+8phi),
with N(31+8phi)=1145=5*229. Thus only odd primes 5 and 229 can
give singular reduction, and exactly phi=3 mod 5 and phi=82 mod 229
do (the other p=229 embedding phi=148 remains nonsingular).

For each nonsingular realization count all curve points plus infinity
and independently compute the exact order of P by chord/tangent group
addition and binary multiplication order certificates. The chord
operation is field algebra; infinity is not treated as an affine
coordinate. For an area example the affine orbit [P,2P,...,-P] is
explicitly closed by the straight chord -P->P. This oriented finite-field
polygon residue depends on the stated orbit, not solely on E itself.

67 realizations, 65 smooth, 2 singular. All 65 measured affine seed
orbit area residues are nonzero in this sample, not a universal claim.
24 inert conjugates independently counted and advanced: same curve
point count, seed order, conjugate area residue.
All 20 split pairs with both curves smooth had unequal curve point
counts and unequal tested seed orders. Example:
p=11, roots 4,8: #E/order/area = 9/9/6 and 17/17/5.
p=19, roots 5,15: 16/4/8 and 25/25/16.
p=89, roots 10,80: 99/9/25 and 84/84/62.
p=181, roots 14,168: 199/199/102 and 203/203/101.
These are distinct conjugate embeddings, not independent arbitrary
parameters. The inert conjugate uses the same extension and
Frobenius isomorphism.

## 7. Variable phase product (candidate architecture direction)
A synchronous direct product of the native h30 orbit with the two
elliptic seed orbits in a split prime has exact period lcm(30,r,s),
where r,s are their individually verified point orders. The minimum
period condition is a direct consequence of the product update:
return iff each component order divides the tick count. The test checks
the lcm divisibilities and that division by any prime factor fails at
least one component. Example p=181, phi roots 14 and 168:
r=199, s=203, joint period=1,211,910. This is a mathematical product
period, NOT a demonstrated efficient lifting algorithm, memory saving,
prime solver or speedup.

## 8. Reproduction
Run verification/iam_prime_field_curve_probe_2026_12_08.py alongside
the baseline exact area witness and inspect
verification/iam_prime_field_curve_probe_results_2026_12_08.txt.
Standard Python only. All calculations exact integer/fraction or
modular arithmetic. Timing alone is floating point.
