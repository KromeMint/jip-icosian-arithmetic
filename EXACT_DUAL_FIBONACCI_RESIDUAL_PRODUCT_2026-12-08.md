# Exact dual Fibonacci residual product

Follow-on to the independent seed inverse, nonredundant relations, product shadow and exact shadow navigator. This is a *different rational chart*, not a redefinition of the earlier canonical word. The unknown phase is still unknown. No general factoring complexity or timing improvement follows from the phase count.

## 1. Two independent residuals

Let N=pq, with p<=q<2p. Choose adjacent Fibonacci numbers r=F_(m-1), s=F_m, with s>1. Cassini gives

    r^2 + rs - s^2 = (-1)^m = epsilon.

Assume gcd(N,s)=1 (otherwise a proper gcd can immediately factor N). For each factor choose the integer seed independently so that

    e = s a - r p, f = s b - r q
    e,f in [-floor(s/2), ceil(s/2)-1].

These are canonical centered integer residues of a rational Fibonacci approximant. This chart does not require that its seeds equal any particular irrational nearest-integer or previous floor word seeds. Let M=ef. Then

    M = r^2 N - rs(aq+bp) + s^2 ab
    M = epsilon N + s(sA-rB),
    A=ab+N, B=aq+bp+N.

The two independent components enter the product without identifying either with the conjugate of the other. In particular

    M = epsilon N (mod s),  |M| <= floor(s/2)^2.

The congruence, on expanding it, is the same underlying scalar conservation from the prior rectangle work; it is not a second independent relation.

Choose s as the first Fibonacci denominator at least C*(floor(N^(1/4))+1), for fixed C>0. There are O(s)=O(N^(1/4)) admissible signed phase values, spaced by s across a range of width O(s^2). This is smaller than the earlier O(sqrt(N)) canonical product-address interval. It does **not** mean a corresponding time complexity for factoring: we still have to select M, factor/divide its absolute value into residual pairs, and recover the quotient.

## 2. Exact inversion of one product phase

Given an admissible M, enumerate its signed divisor pairs (e,f) with ef=M and both coordinates in the centered residue interval. Each pair gives

    p = -r^(-1)e (mod s), q = -r^(-1)f (mod s).

Both orientations may have to be tried. Since M is a unit modulo s, there are no zero residuals. For any e in the centered unit residue set, f is the unique centered representative of M0/e modulo s, where M0=r^2 N mod s. Thus a proposed p residue determines its partner, their actual product phase and their unique position in the signed phase progression. Distinct phases cannot lead to a repeated residue hypothesis. The enumerator retains a set as a defensive check; it does not generate repeated scale charts.

The exact balanced interval is

    ceil(sqrt(N/2)) <= p <= floor(sqrt(N)).

Given p residue a0 modulo s, write p=s(k0+x)+a0 using the midpoint k0 of the allowable quotient interval. Let X be the maximum magnitude of x in that interval. This is an exact bound on the remaining unknown quotient.

Define

    c = k0 + a0*s^(-1) (mod N),
    F(x)=x+c.

For the correct x, p divides F(x). With integer positive parameters h,t, construct the integer coefficient rows for:

    N^(h-i) F(x)^i           (0 <= i < h),
    F(x)^h x^j               (0 <= j < t).

Multiply column i by X^i. Every integer combination of the unweighted polynomials evaluates at the true x to a multiple of p^h. If a nonzero combination G gives a weighted coefficient row v with

    sum_i |v_i| < ceil(sqrt(N/2))^h,

then |G(x)|<p^h, so G(x)=0 exactly. Enumerate its integer roots in [-X,X], reconstruct p, and check exact divisibility of N. This certificate works regardless of how a short integer row was found; the reference implementation uses lattice basis reduction to locate it and checks the resulting integer transformation. The certificate is sufficient, not a guarantee that a row will be found for a given parameter choice. The direct exhaustive quotient scan on small intervals has no such limitation.

One can also see the link back to the old wedge. Set w=aq-bp, H=s(B-N)-2rN. Then

    H = q e + p f,
    s w = q e - p f,
    H^2 - s^2 w^2 = 4 N M.

This is an exact product hyperbola; it does not determine M from N alone.

## 3. Experiments

Reproducible verifier: iam_dual_fib_residual_product_2026_12_08.py. See companion results. Python/SymPy 1.14 pure rational backend; nearest-integer rounding is patched to use numerator//denominator because the default floor path failed assertions on large exact rationals. The output row is independently verified as an integer combination and every factor is verified by multiplication/divisibility. Tested seeded balanced semiprimes.

* Blind phase enumeration: 12/12 fresh 32,40,48,56-bit cases recovered, with no supplied residue/phase. Uses C=2, exhaustive quotient division. This is a correctness exercise, not a competitive solver. It still pays for phase enumeration and quotient work.
* Supplied true residual: 64,128,192,256,320 bits recovered. Measured times roughly .25,.74,2.47,4.02,66.37 seconds (single runs). C=16 at widths <=128; C=256 otherwise. Basis dimension 10 through 256 and 14 at 320. The true residual is furnished by the test generator, so these are conditional experiments.
* Supplied true product M alone at 256 bits, chart C=256: four possible residue assignments, first tried succeeds. 3.94 seconds including divisor generation and quotient certificate. Same N as the conditional-residue case, not a fresh blind record.
* At that 256-bit chart, s=6356306993006846248183; there remain on the order of 3.18e21 signed phase addresses. The true phase lies at roughly 2.23e21 in magnitude-ordered search on this case. The conditional result therefore does not translate to a practical blind scan.

Reproduce phase-only case by running:

    python iam_dual_fib_residual_product_2026_12_08.py --phase 90322155428716466501840782265571640635319378818378322268430296324062274262839 256 -7099995049645305256863505266709042784751366

## 4. What this changes

This is a quarter-power-address phase representation with a certified quotient reconstruction route. It avoids claiming that repeated golden rescaling produces independent information. The next problem is an N-only selection of a product phase, or a substantially smaller exact set of phases, without enumerating a quarter-power number of possibilities. The same method at multiple scales must be checked for dependence; no new independent congruence is claimed here.
