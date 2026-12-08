# Dual Fibonacci seed closure and reversible product-rectangle transport

2026-12-08 — correction and extension of the scalar inverse-word experiment.

Author's correction: **dual fib; there are two Fibonacci components, not one**. The earlier `EXACT_FIBONACCI_WORD_INVERSE_CLOSURE_2026-12-08.md` proved a valid scalar-word comparator (and a slow generic inverse solver), but `U` and its golden shadow `U*` are not two independent seeded Fibonacci components. Do not identify the two constructions. This note follows the prior `NATIVE_FIBONACCI_COORDINATE_AND_PRODUCT_STRING_CALCULUS_2026-11-10.md`, `NATIVE_CORRELATED_FIBONACCI_TOPS_2026-11-10.md`, and `STRING_GOLDEN_FIBONACCI_FULL_DERIVATIONS_PART_II_2026-11-11.md`; their seed placement, golden-pair product and invertibility theorems are reused, not rederived as novel results.

## 1. Both tagged components, both comparison closures

Use the original pair `S_n(a,b)=bF_(n-2)+aF_(n-1)φ`. The two seed coordinates are `b,a`, and their native weighted components are `[bF_(n-2),aF_(n-1)]`. They are not generally a normalized common φ-power orbit. Neither seed is forced by the other. Field conjugation can be applied after placement and is not the second seed.

For any two nonnegative integer golden pairs `[l0,l1]`, `[r0,r1]` and proposed product `[m0,m1]`, independently encode each of the six integer components as a canonical Fibonacci word. Denote the words of the left/right/product pairs by `U0,U1`, `V0,V1`, `W0,W1`. As in the previous checkpoint, use the formal Laurent reflection `A*(X)=A(-X^-1)`, `D(A)=A-A*`, `J=X+X^-1`, and `K=X²-X-1`.

The true **dual** residual has two components:

    H0 = D(U0)D(V0) + D(U1)D(V1) - J D(W0)
    H1 = D(U0)D(V1) + D(U1)D(V0) + D(U1)D(V1) - J D(W1).

The shared `D(U1)D(V1)` is not independently chosen in the two channels. Evaluation gives exactly five times the two golden-product component errors, since `D(W_n)(φ)=sqrt(5)n` and `J(φ)=sqrt(5)`. Thus the proposed pair is correct iff both residuals satisfy

    H0 = K C0, H1 = K C1

with finite integral Laurent carry words. Apply the already established reflection symmetry, bounded carry and exact local recovery theorems separately to H0 and H1. No new approximation is introduced. Each `Hj` can have a different local radius. The published scalar theorem remains valid as the single-component specialization; it is not the complete dual comparator. Independently corrupting m0 or m1 leaves the other residual identically valid, proving the implementation has not accidentally replaced the other channel by a conjugate readout.

**Input contract:** If a computation already supplies a two-component golden product, both target components are available. Scalar integer factorization N=pq supplies only one scalar readout. One must explicitly define a lift and constrain its additional coordinates, not assert two independently observed golden output values from N. The next sections test a particular scalar readout of the original two-seed geometry; this is a new experimental chart, not claimed to be the only possible native lift.

## 2. Explicit two-seed scalar factor chart

Let `r=F_(n-2)`, `s=F_(n-1)`, with r,s positive consecutive Fibonacci numbers and s>=2. Use the scalar readout `p=rb+sa`, `q=rd+sc`, while retaining the actual native golden pairs `[rb,sa]`, `[rd,sc]` separately. This readout is NOT golden evaluation and is not a ring homomorphism. The chart is possible because gcd(r,s)=1. A unique choice for any integer p with `0<=b<s` is

    b = p*r^(-1) mod s,  a=(p-rb)/s.

Likewise for q with d,c. Choosing r*s<=lower bound of positive p,q gives nonnegative a,c, and allows p,q to be represented by two (typically smaller) independent seed values. The canonical bound on b only fixes the chart gauge; it does not make a conjugate of a.

Keep **all four** products as the rank-one seed rectangle

    M = [b,a]^T [d,c] = [[x,u],[v,z]]
    x=bd, u=bc, v=ad, z=ac,
    y=u+v, w=u-v.

Shared rank-one closure and the two native weighted product components are

    x*z=u*v,      y²-4xz=w²,
    P0 = r² x+s² z,
    P1 = rs y+s² z.

Scalar multiplication is the symmetric quadratic readout

    N = (r,s) M (r,s)^T = r² x+rs y+s² z = P0+P1-s² z.

The term s² z must be retained. This last identity is the link between the scalar target and the four product lanes, not an identification of scalar and golden multiplication. In particular the mixed terms are not inferred from either diagonal term. The signed wedge w is the determinant of the two seed vectors (up to the stated orientation); it retains mixed-term orientation even when y alone would lose it.

## 3. Two exact native residue projections and blind inverse

Reduce the scalar readout modulo each respective base component. Since gcd(r,s)=1 we get two residue lanes:

    x = N*(r²)^(-1) mod s,
    z = N*(s²)^(-1) mod r.

