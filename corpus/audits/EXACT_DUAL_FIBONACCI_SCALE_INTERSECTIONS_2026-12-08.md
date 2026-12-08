# Dual Fibonacci scale intersections and smooth wedge-defect closure

2026-12-08 — follow-on to `EXACT_DUAL_FIBONACCI_SEED_INVERSE_2026-12-08.md` and `EXACT_FIBONACCI_WORD_INVERSE_CLOSURE_2026-12-08.md`. Reuse the original independent two-seed channels and the proven rectangle transport. This note introduces two exact necessary pruning constructions, a non-square wedge relation identity, and finite blind factor tests. No physical clock identification or improved general factoring complexity is claimed.

## 1. Partial rectangle coordinates and invariants

For independently seeded vectors `B=(b,a)` and `D=(d,c)` at consecutive Fibonacci scale `(r,s)`, define `p=rb+sa`, `q=rd+sc`, `x=bd`, `y=bc+ad`, `z=ac`, `w=bc-ad`. The known scalar product satisfies

    N=r²x+rs y+s²z,  Δ=y²-4xz=w².

The existing transport sends `(x,y,z,w)` to `(x-y+z,y-2x,x,-w)` while `(r,s)` advances to `(s,r+s)`. In particular Δ stays exactly invariant, including for arbitrary x,y,z. Testing the square condition at differently transported scales cannot add an independent congruence. Both independent seeds are retained; do not reset or normalize them at each scale.

Since gcd(r,s)=1 the two residue lanes determine `x0=N*r^-2 mod s`, `z0=N*s^-2 mod r`. With `y0=(N-r²x0-s²z0)/(rs)`, every integer solution of the linear readout has the unique form

    x=x0+s*k,   z=z0+r*l,   y=y0-r*k-s*l.

This is a two-dimensional lattice of partial rectangles. As before, start in the canonical positive bounded chart `0<=b,d<s`, `a=(p-rb)/s`, `c=(q-rd)/s`, choose largest consecutive r,s with r*s<=lo, and presume same factor bit width for the matched research inputs. All bounds in the earlier audit still apply. The solver never receives the true factor values. The unknowns k,l may describe non-rank-one rectangles; the exact original square and row/column gcd test is still needed.

## 2. Transported signed seed range intersections

Let `p<=q` (this fixes order of the input factors but not the wedge sign); assume lo<=p,q<=hi. Then

    p_min=max(lo,ceil(N/hi)), q_min=max(lo,ceil(N/floor(sqrt(N)))).

These follow directly from factor equality and order. Retain **both** normalized scalar ratios purely as a bounding coordinate (not replacement for original seed tags):

    t=b/p in [0,T], T=(s-1)/p_min,
    u=d/q in [0,U], U=(s-1)/q_min, T>=U>0.

At any transported scale, an integer row `g=(α,β)` of the seed transport matrix acts on B and D. The ratio of its first readout to p equals

    L_g(t)=(β+(sα-rβ)t)/s,

and similarly `L_g(u)` for D and q. Therefore the diagonal product at that scale is exactly

    Q_g=α²x+αβ y+β²z=N L_g(t)L_g(u).

For two transported rows g,h the mixed-product sum is

    Q_gh=2g0*h0*x+(g0*h1+g1*h0)*y+2g1*h1*z
        =N[L_g(t)L_h(u)+L_h(t)L_g(u)].

Each right side is bilinear in the two independent ratios. Its minimum and maximum on the ratio rectangle occur at its four corners: fix one variable and minimize or maximize the affine function at endpoints, then repeat for the other. Use exact rational endpoint evaluation, round lower up and upper down for integer products. This produces valid linear inequalities on x,y,z for both diagonal and mixed projections at each scale. Substituting k,l yields a strip `L<=A*k+B*l<=H`. For fixed k, intersect exact integer intervals in l; either a signed division with appropriate ceil/floor or a constant-row consistency test. These reject entire l blocks before any square testing. Test forward and backward six scales for inversion, eight scales for exact verification. This is not a claim that arbitrary repeated coordinate transformations create information. Strip bounds derive from the original two independent bounded seed components.

In the original chart x,z,y are nonnegative. At fixed k, Δ decreases as l grows wherever y>=0, since y decreases by s and z increases by r while x is fixed. Thus cut the remaining interval at the last integer l with Δ>=0 using exact binary search. This simple monotone cut is separated from geometric strip bounds in the benchmark.

## 3. Exact continuous two-ratio feasibility supersedes the linear-strip relaxation

There is a stronger analytical replacement for the large number of transported linear strips. Define the two ratio invariants

    X=x/N=t*u,  S=(2rx+sy)/N=t+u.

