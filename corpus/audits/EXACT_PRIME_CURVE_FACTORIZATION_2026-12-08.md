# Exact prime-curve factorizations, paired closure strings and chord witnesses
**2026-12-08 · Aaron Stewart / Prime Framework IAM · mathematical audit.**
All rights reserved under the repository's existing terms. No new license is granted.

The proof is centered on explicit carrier arithmetic, not names attached to
identities. This extends EXACT_PRIME_FIELD_CURVES_AND_CLOCK_REDUCTION,
EXACT_NATIVE_INCIDENCE_ARITHMETIC, and the bounded geometric compiler.
Three distinct questions are separated:
1. Factor the finite curve's point group and a chosen seed orbit.
2. Factor the coordinate polynomials detecting small torsion.
3. Use a nonunit chord denominator or evaluated closure string to recover
   a proper factor of an unknown composite modulus.

The third is an elliptic-curve factoring experiment, not a claim that the
standard method is new or that the present family is asymptotically faster.
Only synthetic small composites are tested. No private keys or cryptographic
targets are used. All field and integer arithmetic is exact.

## 1. Native golden curve and finite point group

Let A be the image of phi, satisfying phi²=phi+1. Use
    E_A: y²=x³+A*x+1, P=(0,1).
Over an odd prime p with split golden polynomial use each root separately.
For inert p use the quadratic field F_(p²). At p=5 use only the residue
root 3. Characteristic 2 is excluded from these formulas. A smooth curve
requires 4*A³+27!=0. Its golden norm is 1145=5*229; the direct singular
realizations are (5,3) and (229,82).

The chord/tangent operation, for Q=(x,y), R=(u,v), uses
    slope=(v-y)/(u-x)
for distinct x, or (3*x²+A)/(2*y) for doubling. Then
    X=slope²-x-u, Y=slope*(x-X)-y.
The vertical opposite pair returns the zero/infinity point. The same
identities are used throughout.

Enumerate every x and square-root fiber to obtain the exact point set,
including the zero point. For a point P, independently reduce the
group cardinality n by prime divisors to certify its exact order m.
Check [m]P=0 and [m/l]P!=0 for every prime l|m.

Generate actual points starting from the seed and additional points until
their subgroup equals the complete enumerated set. If their respective
orders are m_i then the group exponent is their lcm, say d2. (Every
point is a sum of the generators and the exponent must kill each one.)
Synthesize a generator of order d2 by summing its primary components:
for each l^e||d2 select a generating point Q of order m_i divisible
by l^e, and take [m_i/l^e]Q. These components have coprime orders,
so their sum has order d2. Enumerate its orbit H. Find an independent
point of order d1=n/d2 whose cyclic subgroup meets H only at zero.
Verify the direct sums reproduce every enumerated point exactly. This
is an explicit certificate of E(F)=Z/d1 x Z/d2, not a guess from the
cardinality or an unverified rank claim.

All 69 smooth realizations up through rational characteristic 229 have
full point-set and independent generator certificates. Of these, 54 are
cyclic and 15 are not; the seed generates the entire group in only 29.
Example p=191, golden root 103:
    n=200, group=Z/10 x Z/20, seed order=10.
    Order-20 generator=(22,51); order-10 generator=(5,91).
These two orbits intersect in zero and reconstruct all 200 points.
The group has primary structure (Z/2 x Z/4) x (Z/5 x Z/5).
The seed alone cannot expose the whole curve.

## 2. Exact primary phase factoring

Write m=product u_i with u_i=l_i^e_i pairwise coprime. For each,
    c_i=m/u_i, j_i=c_i*(c_i^-1 mod u_i),
    P_i=[j_i]P.
Then j_i=1 modulo u_i and 0 modulo every other u_j, hence sum j_i=1
modulo m. Also gcd(m,j_i)=m/u_i, so P_i has exact order u_i.
Consequently
    P=sum P_i; [t]P=sum [t mod u_i]P_i.
