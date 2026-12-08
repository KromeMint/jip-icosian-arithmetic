# Direct golden shadow navigation, phase priority, and projected defect bands
2026-12-08 — IAM research continuation.

This follows EXACT_GOLDEN_PRODUCT_SHADOW_2026-12-08.md and the preceding dual-seed, inverse rectangle, word-lift and phase-tile work. The question was whether the contracting psi component can locate addresses, not only filter a scan. The new exact result is a reversible two-coordinate lattice navigator and a projected quadratic-band inverse. A separate blind benchmark establishes a useful phase-ranking signal. This does not establish a factor-specific narrow phase at arbitrary widths or a new general factoring complexity. No physical clock mapping is asserted.

## 1. Actual golden scale, exact finite phase

Use the existing canonical lift Z_B=[A_B,B], A_B=floor((B+1)/phi), and the previous exact balanced factor address window [L,H] for N=pq, 1<p<=q<2p. Write S=H-L+1=ceil(sqrt(9N/2)). Retain the previous product-shadow strip.

Choose consecutive Fibonacci numbers r,s with s>H+1. From r-s/phi=psi^n and |s psi^n|<1, the earlier floor theorem gives

    A_B=floor((B+1)r/s),
    h=(B+1)r-s A_B, 0<=h<s.

This is an exact finite phase coordinate, not an approximate floor. In particular the actual product-shadow interval corresponds exactly to the integer phase interval

    2r-s <= h <= 3r-s-1.

The actual conjugate e_B=A_B-B/phi satisfies

    e_B=(r-h)/s+B(r/s-1/phi).

The last term is exact in Q(phi) and has magnitude <1/s on this window. Thus proximity to h=r orders a known finite proxy for proximity to zero shadow; do not identify the proxy with the exact irrational shadow without the correction. All selected phase intervals below are defined by the exact integer h.

## 2. A single nonredundant lift localizes an entire chosen strip

Take any integer phase interval [l,hmax] inside [0,s-1]. (The product solver restricts it further to the product-shadow strip.) Center the address window at integer B0 and its canonical lift Z0=[A0,B0], phase h0. Choose one Fibonacci power

    M= [[a,b],[c,d]]
     = [[F_(m-1),F_m],[F_m,F_(m+1)]],
    det M=(-1)^m.

The old golden unit identities already prove the determinant. Use the new centered chart

    [A,B]=[A0,B0]+M [u,v].

This is U=phi^-m (Z-Z0), so the two real embeddings transform reciprocally via phi^-m and psi^-m. More importantly both u and v are integers, with an exact integer inverse transformation. No address information is discarded. Distinct (u,v) are distinct (A,B).

The entire input strip is the parallelogram

    L <= B0+c*u+d*v <= H
    l <= h0+k*u+j*v <= hmax,
    k=r*c-s*a, j=r*d-s*b.

At a given integer B, the second constraint lies within [0,s-1] and therefore forces the unique canonical A_B; there is no extra candidate A.

To get finite exact bounds on u,v, transform the four corner pairs (B,h). With db=B-B0 and da_num=r*db-(h-h0), the inverse coordinates are

    u=det M*(d*da_num-b*db*s)/s
    v=det M*(-c*da_num+a*db*s)/s.

Linear extrema occur at the four corners. Round the minimum up and the maximum down. Iterate the smaller of the two integer coordinate ranges (swap matrix columns and bounds if needed), intersect the two exact linear intervals for the other coordinate, and enumerate only their common integer points. A zero phase slope is simply a constant consistency check. No floating-point rounding, rejected interior sites or duplicated scale charts are needed.

Choose m by taking the first positive F_m with

    F_m² * T >= S*s, T=hmax-l+1.