Their equality follows from the retained seed products: `2rx+sy=bq+dp`. The other rectangle coordinates are determined by X,S and the linear readout. For fixed X>=0, real t,u with `0<=t<=T`, `0<=u<=U` exist precisely when `0<=X<=TU` and

    if X<=U²:  2 sqrt(X) <= S <= T+X/T,
    if X> U²:  U+X/U <= S <= T+X/T.

For X>0, t ranges over `[X/U,T]` and u=X/t. The sum t+X/t has its minimum at sqrt(X) if that point lies in the interval, otherwise at the left endpoint; its maximum is at an endpoint, and the right endpoint's value is at least the left endpoint's because `(T-U)(1-X/(TU))>=0`. All intermediate sums occur by continuity. For X=0 one may take u=0 and t in [0,T]. This proves the exact continuous feasibility criterion, **not** exact integer seed feasibility. The square and gcd tests remain mandatory.

The lower square-root bound is equivalent to Δ>=0 for y>=0 and x,z>=0, because `(2rx+sy)^2-4Nx=s²Δ`. Translate the other bounds to exact integer l intervals by multiplying positive denominators; all comparisons use integer arithmetic. Specifically, write m=s-1, p0=p_min, q0=q_min, `A_l=2rx+sy(l)`. Then

    x*p0*q0 <= N*m²,
    m*p0*A_l <= N*m²+p0²*x,
    if x*q0²>N*m²: m*q0*A_l >= N*m²+q0²*x.

At fixed k, `A_l=A_0-s²l`, so only two signed interval comparisons are needed. This continuous feasible domain is contained in every transported linear strip of section 2. It retains both ratios, rather than independently bounding every component. The convex hull of the bilinear image is the hull of the four corner images; checking infinitely many linear support directions cannot exclude interior points of that hull. The nonlinear feasibility criterion can exclude some of those points. We explicitly test this as a stronger alternative to the transported-strip method, not additional independent data. Its cost is still linear in the number of enumerated k rows.

## 4. Phase tiles: exact modular rank-one feasibility of partial rows

For any positive modulus m, if Δ is a nonnegative integer square its residue belongs to `{v² mod m : v=0..m-1}`. Since x,y,z are affine in k,l, Δ mod m is exactly periodic in k,l modulo m. Compute a tile for each k phase containing the allowed l phases. Extend each tile as a periodic integer bit mask across the finite l window; use geometric repetition `(2^(m*reps)-1)/(2^m-1)` to copy nonoverlapping m-bit patterns. Intersect masks for the current k phase with the feasible l interval. This skips rejected cells rather than performing a square-root test on each. The implemented moduli are 64,9,25,7,11,13,17,19,23,29,31,37,41,43,47,53. They are chosen experimental residue moduli, not all native physical holonomies. A common modulus at all transported scales would repeat the same Δ criterion. The bitset route has effective word-parallel savings on finite widths but still scales with width of the k,l grid, and memory and work grow exponentially in factor bit width. It is not a 256-bit strategy on its own.

Final candidates satisfy exact square equality and parity, reconstruct both orientations of the two mixed terms via u=(y+w)/2, v=(y-w)/2, and use the four row/column gcd projections from the prior derivation. Every accepted result independently multiplies back to N.

## 5. Blind inversion results and ablations

`verification/iam_dual_fib_scale_intersection_2026_12_08.py` uses only declared factor bit widths and N. Exact verification: 21,600 transported-strip membership checks, 9,600 wedge residue identities, 600 continuous ratio interval memberships; true cases tested through 128-bit factors. Membership tests do not discover factors. For blind inversion, 12 fresh balanced semiprimes at 10,16,20,24,28,32 bits per factor (two each), and a separate 36-bit factor pair, were all recovered by both phase-only and scale+phase. The continuous ratio refinement was tested on seven of these same targets. Smaller targets were run against the prior rectangle scan and odd trial division as well. Raw results record all runs. Count `GEOMETRIC_SPAN` sums whole feasible row intervals up to and including the final row; it is a search domain count, not the number of cells visited before the final answer. `SQRT_TESTS` counts actual exact roots tested; setup wall time included, same host, single Python process, no significance claim from small timing differences.

| Target width | N | Phase s | Scale + phase s | Ratio + phase s | Phase roots | Scale roots | Ratio roots |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 48 | 172590685755799 | .0130 | .0134 | .0130 | 60 | 25 | 25 |
| 64 | 13449621708907590023 | .8116 | .6817 | .6231 | 29511 | 10052 | 9817 |
| 63 | 7788851909284410953 | .7620 | .9661 | .6988 | 29710 | 15816 | 14143 |
| 72 | 2675015928366988939297 | 5.0329 | 3.5186 | 3.4522 | 90071 | 52282 | 52023 |