For integer lifts of x,z in their respective congruence classes define `y=(N-r²x-s²z)/(rs)`: it is exactly integral by the two coprime congruences. Any valid rectangle must have nonnegative discriminant `delta=y²-4xz`, exact integer square root w (either sign), and y and w of the same parity. Set `u=(y+w)/2`, `v=(y-w)/2`, then det M=0 and the scalar readout is exact. Both possibilities of w exchange u,v, corresponding to transpose; check all row and column projections as below, so a single sqrt sign suffices for this scalar problem.

The row projections `rx+su`, `rv+sz` are `bq`, `aq` on an actual factor seed rectangle; the column projections `rx+sv`, `ru+sz` are `dp`, `cp`. Thus gcd of N with a nonzero row or column projection gives a divisor; if p,q are primes and the nonzero seed multiplier is less than the appropriate prime, the gcd is exactly the other prime. Always check for a nontrivial divisor and exact integer product. A rank-one rectangle without an integral bounded seed split, or with trivial gcd, need not be a factor witness; no solution is accepted merely because the discriminant is square.

For balanced n-bit factors, set lo=2^(n-1), hi=2^n-1; choose the largest consecutive Fibonacci pair r,s with r*s<=lo. Choose 0<=b,d<s and use

    amin=ceil((lo-r(s-1))/s), amax=floor(hi/s),
    0<=x<=(s-1)², amin²<=z<=amax².

All true prime factor seed rectangles fit these bounds with a,c positive and all four seeds smaller than their corresponding factor. Search only x,z in the respective congruence classes, truncate z by nonnegative y, test the discriminant, parity and gcd row/column projections. This is a finite complete search for the prescribed balanced prime domain. It uses N and a factor width bound, not factor digits. It does not improve general factoring complexity: r,s have size on the order of sqrt(p); the two-dimensional lift count can be on the order of p. Compared with a direct trial divisor scan this naive product-rectangle scan has more arithmetic per candidate as well. The modular projections are genuine necessary constraints but do not add independent information to N.

## 4. Native dual scale transport, without rechoosing seeds

Let `f=(r,s)^T` be the scale coefficients and `B=(b,a)^T`, `D=(d,c)^T` the two seed vectors. Advance the Fibonacci basis by the existing integer shift `T=[[0,1],[1,1]]`, so `f'=Tf=(s,r+s)^T`. To preserve both scalar readouts, transport the seeds **contragrediently**, `B'=T^(-T)B=(a-b,b)^T`, `D'=T^(-T)D=(c-d,d)^T`. Indeed `f'^T B'=f^T B` and similarly for D. The signed seed components are retained; there is no fresh normalization or canonical gauge reset. This exact reversible transport is a computation of the product rectangle, not a claim that the physical h30 quaternion clock equals T.

The new product-rectangle scale law follows directly from `M'=T^(-T) M T^-1`:

    x' = x-y+z,
    y' = y-2x,
    z' = x,
    w' = -w.

The inverse map is `(x,y,z,w) -> (z,y+2z,x+y+z,-w)`. It preserves N and `y²-4xz=w²` at each advanced basis. Crucially, **the signed wedge alternates sign and its magnitude is invariant across every transported scale**. The two residue projections remain valid at each new consecutive Fibonacci pair. These projections are implied by the full scalar equality, but may constrain earlier partial search states. The initial positivity/bounded seed chart is not maintained by this shift; one must either carry signed seeds or track every explicit gauge change. Gauge resets independently on each seed alter the wedge, so do not claim invariant wedge through a reset.

This is the dual scale-lift law to use in subsequent search experiments, rather than rerunning an independently chosen one-word inverse on each scale. It requires only additions, subtractions, a doubling, and a sign flip on the rectangle readout once initial products are available.

## 5. Exact verification and limitations

`python verification/iam_dual_fib_seed_inverse_2026_12_08.py` imports the earlier exact integer comparator and uses SymPy only to generate deterministic probable-prime benchmark fixtures. Results:

- 600 independent dual seed product and projection checks, through 128-bit factors.
- 36,000 reversible scale transport steps (30 forward and 30 backward for each of 600 input pairs), signed wedge, two residue projections and entire seed/product state preserved as specified; perfect exact reconstruction at the original scale.
- 96 independent local carry lane closures at component input widths up to 128 bits, 96 isolated component-corruption rejections, largest observed radius 15 (31 sites; not universally one h30 window).
- 16 fresh balanced odd semiprimes factored blind with the dual rectangle solver (6,8,10,12,16 bits per factor, three each; 20 bits per factor, one). All returned exact factors matched an independent odd trial divisor control. Each test found one square-closure candidate before returning a valid gcd. The largest input was 470124701153 (39 bits), factors 633739 and 741827; 501361 rectangles, about 0.24 seconds, versus 54726 trial divisions, about 0.003 seconds. This is an empirical negative performance result, not the 256-bit factoring breakthrough. The 256-bit-size tests are product/closure witnesses, not 256-bit blind inversions.

The correction is significant for native representation and scale transport, but we have not demonstrated that the new local/dual constraints collapse a general factor search. The next test must exploit **intersecting constraints from transported signed seed states** on partially assigned rectangles without separately resampling them; compare real search work to a conventional matched control and to the established factoring implementation.