This balances the address and phase directions. To bound the row count, note d=F_(m+1)=O(F_m), F_m<=s because S<=s and T>=1. The coefficient of B in u is det M*(d*r/s-b). It has magnitude O(1/F_m): decompose it into d*(r/s-1/phi) and d/phi-b, use the convergent error <1/s² and adjacent Fibonacci identity. The phase coefficient magnitude is d/s. The other row has the same bound. Hence range length is

    O(S/F_m + F_m*T/s + 1)
    = O(sqrt(S*T/s)+1).

The navigator needs this many row intersections plus the actual number of emitted points, in arbitrary-precision integer arithmetic. This is an output-sensitive bound in arithmetic operations, not constant bit complexity; setup also constructs the Fibonacci scale. In particular a phase interval of width O(s/S) needs only a bounded number of lattice rows regardless of the bit width. This is a genuine direct localization of a prescribed phase interval, not a faster scan of the original S addresses.

## 3. Independent exact count and rank selection

For t=(B+1)r and integer l<=hmax, the quantity

    floor((t-l)/s)-floor((t-hmax-1)/s)

is the indicator of l<=t mod s<=hmax. Sum it across [L,H] by repeated integer quotient/remainder exchanges of the linear floor sums. The implementation first removes integral parts of the slope and intercept, then transposes the remaining lattice count by exchanging the two positive coefficients. The remainder strictly decreases as in integer division descent. This computes the count without looking at any individual B. Binary subdivision on the address interval selects any prescribed rank by counting the left subset; no scan is required.

This independent count/rank algorithm is used as an oracle for the parallelogram geometry, not as a repeated per-candidate search in the fast solver. For a singleton h, the direct congruence B+1=r^-1 h mod s also demonstrates uniqueness in the window. Supplying the true product's singleton phase is not blind factoring.

Verified Python results, including all points checked against the independent count/rank oracle:

| target-sized N bits | address window size (approx) | rows | addresses in narrow strip | direct navigation wall s |
|---:|---:|---:|---:|---:|
|64|7.40e9|7|16|0.000076|
|128|3.51e19|7|17|0.000097|
|256|5.27e38|8|17|0.000182|
|512|2.43e77|7|16|0.000749|
|1024|2.57e154|6|17|0.001324|

The chosen test interval centered at h=r with radius floor(8s/S) (minimum 1) is fixed using N alone. These target-sized values are random odd integers and the test is navigation, not factor recovery. The much slower independent rank oracle is measured separately in the log (at 1024 bits ~9.03s). True product phase singleton tests through 256-bit-sized targets N recover the given witness when its phase is supplied. The latter do not solve the unknown phase.

## 4. Does zero shadow priority select useful addresses?

At an independently generated true balanced prime pair, Z_p Z_q=Z_B and e_B=e_p e_q. The product structure suggests a concentration nearer zero, but it does not prescribe the unknown product phase. Measure, rather than assume, this effect.

For 160 independent fresh exact-width balanced distinct prime pairs at each of 48,64,128,256 bits, compute the canonical product B externally. Count the fraction of all admissible phase addresses within radius |h_B-r| using the exact count oracle. Compare the position of the true product in ordinary increasing B order. This is a diagnostic using known factors, not data passed to the blind solver.

| bits | phase-rank mean | phase-rank median | ascending median | median Delta/N |
|---:|---:|---:|---:|---:|
|48|0.23742|0.18003|0.49093|0.09367|
|64|0.21643|0.14325|0.48248|0.10793|
|128|0.24791|0.18378|0.48392|0.07955|
|256|0.22013|0.16037|0.47126|0.10319|

At 256 bits, 94/160 true canonical products have |h-r|<=s/16, 42<=s/64, 16<=s/256, 2<=s/4096 and zero<=s/65536. These are empirical sample counts, not claims of an exact prime distribution. In particular a constant-size direct phase strip is not likely to hit a generic true product. The measured median rank improvement is roughly threefold, not an exponential collapse.

## 5. Blind phase-prioritized inverse