This identity is a proof, and all actual component orders and 5,556
sampled/exhaustive seed phases are checked by independent chord operations.

At p=181 the two roots 14 and 168 have cardinality and seed orders
199 and 203=7*29 respectively. On the second curve the idempotents
are 29 and 175, yielding component points (136,93) of order 7 and
(60,115) of order 29. Their sum is P. The test checks all 203 phases.
When paired with the native period-30 register, the synchronous orbit
has period lcm(199,203,30)=1211910=2*3*5*7*29*199.
The same idempotent construction applies to the joint state
([t]P_14,[t]P_168,t mod 30), with both curve additions and tick addition.
Exact phase reconstruction is tested for 21 smooth split pairs,
43 ticks each (903 tests), including wraparound. This uses the
period-30 state, not a claim of a hardware execution schedule.

## 3. Factoring torsion coordinate polynomials

For the curve coefficient A let f=x³+A*x+1 and
    T3=3*x⁴+6*A*x²+12*x-A²,
    H=x⁶+5*A*x⁴+20*x³-5*A²*x²-4*A*x-8-A³.
The doubling denominator identifies the order-2 x roots of f.
Successive chord substitution yields the odd division-coordinate
polynomials
    T5=32*f²*H-T3³,
    T7=T5*T3³-128*f²*H³.
These agree with the evaluated string recurrence below. For odd l
different from the field characteristic, the polynomial of degree
(l²-1)/2 has the x-coordinates of the nonzero l-torsion over an
algebraic closure, modulo the sign pair. A linear factor need not
give a rational point: its f(x) must also be a square in the field.
For l=2 use the degree-three cubic f. Skip l=p (different inseparable
behavior). Smoothness and squarefreeness are checked in every test.

Factor using finite-field polynomial multiplication, remainder, gcd
and exponentiation. The separation into degree-d factors follows
from the roots of X^(q^d)-X in F_(q^d); equal-degree factors are split
using seeded finite-field polynomial powers and gcd. Verify every
monic factor by X^(q^d)=X mod factor and the proper prime-divisor
degree exclusion tests, and multiply all factors to reconstruct the
original monic polynomial. For each linear root, test every available
y fiber and the actual l-fold chord result. The predicted number of
rational nonidentity torsion points from the group certificate is
gcd(d1,l)*gcd(d2,l)-1; every count agrees.

202 polynomials over all smooth split realizations and selected inert
ones, 659 irreducible factors, 216 linear roots, 215 rational
nonidentity torsion checks. At p=181, root 168, T7 factors into six
linear and nine quadratic polynomials (degree 24). Three linear roots
are x-coordinates of the six rational nonidentity 7-torsion points;
the other three do not have y in the base field. This is factorization
of torsion coordinate polynomials, not a decomposition of a smooth
elliptic algebraic curve into reducible components.

## 4. Golden closure string: carry the pair, not merely its norm

At the seed (0,1), define an evaluated division string W_n with
    W0=0, W1=1, W2=2,
    W3=-A², W4=-4*(8+A³).
The starting values follow from x(2P)=A²/4 and y(2P)=-(A³+8)/8.
The chord-coordinate division identities give
    x(nP) = -W_(n-1)*W_(n+1)/W_n²,
    y(nP) = W_(2n)/(2*W_n⁴).
They hold when W_n is nonzero in a smooth residue field.
The evaluated addition identity
    W_(a+b)*W_(a-b)
      =W_(a+1)*W_(a-1)*W_b² - W_(b+1)*W_(b-1)*W_a²
is the chord division relation, equivalently obtained by substituting
the coordinate identities into the difference of the x coordinates.
Setting (a,b)=(m+1,m) and (m+1,m-1) gives:
    W_(2m+1)=W_(m+2)*W_m³-W_(m-1)*W_(m+1)³
    2*W_(2m)=W_m*(W_(m+2)*W_(m-1)²-W_(m-2)*W_(m+1)²).