For the 72-bit case, geometric span 5,384,343,533 -> 3,141,174,236 -> 3,126,014,187. Exact factors 48536548517 and 55113435341. The transported bounds remove cells, though not always total wall time; continuous ratio bound is stronger and avoids applying dozens of strips each row. Phase tiles are responsible for the very large reduction of square tests. The local existing independent reference relation engine factored the same 72-bit input in 0.030s wall time; this experiment improves the dual rectangle route, not the project-wide state of the art.

## 6. New bridge: non-square wedge defects are already modular square relations

The crucial identity holds for **every** integer rectangle satisfying the scalar linear readout, not only rank-one rectangles:

    A=2rx+sy,
    A²-s²Δ = 4xN.

Expansion cancels the y² term and collects `4x(r²x+rs y+s²z)=4xN`. If gcd(s,N)=1, let `h=A*s^-1 mod N`. Then

    h² = Δ mod N.

If gcd(s,N) is proper nontrivial, it already factors N. Thus a rejected non-square wedge candidate can nevertheless be a useful modular square relation. Factor the signed integer Δ over a bounded prime base; combine several relations whose total exponent parity vanishes. Multiply their h values modulo N to obtain H, and take the exact product of prime factors to half the combined exponents as V modulo N. Then `H²=V² mod N`, and gcd(H±V,N) may be proper divisors. Check both. Negative Δ requires a sign coordinate; zero Δ is handled separately. This is a quadratic-relation collection algorithm, not a novel proof of faster general factorization. The new contribution is the native dual-seed defect identity and its exact polynomial families.

At fixed scale choose x from the exact class `x0+s*k`, with x>0, z0 as before, and y0 linked to N. For l varying, `A=2rx+sy0-s²l`. Choose center l so A is just above floor(sqrt(4Nx)), then shift by integer j (decreasing l by j). This gives the polynomial family

    A_j=A+s²j,
    Δ_j=Δ_0+2Aj+s²j²,
    y_j=y+s j, z_j=z-r j.

Each has the same scalar N, and `A_j²-4Nx=s²Δ_j`. All can supply relations without pretending to be true factor rectangles. Their exact incremental evaluation uses additions of first and second differences. The families in the prototype use seven consecutive Fibonacci bases `(1,2)` through `(21,34)` and successive positive x in the prescribed residue class — these are **different rectangles**, not repeated transports of the same invariant defect. No claim of special smoothness from Fibonacci alone is made. For relation collection use the complete signed family rather than restrict to the true-factor seed domain: that restriction would unnecessarily throw away valid modular relations.

The sieve uses exact prime-power division at roots of Δ_j modulo each small prime. When the prime does not divide s, roots satisfy `A+s²j=±sqrt(4Nx) mod prime`. Handle the linear or identically zero degenerate polynomial separately for primes dividing s. Keep only fully smooth residues; recompute each signed factorization independently; every stored relation satisfies `h²≡Δ mod N`. Binary parity elimination maintains exact relation combinations, reconstructs H,V and checks the modular square before returning a factor. Duplicate `(min(h,N-h),Δ)` relations are skipped. This builds from scratch on the exact defect identity, but uses the ordinary square-relation principle and is not double-counted as an independent breakthrough over the previous relation collector.

## 7. Actual smooth-defect factoring tests

Run `python verification/iam_dual_fib_wedge_relations_2026_12_08.py` (append `--wide` for 96,128). 2,045 exact bridge witnesses through 512-bit target integers passed; these are relation identity tests, not blind 512-bit solves. Fresh wider fixtures use fixed seed 102401, same-width probable primes from deterministic SymPy nextprime fixtures, no true factor input to the solver. All output products checked exactly.

| Width | N | Seconds | Families | Smooth relations | Dependencies |
|---:|---:|---:|---:|---:|---:|
| 48 | 172590685755799 | .0140 | 22 | 62 | 5 |
| 64 | 13449621708907590023 | .0752 | 55 | 131 | 8 |
| 72 | 2675015928366988939297 | .1835 | 68 | 224 | 27 |
| 96 | 52771460146045056937934961809 | 3.1073 | 504 | 576 | 62 |
| 128 | 171810648958550768342940908412646075409 | 60.9957 | 4214 | 2005 | 243 |

128-bit factors: 15988908857084766871 and 10745614381460470679. 69,046,390 cells in the polynomial family intervals; exact factor verified, no factor seeds supplied. Timings include setup; Python prototype, no parallelism, full-smooth-only, no residual-prime graph. The local existing reference engine on the same 96-bit and 128-bit N took approximately 0.034s and 0.183s wall respectively. Thus the new wedge-defect relation route dramatically improves over exact-square search at wider widths, but is substantially slower than our existing specialized solver. No 256-bit blind run was attempted on the new branch; historical project-wide benchmark remains unchanged. The productive integration target is to feed these native defect families into the existing efficient relation machinery and measure true relation yield per evaluated address versus its standard families, not to claim a speedup by changing the input size or by verifying supplied factors.