Use the direct navigator for disjoint expanding intervals centered at h=r. Begin with radius s/1024 (fine schedule) or s/16 (coarse schedule), clipped to the complete product strip. Double the radius; search only newly included left and right intervals. Every phase address is eventually covered, no address is searched twice, and each band gets one balanced chart. A flat control uses a single full-strip chart.

Within one exact row A=A_row+b*v, B=B_row+d*v, the defect is a quadratic

    Delta(v)=d²v² + (2(B_row-N)d-4Nb)v
                    + (B_row-N)²-4N(A_row-N).

For a small modulus m, the predicate that Delta is a square residue is periodic in v mod m. Cache its periodic bitset by the three actual coefficient residues, and intersect 64 consecutive offsets from independent moduli. The final implementation uses fixed leading residue per table and keys by the two remaining residues. The independent list 64,63,5,13,11,17,19,23 has the same square test as the preceding tiles_plus list (5 and 13 replace the equivalent mod-65 test). No joint modulus product or discarded admissible square. Every final candidate checks exact nonnegativity, exact square and gcd, as before. The optional fixed-width kernel for N<2^60 is exact with checked range bounds and an integer-corrected square-root guess; GMP is retained outside the safe bounds.

Measured a first 20-case run with all three schedules. The fine schedule reduced visits but often lost time in repeated band setup. The coarse radius was chosen using the independent phase-rank diagnostic and tested on a distinct fixed-seed holdout of 20 fresh cases (five each at 48,52,56,60 bits). All five modes recovered all factors. The comparison against the old tiles_plus is matched in residue filters; the flat control separates the lattice chart from the radius priority. Times are medians of five full solver measurements including setup, limited sample size:

| bits | old tiles_plus s | flat s | fine phase s | coarse phase s | balanced trial s |
|---:|---:|---:|---:|---:|---:|
|48|0.074569|0.004126|0.014367|0.002024|0.003686|
|52|0.074881|0.017643|0.005812|0.005402|0.015083|
|56|0.080784|0.028438|0.027555|0.011718|0.049010|
|60|0.143618|0.080651|0.062015|0.035057|0.204777|

At 60 bits the coarse schedule is 4.10x faster than the previous equal-moduli tiles and 5.84x faster than the median balanced trial control, on these fixtures. It beats trial in 16/20 holdout cases across widths. The coarse 60-bit median full-defect visits were 225,300 versus 537,783 for old tiles_plus. Each solver stops at its own first proper divisor; the order differs and some non-canonical seed products yield additional valid factor witnesses. Counts for old tiles include the unfiltered B window, new sites count only phase-admissible row addresses, so those raw site totals are not an equivalent metric. Compare timings and full-defect visits instead. All returned square witnesses and factors independently verified.

These are actual speed gains against the previous shadow inverse and trial, not against the established multiple-polynomial relation engine, and not a >256-bit result. Full blind phase coverage still scales O(sqrt(N)) addresses in the worst case.

## 6. Direct projected defect bands and shared relation collector

The two-dimensional chart also permits exact selection of arbitrary defect intervals, without enumerating the full row. For row polynomial Q(v)=a2*v²+b2*v+c2, a2=d²>0, write

    4*a2*Q(v)=(2*a2*v+b2)²-C,
    C=b2²-4*a2*c2.

Given dl<=Q(v)<=dh, compute the exact integer root interval

    ceil_sqrt(max(0,C+4*a2*dl)) <= |2*a2*v+b2|
       <= floor_sqrt(C+4*a2*dh).

If upper radicand negative or roots reversed, the interval is empty. The at most two signed root ranges give exact integer intervals in v by linear intersection with the address and phase constraints. Merge the branches at lower root zero so v is never duplicated. This directly localizes a requested parabolic defect band.

We can tighten the *row* interval before that work. Solve the original defect equation for A, substitute into the inverse chart:

    4N*u = g(B)-det(M)*d*Delta,
    g(B)=det(M)*[d*((B-N)²+4N*(N-A0))-4N*b*(B-B0)].

