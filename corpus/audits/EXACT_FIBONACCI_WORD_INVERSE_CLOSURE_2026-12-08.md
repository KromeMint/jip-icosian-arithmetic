# Exact inverse Fibonacci word closure: reflected product rectangles and local carries

2026-12-08 — new mathematical checkpoint, with matched negative performance result.

## Scope and prior work (do not rederive)

This extends, rather than replaces, the November Fibonacci corpus:

- `NATIVE_FIBONACCI_COORDINATE_AND_PRODUCT_STRING_CALCULUS_2026-11-10.md`: two-seed coordinate, `T`, integer pair product and norm, primitive integer address tree, exact evaluation kernel `X²-X-1`, ordered product String recurrences.
- `NATIVE_CORRELATED_FIBONACCI_TOPS_2026-11-10.md`, `NATIVE_FIBONACCI_WORD_TRACE_AND_SPINOR_CALCULUS_2026-11-10.md`, `NATIVE_FIBONACCI_TRACE_FIBER_HOLONOMY_2026-11-10.md`: typed Galois, inverse, antipode, transport and word/trace distinctions. These are not arbitrary scalar inverse algorithms.
- `STRING_MATHEMATICS_GOLDEN_FIBONACCI_SYNTHESIS_2026-11-11.md`, `STRING_GOLDEN_FIBONACCI_FULL_DERIVATIONS_PART_II_2026-11-11.md`, `STRING_HOLONOMY_PART_III_FIBONACCI_NIELSEN_2026-11-11.md`: signed carrying, comparator kernel, mode/symmetric product proofs, nonclosure boundaries and exact holonomy claims.
- `CLOCK_STRING_RECURRENCE_AND_GALOIS_PAIR_2026-11-11.md`: the literally implemented two-sided clock `C=L_g5 R_g6` has characteristic polynomial `f=X⁴+φ(X³+X²+X)+1`, with its conjugate giving `f f^sigma=Phi_30`. The prior proof chain is `CLOCK_INVARIANT_TWO_PLANES_AND_GOLDEN_QUARTIC_2026-11-11.md` and `GALOIS_SHADOW_CLOCK_CYCLOTOMIC30_2026-11-11.md`. The physical clock is not assumed identical to the formal Fibonacci power shift.
- `EXACT_GOLDEN_PRIME_WORD_RAYS_2026-12-08.md`: canonical nonadjacent Fibonacci word, exact golden lift, h30 winding fold and paired sum/difference digit rectangle. The scalar N determines neither constituent projection independently.

The new result is a bounded, reflected, locally recoverable **inverse product constraint**, with exact necessary and sufficient closure. This is not a new general factoring complexity bound.

## 1. The product rectangle as a single reflected residual

Let `K(X)=X²-X-1`, `φ²=φ+1`, `ψ=1-φ=-φ^-1`. Use finite integer Laurent polynomials, with involution `A*(X)=A(-X^-1)`. The star is an algebraic substitution, not quaternion inversion, the carrier antipode, or a temporal clock step.

For `n>=0`, the canonical finite word `W_n=sum_(i>=2) w_i X^i` has binary digits with no consecutive ones and `n=sum w_i F_i`. Thus `(W_n-W_n*)(φ)=(φ-ψ)n`. Set `U=W_p`, `V=W_q`, `W=W_N`. Define

    H=(U-U*)(V-V*)-(X+X^-1)(W-W*).

Since `φ+φ^-1=φ-ψ` and `(φ-ψ)^2=5`,

    H(φ)=5(pq-N).

Each digit product `t_ij=u_i v_j` contributes exactly four signed coefficients:

    X^(i+j) + (-1)^(i+j) X^(-i-j)
    - (-1)^j X^(i-j) - (-1)^i X^(j-i).

All four entries are governed by the **same** rectangle cell. No independently observed sum/difference projections are invented. All target coefficients are constructed directly from the known W; they are small integers. The rectangle is rank at most one, and for nonzero p and q has rank exactly one.

The whole residual obeys `H*=H`, because each parenthesized difference and `X+X^-1` is anti-invariant. Equivalently `h_-k=(-1)^k h_k`. In particular, the target coefficient at positive index k is `w_(k-1)+w_(k+1)` (digits outside support zero), and at index 0 it is zero.

## 2. Exact local closure and a single central obstruction

