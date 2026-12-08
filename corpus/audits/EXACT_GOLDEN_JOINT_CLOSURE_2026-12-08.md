# Golden joint closure: keep the orientation, not only the norm
2026-12-08 — IAM exact arithmetic research

This audit extends the paired division-string experiment in
EXACT_PRIME_CURVE_FACTORIZATION_2026-12-08.md. It separates simultaneous
closure in one residue arm from collisions between two different arms.
It does not claim a general factoring speedup.

## 1. The native two-coordinate closure ideal

Write u=a+b phi as (a,b), with phi²=phi+1. Multiplication by phi
is the integral coordinate turn J(a,b)=(b,a+b).
Write [u,v]=u_0 v_1-u_1 v_0, the signed two-coordinate area.
It is exactly the dot product of (-u_1,u_0) with v.
In particular,

    [u,Ju] = a²+ab-b² = Norm(u).

For a finite collection of integral pairs u_1,...,u_k form the
two-by-2k column matrix C=(u_1,Ju_1,...,u_k,Ju_k).
The integer span of the columns is precisely the ideal generated
by the pairs in Z[phi]: every multiplier is x+y phi, and every
integer combination of the columns is such a sum. Define

    I(u_1,...,u_k) = gcd |[C_i,C_j]| over all i<j.

When the column span has full rank, this is its integer lattice
index; if the rank is less than two, the defined value is zero.
To see the index directly, integer row and column operations of
determinant ±1 preserve the gcd of the minors (both directions
follow by linearity), and reduce the matrix to a diagonal basis
with two nonzero positive diagonal entries and zero remaining
columns. The index and the gcd both equal their product.

## 2. Exact common prime support

For a prime p, p divides I precisely when the columns fail to
span the entire two-dimensional residue algebra. This span is
an ideal because J²=J+1. Consequently:
* If X²-X-1 is irreducible modulo p, its quotient is a field.
  The column span is proper iff every pair is the zero pair.
* If X²-X-1 has distinct roots r,s, the quotient identifies with
  F_p × F_p by the evaluation map. Its proper ideals have at
  least one coordinate identically zero. Thus p divides I iff
  there is a SINGLE root r at which all the pairs vanish.
* For p=5 there is one repeated root. The algebra is a dual
  number algebra, whose elements with nonzero evaluation at the
  repeated root are units; hence a proper ideal iff all pairs
  vanish at that root.

No extraction of the roots is required to compute I. For a
squarefree product N, gcd(N,I) returns exactly the product of
the prime divisors for which the common-arm condition holds.
For arbitrary N the computed gcd is still an exact divisor;
this proof asserts prime support, not a valuation formula.
Computing every pairwise determinant works directly on
coefficients reduced modulo N.

## 3. Division strings and an exact alias correction

For the earlier E:y²=x³+phi*x+1 and seed (0,1), W_n is the exact
golden division string. At a smooth odd residue realization,
W_n vanishes iff the n-step orbit returns.

Accordingly, at each smooth split arm, simultaneous vanishing
W_m=W_n=0 occurs iff W_gcd(m,n)=0 in that same arm.
At inert primes there is a single extension-field arm. Thus
the joint index restores the prime-support strong divisibility
statement away from nonsmooth reductions. The proof does not
assert equality of prime-power valuations at bad reductions.

Observed stronger integral equality (not asserted as a general
theorem): I(W_m,W_n)=abs(Norm(W_gcd(m,n))) for all 11,325
unordered pairs 1<=n<=m<=150 and 240 fixed-seed random pairs
through index 512. No numerical precision cutoff.

The earlier scalar false intersection is removed:

    gcd(abs(Norm(W_199)),abs(Norm(W_203))) = 181
    I(W_199,W_203) = 1
    [W_199,W_203] mod 181 = 179.

The two strings vanish on opposite roots; no shared closure arm.

## 4. Divisor recovery from two all-modulus aliases

Example N=209. Reducing exact W modulo N gives

    W_36=(58,167), W_68=(144,70).
    gcd(N,Norm(W_36))=gcd(N,Norm(W_68))=209.
    gcd(N,58,167)=gcd(N,144,70)=1.
    gcd(N,I(W_36,W_68))=19.

The common ideal index therefore supplies a proper divisor
even when neither isolated scalar norm nor isolated coefficient
gcd supplies one. Independent scans through index 256 on all
190 distinct small split-prime pairs found 478 such conditioned
two-alias witnesses. This is not 478 independent inputs; several
witnesses can belong to the same input. An unconditional scan
through index 512 found a simple proper scalar norm divisor on
all 190 inputs before the joint rule could add a recovery. No
incremental general coverage advantage is claimed.

30,000 random prime support comparisons through p=229, including
both split arms, the inert case and the ramified root, passed.
The supplied test uses the earlier exact recurrence modules.

## 5. Next use

Preserve both components on closure collisions. For an aggregate
norm hit, refine by the determinant of the aggregate's constituent
pairs and their phi-turns, rather than treating all norm closures
as the same arm. This is an exact and inexpensive independent
witness check. It does not generate short orbital orders or
remove the need for a relation search.