This yields an exact recursive integer golden-pair sequence for A=phi.
The numerator of the even recurrence is divisible by 2 in both
integer coefficients; the verifier checks exact division. In residue
rings of odd characteristic the inverse of 2 is a fixed unit. No
data-dependent curve slope inversion is needed to evaluate W.

The closure property is W_n=0 iff [n]P=0 in the smooth field.
Both coordinate identities, closure and modular/exact recurrence
compatibility are verified: 4692 labeled field/index tests,
176 closures, 4516 finite coordinate checks. In each realization,
the zeros among indices 1..32 obey
    (W_m=0 and W_n=0) iff W_gcd(m,n)=0.
There are 70656 labeled gcd checks.

Integer-pair exact terms are evaluated up through 1024; larger
indices (including full seed orders up to 51485) are evaluated
modulo the field to avoid enormous integer coefficient growth.
An initial attempt to construct every full large order over the
integers was stopped before reporting results; the corrected
scope explicitly uses modular recurrence beyond 1024. In fact
W_1024 already has a largest coefficient of 389548 bits and norm
of 736665 bits. These are not fixed-width small integer strings.

**Conjugate alias certificate.** For p=181,
    W199 mod 181 = 109+31*phi,
    W203 mod 181 = 154+165*phi.
    root 14:  W199=0,   W203=111
    root 168: W199=68,  W203=0.
The exact integer gcd of their absolute norms is 181, while the
indices have gcd 1. A norm alone conflates two distinct conjugate
closures. Each labeled arm obeys the zero divisibility law, but
the norm forgets which arm vanished. The native pair must be
carried through phase analysis; norm is a factor witness rather
than a substitute for the full labeled state.

## 5. Recovering prime fields from a chosen curve tick

For s=a+b*phi write N(s)=a²+ab-b². If p divides N(W_n), some
golden residue realization has W_n=0 (for inert p this means both
coefficients vanish). For a split root and b nonzero mod p,
the actual root is r=-a/b mod p, which is checked against
r²-r-1=0. At every smooth recovered residue, the seed order divides n.
Test the proper prime-divisor reductions of n to certify exact order.
Bad characteristic or singular realizations are excluded.

Completely factor the integer norms for ticks 4,5,6,7,8,9,10,12
by exact trial division (not supplied factors or probabilistic
primality). Check all recovered field roots and exact seed orders.
Selected first-closure certificates:
| Tick | Prime | Golden root |
|---:|---:|---:|
|4|19|5|
|5|92801|31481|
|6|476041|209367|
|7|9059|7779|
|7|1595339|1228952|
|8|1049|326|
|8|1795049|424728|
|9|12894706309|8406485907|
|10|743129|658530|
|10|1827271|837082|
|12|62801|13235|

This is a map from a specified curve closure tick to prime
divisibility data. It is not a proof that these strings produce all
primes, nor a shortcut to factoring arbitrary huge norms. The full
norm factorizations and inherited smaller orders are in the output.
The norm of W11 was not factored here. In all, 26 smooth labeled
closure certificates were verified, including 22 exact first closures;
three appearances of singular characteristic 5 were excluded.

## 6. Composite ring: chord and string factor witnesses

Over odd composite N, use the actual golden pair ring
R_N=(Z/N)[phi]/(phi²-phi-1). An element d is a unit iff its
norm is a unit modulo N, since d*d'=N(d) and a unit has unit norm.
Thus the denominator of a chord operation can be inverted via
    d^-1=d'/N(d)
when gcd(N(d),N)=1. If that gcd is proper, it certifies a factor.
If the gcd is N, test coefficient gcds for a possible proper factor;
otherwise mark the curve ambiguous, not factored. Smoothness is
tested with a discriminant norm gcd. No hidden factors are passed
into the solver. Vertical globally opposite points can return zero;
partial CRT degeneration instead produces a nonunit or ambiguous
operation. All successful outputs must divide N properly.