The integer extrema of this quadratic on [L,H] occur at endpoints or the two nearest integers to its vertex B=N+2N*b/d, clipped to the domain. Add the extrema of the signed linear defect term; divide/round to get a certified tighter u range. This remains valid after an optional column swap. On the full product strip a single band needs O(N^(1/4)+K) arithmetic operations, K the number of emitted addresses, rather than O(sqrt(N)) individual address tests. This is an output-sensitive band enumeration bound, not a general factorization complexity: many addresses in a wide band must still be processed and the requisite number and smoothness of useful relations is not guaranteed.

Use the existing exact relation bridge:

    B² = Delta mod N.

For small Delta, factor its absolute value over the existing all-prime base and residual-prime bounds; reuse the previous exact squarefree-kernel orientation guard, large-prime graph and high-prime-first elimination. The new front end includes that collector as-is; no second graph, no changes to the production solver. Reconstruct each signed defect from the accepted prime valuations and check modular equality before collection. On exhaustion of the initial bound H0=floor(sqrt(N))*65536, grow disjoint signed shells [-Hnew,-Hold-1] and [Hold+1,Hnew] with Hnew=2Hold+1. Keep all previous rows and dependencies in a single graph; addresses never recur. Row intersection setup may repeat over distinct shells, a remaining overhead. The safe fixed-width kernel bounds all intermediate coefficients and discriminants before using signed 128-bit arithmetic; otherwise GMP evaluates the same exact formulas. The 64-bit fixed-width/GMP pair agrees on all counts and witness.

Initial blind tests factored fresh 48,56,64-bit inputs; fixed first bound gave insufficient relations at 72 and 80 bits. The adaptive route recovers these failures, and also factors a distinct new 88-bit fixture. Final matched logs, excluding the first failed fixed-band attempts:

| bits | result | s | rows processed | exact defect sites | accepted relations |
|---:|---|---:|---:|---:|---:|
|64|factor|0.247|32563|40263|2665|
|72|factor|0.764|294596|84742|4158|
|80|factor|7.969|2884973|191717|6342|
|88|factor|65.530|27532689|476836|9781|

All accepted counts above have zero recorded kernel duplicates. The 88-bit result used seven signed bands, 1297 closed rows, and two dependencies; exact balanced input and factors:

    N=195843504504557599251376901
    p=14679382881593
    q=13341399027757.

This is a genuine blind factorization, not a supplied shadow. The existing v5 wide solver on the identical input recovered the factor in 0.0305s total (0.02485s engine); the band path is far slower. It is useful as an independent geometry experiment and proof of direct small-defect localization, not as a production replacement. The 88-bit schedule was finite (five allowed widening shells), and the solver stopped on valid factor recovery inside that allocation, not an early timeout. Prior 256-bit record unchanged.

## 7. Reproducibility and limitations

Public verification compares 1,500 complete random small phase-chart sets and defect sets (1,057,303 original address sites), exact rank counts and selections, the narrow wide navigation tests, and 640 independent prime-product rank diagnostics. Private C++ verifies 1,000 full chart/defect sets over 723,876 original sites and 153,600 periodic mask bits. Further 120 random balanced small square solver inputs recover factors in all three modes; 120 fixed-width versus GMP thin solver runs agree exactly on result, witness, row counts, and relation counts. Benchmark generators create independent synthetic primes using a reproducible pseudo-random seed, never passing p,q to the solver. Every factor and modular orientation witness checked independently.

The next obstacle is specific: locate a high-probability *narrow* shadow or defect band using N alone, rather than merely choose a favorable traversal of a still wide window. The reciprocal golden lift gives exact localization once that band is known, but the true shadow product is not supplied by N as a separate independent coordinate. The measured rank bias is real; it is a constant-factor advantage, not the missing exponential improvement. Do not turn historical physical holonomy or phase terminology into a numerical claim without an explicit intertwiner.
