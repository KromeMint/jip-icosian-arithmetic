# Nonredundant dual Fibonacci relation closure and exact rectangle compilation

2026-12-08 — continuation of `EXACT_DUAL_FIBONACCI_SEED_INVERSE_2026-12-08.md` and `EXACT_DUAL_FIBONACCI_SCALE_INTERSECTIONS_2026-12-08.md`. The author's instruction is to integrate the dual defect families with the existing relation machinery while minding redundancy. Reuse the previously proved signed seed transport; do not count copies of the same relation as independent. This note separates exact identities, a safe relation quotient, the experimental added-family route, and the nonredundant compiler of the existing optimized polynomial families. No new asymptotic factoring claim is made.

## 1. Family-address quotient: remove the redundant seed lift

Retain independently seeded rectangle `R=(x,y,z)` with the scalar readout and signed wedge defect

    N=r²x+rs y+s²z,    Δ=y²-4xz,
    A=2rx+sy,          A²-s²Δ=4xN.

Here r,s are coprime Fibonacci scale coefficients. For fixed x choose the necessary congruence `r²x≡N mod s`. From the exact linear readout, `r A=N+r²x-s²z`. Thus the complete allowed numerator phase is

    A ≡ r*x+N*r^-1 (mod s²).

This is the same phase as the earlier z0,y0 calculation, but does not require reconstructing them solely to calculate A mod s². Conversely if this phase holds and `r²x≡N mod s`, set `y=(A-2rx)/s`, `z=(N+r²x-rA)/s²`; both are integers and they satisfy the readout. The square relation follows directly from `(r*x-N/r)^2≡0 mod s²`. The notation `N/r` here means modular multiplication by the inverse of r, not rational floor division.

For any integer t set `r'=r+t*s`. Modulo s² its inverse is `r^-1-t*s*r^-2`; the change in the phase is `t*s*(x-N*r^-2)≡0 mod s²`. Thus the entire gauge lift r→r+ts has exactly the same numerator address progression. The reflected r→-r has the negated numerator phase. The quotient uses coprimality and the actual congruence, not approximate phase equality.

For a fixed x,s, numerator A advances by s². The resulting quadratic `Δ(j)=s²j²+2A j+C` with `C=(A²-4Nx)/s²` is an ordinary square-denominator quadratic relation family for target `4Nx`. The fact that it occurs in native dual coordinates does not make it an independent family if another generator already enumerates that same polynomial. For the finite window j∈[-M,M-1], reflection b→a-b, j→-j-1 gives exactly the same squared numerator addresses for `a=s²` (or any existing leading coefficient a). The integrated implementation keys families by target, leading coefficient, and `min(b,a-b)`. It skips only identical finite windows up to reflection. Do not skip all partially overlapping windows merely because they have the same congruence: their outer intervals can contain distinct addresses, and a prior heuristic sieve miss is not an exact negative certificate.

Transporting the same rectangle forward or backward in scale preserves Δ exactly. No additional residue constraint or independent parity row follows from recomputing that same invariant at a new scale.

## 2. Relation quotient: squarefree kernel and normalized modular orientation

Let an exact accepted signed relation have integer defect `D=d*q²`, where q>0 and d is signed squarefree, including the sign lane. Its modular readout is `H²≡D (mod N)`. The full decomposition includes residual-prime endpoints (not only small factor-base primes). If q is a unit modulo N, set `h=H*q^-1 mod N`; then `h²≡d mod N`. The true normalized signature is

    (d, h up to sign).

Two decompositions of the same d are compared without modular inversion, using cross-products

    X=H1*q2 mod N, Y=H2*q1 mod N.

Their squares agree modulo N. If q1,q2 and the corresponding normalized readouts are units and `X≡±Y mod N`, the relations differ only by invertible square scaling and a sign. Either one can replace the other in any parity dependency without adding an independent closure. Including both is equivalent to multiplying the normalized square equality by the trivial square d²; because d is a unit, that pair cannot add a nontrivial factor. It is safe to retain one representative.

If `X` and `Y` are **not** congruent up to sign, but their squares agree, `N | (X-Y)(X+Y)`. Neither term is divisible by N, so each corresponding gcd is proper and nontrivial. For a product of two distinct odd primes the two gcds recover the complementary factors. An identical squarefree parity row is therefore not always a duplicate; it can be the final orientation witness. If a square part or cross-readout is nonunit, first test its gcd with N. If no proper divisor is recovered, do not apply the unit-only duplicate theorem: retain the exceptional relation.