For N=31313, A=phi, start P=(0,1), and progressively multiply by
prime powers p^floor(log_p B), B=32. At stage 29, after 57 nontrivial
chord operations, a denominator is
    d=17282+15879*phi mod N,
    N(d)=18824 mod N,
    gcd(18824,31313)=181.
The recovered cofactor is 173. Post-hoc reduction:
    181, root14: 125; root168: 0;
    173 inert: 155+136*phi.
Indeed the seed period of the root168 arm is 203=7*29,
while the other split arm has prime period199, and the inert
curve seed period is 14885=5*13*229.

The same factor is independently recovered using the modular
closure string with no data-dependent field inversion. For each
stage prefix M (product of prime powers), evaluate W_M mod N
by the memoized doubling recurrences. gcd(N(W_M),N) can expose
a factor, with the same whole-modulus ambiguity rule. It recovers
181 at stage29 using 1310 cached recurrence terms. This checks only
stage boundaries, unlike the affine solver's intermediate chord
denominators; they need not have identical hit rates. There is
no need to materialize the astronomically large integer W_M.

A separate conic pretest uses phi² of norm+1. Repeated prime-power
multiplication in the norm-one group is an alternate period test:
when z=1 modulo a proper factor, gcd(N,a-1,b) exposes that factor.
No advantage is assumed.

## 7. Synthetic comparison and limits

Use fixed seed (0,1), stage bound B=64 and cap 8 curves. Golden
coefficients are ±phi^k, 1<=k<=4 (one representative per conjugacy
orbit; the full golden ring already carries both projections).
The rational control coefficients are ±1,±2,±3,±5, using the same
ring operations and seed. A hybrid alternates the first four
rational and first four golden coefficients. These are illustrative
curve selections, not optimized ECM implementations. The actual
chord and gcd counts differ because of early exits. Budget parity
means the same stage bound and curve cap, not equal wall time or
exactly equal operation counts.

Generate distinct primes by exact trial division from a deterministic
random seed, stratifying only by split/inert class modulo5 and nominal
prime bit width. Each synthetic product is unique across the two
batches (48 initial, 360 later). The factor solver receives just N,
the coefficient and B; split classes and known factors are used
for generation and post-hoc validation only. No smoothness is used
to select candidates. Nominal composite widths are twice the prime
bit width (actual bit length can be one less).

Extended 360-case table, 120 per category:
| Category | Golden | Rational | Hybrid |
|---|---:|---:|---:|
| split+split | 97 | 80 | 92 |
| split+inert | 78 | 88 | 81 |
| inert+inert | 29 | 82 | 68 |
| total | 204 | 250 | 241 |

Golden split+split does better in this fixed seed/family sample,
but inert curves are in F_(p²), with typically larger order than
a prime-base rational curve. The rational control does better
overall. No general speed or success-rate superiority follows.
The norm-one conic alone succeeds in 132 of the 360. With it as
an additional pretest (extra work), the union succeeds 220/255/245
for golden/rational/hybrid respectively. In the initial 48-case set, golden chord / rational chord / norm conic
recovered 34 / 41 / 25 respectively, while the golden modular-string
solver recovered 32 using 840912 cached terms across 179 curve attempts.
This is an inversion-free variable-denominator path, not a reduced
operation-count claim. Its stage-boundary checking differs from the
chord path. See raw logs for individual witnesses and timings.
Synthetic numbers are small and the sample is stratified, not a
benchmark against production factorization software.

## Reproduce

    python3 verification/iam_prime_curve_factorization_2026_12_08.py

Uses the earlier prime-field verification module and the Python
standard library. See full output for all labeled residues, independent
curve generators and orders, polynomial factor degrees, exact integer
norm factors, closure certificates and composite witnesses.

The mathematically constructive next direction is to preserve the
two conjugate closure streams as independent phase registers, with
the norm retained solely as a gcd certificate. Investigate additional
native curve families and prime-power orbital transitions without
replacing the full paired state by its scalar norm.