The established monic evaluation kernel extends to finite Laurent polynomials by multiplying by a sufficiently large power of X (a unit at φ). Therefore

    pq=N  iff  H=K C for finite C in Z[X,X^-1].

The coefficient identity is **local**:

    h_i = c_(i-2)-c_(i-1)-c_i.

If H is supported on [-S,S], S>=2, the unique finite quotient when divisible is supported in [-S,S-2]. `K*=-X^-2 K`, so `H*=H` implies `C*=-X² C`. Equivalently

    c_(-i-2)=(-1)^(i+1)c_i.

Only coefficients indexed -1 through S-2 are independent. The center -1 is unconstrained by reflection. Define the candidate even when H is not divisible by setting c_S=c_(S-1)=0 and recursively setting

    c_(k-2) = h_k+c_(k-1)+c_k,  k=S,...,1.

Reflect the computed coefficients according to the preceding identity and use zero outside support. Then K C agrees with H at all nonzero indices (positive by construction, negative by symmetry), while their difference at zero is

    obstruction = h_0 + 2c_0 + c_-1.

By evaluating at φ, the **obstruction is exactly 5(pq-N)**, not just an empirical match. Divisibility holds precisely when this obstruction is zero. False words may have enormous values from this serial recursion; the bounded result below specifically refers to valid closure.

Worked test: p=13=F_7, q=19=F_7+F_5+F_2, N=247=F_13+F_7+F_2. The nonzero independent carries are `c_-1=-2, c_1=-1, c_5=1, c_7=1`. Here `h_0=2`, `c_0=0`, and the obstruction is exactly zero. No scalar approximation occurs.

## 3. Uniform bounded carry theorem

Write `B=max_i |h_i|`. On the unit circle (and on the annulus |ψ|<|X|<φ), the inverse polynomial has an absolutely summable Laurent expansion

    1/K(X) = (1/sqrt(5)) [1/(X-φ) - 1/(X-ψ)].

Expand the first denominator in nonnegative powers of X and the second in negative powers of X. The coefficients are

    g_j = -φ^(-j-1)/sqrt(5), j>=0;
    g_j = -ψ^(-j-1)/sqrt(5), j<=-1.

The ℓ1 norm is exactly `(φ+φ²)/sqrt(5)=φ³/sqrt(5)<2`. For a divisible finite H, the unique quotient is the convolution `c_i=sum_j g_j h_(i-j)`. Absolute convergence and the norm give

    |c_i| <= B φ³/sqrt(5) <= 2 B.

Thus it suffices to search integer carries in [-2B,2B], or use a safe word-length-dependent upper bound for B before knowing the factors. Each nonnegative index receives O(m) contributions from a rectangle with both dimensions O(m), where m is the factor word length; all target coefficients are at most 2. Hence B=O(m) and carry register width is O(log m), while the number of independent carry sites is O(m). The digit rectangle itself is O(m²), and finding its rank-one binary entries is still a combinatorial problem. No reduction of the unknown information by a scalar-to-word bijection is asserted.

## 4. Finite-radius exact recovery: distributed local verification

Set `r=2/3`, so `φ^-1=|ψ|<r` and `1/sqrt(5)<1/2`. Truncate the inverse convolution to `-R<=j<=R`. The total omitted absolute contribution is strictly bounded by

    (B/2) [r^(R+2)/(1-r)+r^R/(1-r)] < 3 B r^R.

Choose the smallest nonnegative R with `6 B 2^R < 3^R` for B>0. The error is less than 1/2. Therefore **if H is divisible**, each carry is exactly the nearest integer to the finite convolution. This is an independent local recovery at every site, reading at most 2R+1 nearby coefficients, with R=O(log B). H=0 simply uses C=0. For an arbitrary residual the rounded candidate is NOT presumed to give a valid quotient: multiply by K and check every coefficient. The procedure is an exact decision test because any valid quotient is recovered, and any accepted quotient certifies divisibility.

The verifier represents `5g_j` as exact integer golden pairs, using `sqrt(5)=2φ-1`. The weighted sum equals `(a+bφ)/5` with integers a,b. Exact nearest-integer rounding uses

    floor((2a+b+b sqrt(5)+5)/10).

Compute the floor of `b sqrt(5)` by integer square root of `5b²` (for b<0 use `-isqrt(5b²)-1`); integer division by 10 then gives the same floor. No floating-point evaluation or numerical tolerance is involved. This is a parallel local certificate recovery rule, not a faster serial algorithm than the already-linear quotient recurrence or a method that discovers factor words by itself.

