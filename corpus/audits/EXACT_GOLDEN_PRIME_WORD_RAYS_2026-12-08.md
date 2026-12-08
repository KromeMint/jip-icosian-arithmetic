# Prime words, golden norm rays, and the h30 winding fold
2026-12-08 — exploratory exact arithmetic

The question is whether an integer can be read as a structured word
on the carrier, instead of only as a scalar magnitude. This checkpoint
proves several identities and finite tests. None of the transformations
adds information to an integer or proves an improved general factoring
complexity bound.

## 1. Integer word and bounded conjugate

Use F_0=0, F_1=1, F_(i+1)=F_i+F_(i-1), and digits d_i at i>=2.
Every nonnegative N has a unique finite expansion
N=sum d_i F_i with d_i=0 or 1 and no consecutive ones.
For existence, greedily subtract the largest F_k<=N.
N<F_(k+1) gives remainder <F_(k-1), so the next choice has
index at most k-2. For uniqueness, the maximum nonconsecutive sum
using indices 2..k-1 is F_k-1 by induction; two distinct words
cannot agree if their largest differing index is k.

Let phi²=phi+1, psi=1-phi, and lift the word

    Z_N=sum d_i phi^i=A_N+N phi.

The second coordinate is precisely N by the power recurrence
phi^i=F_(i-1)+F_i phi. The conjugate is sum d_i psi^i.
The finite negative odd sum is bounded below by the infinite
sum starting at i=3, and the finite even sum above by the infinite
sum starting at i=2. Thus

    -phi^(-2) < A_N + N psi < phi^(-1).

The interval is of width one. Consequently

    A_N = floor((N+1)/phi)
        = (isqrt(5(N+1)^2)-(N+1)) // 2.

The lift supplies an exact bounded conjugate without storing
a numerical approximation to phi. It is not a multiplicative
map N -> Z_N; factoring Z_N would not generally factor N.

## 2. Exact h30 address/winding transform

The same phi power recurrence gives

    phi^15 = 377 + 610 phi
    phi^30 = 514229 + 832040 phi
    phi^30 - 1 = 1364 phi^15.

In fact, phi^15 - phi^(-15)=1364 because psi^15=-phi^(-15).
Define Y=X^30-1 formally and group the original polynomial
by residue r modulo 30. For i=30k+r, X^i=X^r(1+Y)^k.
The coefficient of X^r Y^j is

    M_(r,j) = sum_(k>=j) d_(30k+r) binom(k,j).

This is a triangular binomial-basis transform, related to
finite differences and Base Strings. It is reversible:

    d_(30k+r) = sum_(j>=k) (-1)^(j-k) binom(j,k) M_(r,j).

Thus the original word, not just a residue fingerprint, survives.
Substitute X=phi, Y=1364 phi^15 for exact golden evaluation.
Truncating to j<J retains the full pair modulo 1364^J, because
every omitted term contains that integer factor. This is a nested
family of exact modular projections, not an inversion oracle.

Formal multiplication of two folded words is a sum over r+s
and j+k. If r+s>=30, replace X^(r+s) by
X^(r+s-30)(1+Y), thereby adding the term at the current and next
winding layer. Evaluation after this phase carry agrees with ordinary
polynomial multiplication and golden multiplication. The full
address-and-winding matrix is richer than the aggregate coefficient
of a layer; do not truncate it without an explicit residue contract.

5,000 exact lift checks, 320 reversible folds, 1,920 depth
congruences and 72 native folded-product checks passed.

## 3. Multiplication as phase sum and phase difference

If p=sum u_i F_i and q=sum v_j F_j, write Z_p and Z_q for
their golden lifts. Then

    (Z_p-conj(Z_p))(Z_q-conj(Z_q))=5pq.

The four terms are forward-forward, inverse-inverse, and the two
crossed orientations. Let L_i=phi^i+psi^i also at negative indices.
Expanding gives the exact pairwise identity

    5 F_i F_j = L_(i+j) - (-1)^j L_(i-j).

25k exact comparisons (24,964 in the verifier) passed.
The same unknown rank-one digit rectangle u_i*v_j contributes
to both the sum-index and signed difference-index strings.
Given N one knows only their scalar weighted difference. There
is no right to assume either constituent string is uniquely given.
A possible future inversion experiment is a constraint solver
that retains both projections, the nonconsecutive digit rule,
phase carries and end constraints; compare work against a binary
carry-only control using fresh input. No such gain is proved here.

## 4. Golden norm ray on the square integer spiral

The norm in Z[phi] is Q(a,b)=a²+ab-b². On b=1,

    P(t)=t²+t-1.
    P(2r)=4r²+2r-1.
    P(2r-1)=4r²-2r-1.

Use the square spiral with 1 at (0,0), 2 at (1,0), and
counterclockwise winding. Shell r ends at (r,-r) with
(2r+1)². Its bottom-left corner is 2r positions earlier
and its top-right corner is 6r positions earlier. Hence the
two golden addresses are two more positions back from those
corners, at (-r,-r+2) and (r,r-2) for r>=2. These are exact
diagonal rays, not recognition in an image.

For prime p!=5, in a splitting field take a primitive h5 root z.
Dividing 1+z+z²+z³+z⁴=0 by z² gives
s²+s-1=0 for s=z+z^-1, and phi=1+s satisfies the golden quadratic.
The p-power action fixes s iff z^p is z or z^-1, because those
are the two roots of X²-sX+1. Thus p splits in the golden
quadratic iff p is 1 or -1 modulo 5.