Use an exact parity vector of all prime valuations modulo two, merging repeated valuations (including both residual lanes), with sign represented by a distinguished lane. The implementation XORs stable 64-bit prime hashes only to locate possible equals; a hash collision is never sufficient grounds for rejection. All candidate equality hits recompute the exact signed parity vector and perform the exact cross-product test. No collision can discard a distinct kernel. The residual graph and high-prime-first elimination are left unchanged behind this guard; duplicates are rejected before entering them.

A further geometric equivalence is available even without factoring the defect: if `x=d*v²`, write `g=gcd(A,v)`, `A=g*a`, `v=g*b`, gcd(a,b)=1. Then

    s²Δ = g²*(a²-4Nd*b²).

The canonical rational address `(d, |a|, b)` labels the square-equivalent numerator relation, provided the removed factors are units mod N. This describes overlaps across different scales/denominators and square-scaled multipliers. We did not use it as a blanket pre-sieve skip rule, because overlapping intervals and heuristic threshold misses need care. The implemented exact signature guard applies after a candidate has been certified and before graph insertion.

## 3. Compile the existing optimized families into dual seed geometry

The independent discovery from the redundancy audit is that the optimized relation engine's polynomial family already fits the dual seed rectangle exactly. Let its multiplier be k, `K=kN`, leading coefficient a>0, modular root b with `a | b²-K`. Its integer address and quadratic are

    H_j=a*j+b,
    Q_j=(H_j²-kN)/a=a*j²+2b*j+(b²-kN)/a.

Start at Fibonacci basis `(r,s)=(1,1)` (two adjacent 1s). Define a signed rectangle origin and step

    R0 = (k, 2b-2k, N-2b+k),
    V  = (0, 2a, -2a),
    R_j=R0+j V.

These are partial product rectangles, not claimed to be actual nonnegative factor seeds. The full scalar readout of R_j is `N` and that of V is zero. Its numerator `A_j=2x_j+y_j=2H_j`. Expansion gives

    Δ(R_j)=4(H_j²-kN)=4a Q_j.

In coefficient form use `D(R)=y²-4xz` and the bilinear cross term

    L(R,V)=2 y*v_y - 4(x*v_z+v_x*z).

The constant, linear, quadratic coefficients of `Δ(R0+jV)` are `D(R0)`, `L(R0,V)`, `D(V)` respectively. Dividing by `4a` gives exactly `(b²-kN)/a`, `2b`, `a`. The factor 4 is a known square, not a new parity lane. If a itself is square, remove its known square part in the normalized root; otherwise keep its prime valuation tags as the existing smooth-a engine already does.

Both R0 and V use the same established Fibonacci scale transport `(x,y,z)->(x-y+z,y-2x,x)` while `(r,s)->(s,r+s)`. Since the transport is linear, it acts on the entire address family. It preserves all three defect coefficients: constant and quadratic by invariance of D; the mixed coefficient by applying D to R0+V and subtracting the individual defects. It preserves scalar readout N for the origin and zero for the step. Thus we can generate the same polynomial through a dual seed geometry at any retained scale without a second family search. This is exact compilation of the prior algorithm, **not** a new independent factoring method. The smooth-a parameter and CRT root selection remain those of the existing engine; they are not claimed to arise automatically from the physical quaternion clock.

The compiled experimental engine calculates the constant from the dual rectangle, checks all three coefficients and the existing exact divisibility, and sends the resulting polynomial into the unchanged sieve and closure machinery. It does not walk multiple scale copies at runtime. The scale verification independently reconstructs the transported family through 30 successive Fibonacci bases. This is the nonredundant integration route rather than merely running the earlier slower wedge solver alongside the fast engine.

## 4. Independent verification

Run `python verification/iam_dual_fib_noredundancy_2026_12_08.py`:

- 2,500 family residue quotient and reflected gauge checks through 512-bit target integers;
- 15,000 transported polynomial coefficient identities through 512-bit target integers (500 cases × 30 scales);
- 892 exact square-scaled or sign-reflected duplicate checks;
- 446 examples with equal signed squarefree kernel and distinct normalized modular orientations, where both gcds recover the planted small primes.