## 5. Link to the existing native clock and the previous ray calculation

The November clock theorem already proves the actual quartic and its Galois partner. Let `t=X+X^-1` for nonzero X. Direct division of that **existing** native characteristic polynomial by X² gives

    X^-2 f(X) = t² + φ t + φ - 2 = g_phi(t).

Conjugating the coefficients gives `g_psi`. Their product is exactly

    g_phi(t) g_psi(t) = t^4+t³-4t²-4t+1.

This is the real trace quartic used for prime rays in the previous checkpoint, now explicitly identified as the real trace of the prior implemented clock/shadow polynomials. The quadratic discriminants `9-3φ` and `9-3ψ` multiply to 45. This bridge does not identify the formal index X in the Fibonacci word stencil with the physical clock action or make h30 closure true for arbitrary Fibonacci power words. The earlier formal residue/winding fold remains reversible and exact, and can be applied to the Laurent residual after an explicit index shift; the finite-radius inverse result here offers a separate possible way to partition the comparisons. The observed 27-position window fits in 30 consecutive address sites, but the proved worst-case radius is logarithmic in B, not uniformly bounded by 14 or 15. Negative indices and phase-wrap boundary state must be retained.

## 6. Exact tests and actual inversion experiments

Run `python verification/iam_fibonacci_word_inverse_2026_12_08.py` or append `--bench --seconds 3 --trials 2` (SciPy 1.17.0, SymPy for deterministic nextprime fixture generation). Seeded tests use ordinary arbitrary integers for closure and fresh synthetic primes for actual inversion. All recovered factor candidates are checked in Python exact integers; the generic MILP solver itself uses floating numeric internals, so solver timeouts and infeasibility are not exact arithmetic certificates.

- 6,520 true products (all 1..80 pairs plus 20 samples at each of six widths through 256 bits), 240 false targets. Serial obstruction equaled 5(pq-N), local recovered carry matched the reflected quotient for every true product, and no false target passed the exact stencil. Maximum observed carry/residual ratio 3/2; maximum local radius 13.
- Separate fresh balanced 256-bit prime product: factors' word lengths 184,184; B=27; largest independent |carry|=23; 357 nonzero independent carries; radius R=13, 27 positions. Factors are supplied to this certificate test, **not recovered** by it. No factoring speed is implied.

For the blind inverse experiment, impose identical known factor bit lengths (balanced), odd parity, ascending numerical order, t_ij binary AND constraints, and exact positional product constraints. Golden adds the nonconsecutive rule and bounded reflected local carry rows. Binary uses ordinary base-2 column carries. Both use the same zero-objective feasibility solver, same deterministic semiprimes and cap; neither receives factor digits or calls a factoring routine. Numerical bit-length/order rows are restricted to the small test range, not claimed to be an exact floating MILP formulation for 256 bits. The product rows use small coefficients.

| Factor width each | Product widths | Golden solved / 2 | Binary solved / 2 |
|---|---|---:|---:|
| 5 | 10,10 | 2 | 2 |
| 6 | 12,12 | 2 | 2 |
| 8 | 15,15 | 2 | 2 |
| 10 | 20,19 | 1 | 2 |
| 12 | 24,23 | 0 | 2 |
| Total | | 7 | 10 |

Every returned solution was validated. The golden model was slower on every matched solved case, and missed three cases the binary model solved within one second. The golden alphabet is longer at equal numeric width and the rectangle and linking constraints are larger (e.g. 361 vs 191 variables at 12-bit factor width). These tests reject the claim that merely giving a generic solver the two geometric projections improves factor search. Do not extrapolate this tiny benchmark to a claim of comparative asymptotic complexity. The result is a new exact compiler/certificate and an explicit failed naive inversion strategy, not a competitive prime factoring method.

## 7. Next research boundary

Use the bounded local reciprocal stencil to design **partial-word** propagation: apply local closure bounds to only those residual strips constrained by assigned digit blocks, and learn cuts on shared rank-one rectangle cells before choosing additional digits. Explore folding signed address strips and winding layers without discarding wrap boundary conditions. Such a solver must show that local constraints actually exclude branches early on unseen semiprimes, compare against the identical binary control, and then compare against the current real factoring implementation. A factorization speed gain is not licensed by the present theorem or by the fact that a given 256-bit closure needs only small local carries.