If p is inert, zero norm modulo p forces both coefficients
zero in the field. Therefore a primitive norm pair cannot
have an inert prime divisor, and a norm from an arbitrary pair
has even valuations at inert primes. At 5 there is one repeated
root. In particular P(t) has no inert prime divisor, for any t.
This is an exact explanation of the arithmetic restriction,
not a prediction that P(t) will be prime.

On t=1..20000, 3994 prime values (19.97%). Neighboring offsets
c in t²+t+c are included in the verifier. This finite comparison
does not assert an asymptotic density or an optimal ray.

## 5. Formal h30 primitive trace projection

A primitive thirtieth root z has z^5 of order 6; its primitive
real trace is 1. For x=z+z^-1 the recurrence
T_0=2,T_1=x,T_(j+1)=xT_j-T_(j-1) gives

    T_5(x)-1 = (x-1) R(x)
    R(x)=x^4+x^3-4x²-4x+1.

Away from p=2,3,5 the four roots of R correspond to the four
primitive 30th-root phase pairs z^k,z^-k. Indeed the 5-step
order-6 condition makes the order of z either 6 or 30;
x=1 removes the unique order-6 real trace. The p-power action
multiplies phase addresses by p modulo 30, up to reversal.
The unit address group modulo reversal has four elements,
with multiplication by 7 generating a four-cycle. Hence the
irreducible degrees of R modulo p are determined exactly:

    p mod30    golden quadratic     R degrees
    1,29       split                1,1,1,1
    11,19      split                2,2
    7,23       inert                4 (forward generator)
    13,17      inert                4 (inverse generator).

All 165 primes from 7 through 997 were checked by modular
polynomial factorization. This is a formal clock spectral model;
it is not an assertion that the 600-cell coordinate field Q(phi)
already contains the quartic field.

Every prime divisor p>5 of a scalar R(t) is therefore 1 or -1
modulo 30. At p=2,3 R has no roots; at 5 it equals (x-1)^4
modulo 5. The sample t=3..20002 produced 2505 prime values
(12.525%) of R, with adjacent constant offsets as controls.
For these finite samples the values remain below 2^64, and
SymPy supplies the primality and modular-polynomial controls.

## 6. A second norm presentation exposes a factor

The golden norm has an exact division descent.
For any quotient in Q(phi), round both rational coefficients
to nearest integers. The residual coordinates u,v satisfy
|u|,|v|<=1/2, so |u²+uv-v²|<=1/2<1.
Multiplicativity of the norm consequently gives strict
remainder norm descent. The ordinary repeated quotient/remainder
process produces a common generator. Ideals are principal:
choose a nonzero member of smallest absolute norm and divide
every other member by it. Nonzero remainder would contradict
minimality. The resulting coprime-generator identities imply
irreducibles divide one of the factors of any product they divide;
induction on absolute norm gives unique factorization up to units.

For split rational prime p with root r, the ideal (p,phi-r)
has quotient F_p by evaluation. Its generator therefore has
norm ±p: multiplication by a generator in the integral pair
basis has determinant equal to its norm, so its absolute norm
equals its lattice index. Multiplying by phi changes the norm
sign. The other root yields a distinct conjugate factor.

For N>0 and a norm-N element z, make z positive under the
real embedding and multiply by powers of the positive norm-one
unit phi² until sqrt(N)<=z<phi² sqrt(N). Its conjugate equals
N/z; since phi²-phi^-2=sqrt5, the coefficient b=(z-conj(z))/sqrt5
is in [0,sqrt(N)), and a>=b. For N=1 this also proves that
all positive norm-one units are powers of phi²: the normalized
integer b must be zero and a=1. For nonsquare N the conjugate,
renormalized by phi², sends (a,b) to (a,a-b); choose the smaller
b. Thus the canonical unit/conjugacy sector is 0<=2b<=a.
It satisfies 5b²<=N and

    (2a+b)^2 = 4N+5b².

An exact sector search scans b<=isqrt(N/5), checks the square,
parity and sector. It is O(sqrt(N)), not a viable wide factoring
algorithm by itself.

For a split prime there is one canonical representation up to
conjugation and units. For a squarefree product of k distinct
split primes, unique factorization gives two choices per prime
of which conjugate factor lies in z; overall conjugation exchanges
all choices, leaving 2^(k-1) canonical presentations.

For two distinct split primes p,q, two inequivalent canonical
representations share exactly one ideal factor. Take the four
columns u,phi*u,v,phi*v and gcd of the signed two-column
determinants as in the joint-closure audit. Its gcd with N
returns that prime. Example:

    209 = Norm(14,1) = Norm(13,5)
    [(14,1),(13,5)] = 57
    common ideal index = 19.

The verifier enumerated every reduced presentation, not just
constructed witnesses: 1229 primes below 10000, 609 split
prime generators, 378 distinct split semiprime recoveries and
56 three-split-prime sector counts. Every check passed.
An inert factor of odd exponent excludes the golden norm
presentation entirely; there is no general integer factorization
claim. The open mathematical task is to discover multiple
inequivalent norm presentations efficiently, without scanning
the sector or supplying the factors, perhaps via word constraints
and additional carrier-plane projections.