These latter fixtures are proof witnesses, not blind large integer factoring benchmarks. The integrated C++ test independently exercises duplicate removal, reflected duplicates, nontrivial modular orientation, parity cancellation across residual endpoints, and 15,000 scale coefficient identities. Every accepted raw relation checks its exact modular square congruence; every returned factor is independently multiplied back to N. The experimental extra-family mode keeps a shared all-prime base because varying x changes the splitting set; that additional width is a real cost. The compiled mode retains the original fixed-multiplier factor base and does not add families.

## 5. Matched integration results and negative ablation

Fresh independent balanced probable-prime pairs were generated at exact widths 96, 128, 160, 192, 224, 256 by fixed fixture seeds. Solvers received only N and common numerical configuration, not true factors. All successful outputs and modular square witnesses were verified exactly. The original engine was separately run on every same input. Single worker at 96 and 128 bits; 2 at 160, 4 at 192, 8 at 224 and 256. Wall times below include setup and subprocess overhead; concurrent scheduling and ordinary load variance affect comparisons. The test inputs are not deliberately close, smooth, or specially structured. Source and detailed logs of the compute implementation are preserved in its own repository.

| Target | Existing wall s | Dedup only wall s | Mixed families wall s | Compiled dual wall s | Mixed duplicates | Compiled duplicates |
|---:|---:|---:|---:|---:|---:|---:|
| 96 | 0.036 | 0.033 | 0.031 | 0.034 | 21 | 0 |
| 128 | 0.149 | 0.156 | 0.146 | 0.158 | 38 | 0 |
| 160 | 0.327 | 0.296 | 0.402 | 0.282 | 50 | 0 |
| 192 | 1.254 | 1.364 | 2.155 | 1.512 | 92 | 0 |
| 224 | 8.143 | 8.292 | 18.167 | 9.556 | 348 | 0 |
| 256 | 132.878 | not run | not run | 136.667 | not run | 0 |

The initial pure extra-family branch (prior to the faster lookup/phase quotient) factored 96, 128 and 160 bits in 0.082, 0.716, 6.265 s. Its accepted relation counts 4392,16310,23504 included 374,1533,1972 provably square-equivalent duplicates respectively. At 192 it reached the fixed 30,000-family cap in 22.565 s, with 40,948 accepted, 3,051 duplicates, and no factor. This is an allocation exhaustion, not proof that it cannot factor 192 bits. Mixed families recovered 224 bits but were substantially slower than the original. No extra-family mode was run at 256 because the observed penalty and larger common factor base offered no demonstrated advantage. The compiled mode does not add families and gives essentially the same coefficient and address work. The small timing differences are not enough to establish an improvement; the demanding 256-bit compiled run was approximately 2.85% slower on this one input. We do not replace the faster established default with the slower added-family route.

### Fresh 256-bit witness

    N = 91141801394037795707729180007166492276087742672266179984451922493919393579807
    p = 282018420312053348060662391622770767721
    q = 323176767294807918780492388808444042567

Both independent runs factored the exact same N with the same parameters and eight workers. Existing engine: 238,511 scheduled polynomials, 258,653 raw accepted relations, 31,846 closed rows, 5 dependencies. Compiled dual: 238,444 scheduled polynomials, 258,562 unique raw relations, 31,849 closed rows, 2 dependencies, zero family duplicates and zero kernel duplicates. The nondeterministic order of parallel collection explains minor count differences; this is not a claim that the compiled mapping generated different mathematical families or more useful dependencies systematically. The result shows lossless native integration at the previous width record, not a new width record or a factoring speed breakthrough. Exact product checks and the stored modular square witnesses validate both factors. The existing engine already avoided duplicate relationships effectively; adding a new search simply because a second mathematical description is available proved unnecessary.

The final source additionally tests forced hash collisions and includes explicit nonunit cross-readout gcd safeguards. The synthetic balanced input factors all exceed the small and residual-prime bounds, so all accepted parity normalizations in these runs are unit cases; the guard cannot affect those results. Timing logs were collected before the final defensive guard and single-expression caching cleanup; no ambiguous results were accepted. The standalone compiler theorem and edge case harness were independently executed on the final guard implementation. No production entry point has been changed.
