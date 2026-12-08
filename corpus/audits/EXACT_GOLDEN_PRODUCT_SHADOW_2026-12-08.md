# Golden scaling: dual product trace, canonical shadow closure, and exact phase tiles
2026-12-08 — IAM research continuation.

The user's direction was to look at the two Fibonacci components through the actual phi/psi scaling identities, and to mind redundancy. This note reuses the November native Fibonacci coordinate/ordered-product calculus, the December canonical word lift in EXACT_GOLDEN_PRIME_WORD_RAYS_2026-12-08.md, and the dual seed rectangle in EXACT_DUAL_FIBONACCI_SEED_INVERSE_2026-12-08.md. The unit identities and the three-mode recurrence are already established; the new results here concern the particular inverse product geometry, the closed canonical shadow strip, and a block-compiled exact inverse. No named theorem is needed in the derivations. No identification with an unproved physical clock is made.

## 1. The two independent seeds and the two reciprocal modes
Write [a,b]=a+b phi, psi=1-phi=-1/phi, sigma([a,b])=[a+b,-b]. The unit power [F_(m-1),F_m] has the two evaluations phi^m and psi^m. Multiplication by phi expands one embedding and contracts the other, and has norm -1. The seed pair itself is not the conjugate pair; two independently seeded Strings remain independent.

Take the earlier scalar chart f=(F_m,F_(m+1)), seeds U=[b,a], V=[d,c] and scalar outputs p=f dot (b,a), q=f dot (d,c), N=pq. The product rectangle has x=bd, y=bc+ad, z=ac and signed wedge w=bc-ad. In *unweighted seed product* coordinates put

    P=[x+z,y+z]
    I=2x+y-2z = Tr(U sigma(V))
    Delta=y²-4xz.

Here Tr([a,b])=2a+b, Norm([a,b])=a²+ab-b². Direct expansion, valid even for an arbitrary partial rectangle, gives

    I²-4 Norm(P)=5 Delta.

The transformation (x,y,z) -> (P0,P1,I) has index 5: its inverse is z=(2P0+P1-I)/5, x=P0-z, y=P1-z. Enforce integrality; this is not a freely enlarged state space. The signed w still needs separate retention.

Advancing f by one Fibonacci step and transporting both seeds inversely multiplies U,V by phi^-1. Thus P -> phi^-2 P, I -> -I, w -> -w. These are the three product modes in the earlier recurrence, here separated for the actual inverse rectangle. Define the invariantly aligned product

    Z=phi^(2m) P=[A,B].
    J=(-1)^m I.

This keeps both seed scales; it is not a re-normalization of either seed. Indeed Y=phi^m U and W=phi^m V have second coefficients p,q. Then Z=YW and

    Tr(Z)-J = (Y-sigma(Y))(W-sigma(W)) = 5N.
    5 Delta = J² - 4 Norm(Z).

The first equation is also an identity for an arbitrary partial rectangle with the prescribed scalar readout. Eliminating J using the first equation and 4 Norm(Z)=Tr(Z)²-5B² yields

    Delta = B²-2N Tr(Z)+5N²
          = (B-N)²-4N(A-N).

Since Tr(Z)=2A+B, the scalar constraint now takes this simple exact trace form. At a true rank-one rectangle write Y=[alpha,p], W=[beta,q]. Then A-N=alpha beta, B-N=alpha q+beta p, and the signed mixed difference in the aligned chart is alpha q-beta p (equal to w or -w according to the scale). Thus its two orientations recover alpha q and beta p. No information is added just by rescaling: Z,J,Delta do not depend on the chosen retained Fibonacci scale.

An additional redundancy boundary: for the scalar modular line L_m={z in Z[phi]: z=t phi^m mod N for some integer t}, L_m=phi^m L_0 exactly because phi is an integral unit. Norm(z) changes only by (-1)^m under this bijection. Searching all lifted scalar lines at every Fibonacci scale, normalizing norm signs, cannot create independent norm relations.

## 2. Canonical word product is closed
Reuse the earlier word lift Z_n=[A_n,n], A_n=floor((n+1)/phi) for n>=0. Its shadow e_n=A_n+n psi lies in the open interval (-phi^-2,phi^-1). Conversely this interval has length one, so at a given integer n there is exactly one integral first coefficient satisfying it (the stated A_n, including n=0).

For any p,q>=0, put Z_p Z_q=[A,B]. Both coefficients are nonnegative. Its shadow is e_p e_q, and

    -phi^-3 < e_p e_q < phi^-2.

The lower bound is the mixed-sign endpoint; the greatest positive endpoint is phi^-2 rather than phi^-4. This interval is strictly contained in the original canonical interval. Uniqueness therefore forces A=A_B and

    Z_p Z_q = Z_B.

This is closure under *golden multiplication*, not the false identity Z_p Z_q=Z_(pq). It defines a closed associative product on canonical word addresses. The component dependence is proved for this particular output family only; it does not erase or identify the two independent seeds in general.

Multiplication by phi itself preserves the canonical interval, since the conjugate is multiplied by psi, and produces Z_(A_n+n). It is an exact Fibonacci word shift (canonical digit indices advance by one). Reapplying the shift contracts the shadow even further, but is injective onto its image and has an exact inverse there; not additional independent product constraints.

## 3. One-coordinate inverse for balanced odd semiprimes
Given N=pq only, choose the two canonical lifts Y=Z_p and W=Z_q in the aligned chart. True A=A_B, and expansion gives

    B = sqrt(5) N + e_p q + e_q p
    Delta(B) = (B-N)²-4N(A_B-N) = (A_p q-A_q p)².

For 1<p<=q<2p, (p+q)² <= 9N/2. Let S=ceil(sqrt(9N/2)). Strict shadow bounds imply

    sqrt(5)N - S phi^-2 < B < sqrt(5)N + S phi^-1.

The upper and lower endpoints differ by integer S. Neither endpoint is an integer, since each has positive irrational coefficient 2N+S. The exact integer window is

    lo=N-S+floor((2N+S)/phi)+1
    hi=lo+S-1.

This contains exactly S integer addresses, not a quadratic two-coordinate scan. Given B, compute A_B, test Delta>=0 and exact square w²=Delta. The equation implies B-N and w have the same parity. Test gcds of (B-N+w)/2 and (B-N-w)/2 with N. For true odd prime factors p,q, 0<A_p<p and 0<A_q<q, so these two gcds recover q and p, respectively (also work for p=q). Only proper exact divisors are accepted. Other squares need not be genuine canonical factor products.

This is a complete finite inverse in the stated balanced factor domain. The address width is still O(sqrt(N)), hence not an improvement in asymptotic factor search. The proof does not assert information about p,q beyond N and the assumed balance. A new faster selection of addresses would be needed for large inputs.

Example N=3127. The inverse finds B=7035 in [6947,7065]; A_B=4348, Delta=196, w=14. The two oriented readouts are 1961 and 1947; their gcds with 3127 are 53 and 59. Independently [33,53][37,59]=[4348,7035].

## 4. Division-free repeated floors, the shadow strip, and Fibonacci jumps
Let r=F_(m-1), s=F_m with s larger than every positive floor argument used in the finite window. The power identity gives r-s/phi=psi^m. Since |s psi^m|<1 (from s=(phi^m-psi^m)/sqrt(5)), for 0<k<s the rational k*r/s differs from k/phi by less than 1/s. Coprimality of r,s gives distance at least 1/s from every integer. Thus floors coincide exactly. No approximate phi is used.

Take A_B=floor((B+1)r/s), h=(B+1)r mod s. The narrower product-shadow interval is equivalent, for B>2, to

    floor((B-2)/phi) < A_B-1 <= floor((B-1)/phi).

This follows by substituting -phi^-3=3-2phi and phi^-2=2-phi into the strict inequalities. Converting those two floors using r/s yields the exact phase strip

    2r-s <= h < 3r-s.

One step adds r to h, subtracts s on carry c, and increases A_B by c. The defect updates by

    Delta(B+1)=Delta(B)+2B+1-2N-4N*c.

More generally, jumping by F_k adds phi^k to the word, plus an integer correction eta in {-1,0,1} from the new canonical interval. Because F_(k-1)-F_k/phi=psi^k, the conjugate phase changes by exactly psi^k before the carry. The defect transport is

    Delta(B+F_k)-Delta(B)
       = 2B F_k + F_k² - 2N L_k - 4N eta,
    L_k=2F_(k-1)+F_k.

This captures the cancellation between the growth lane and the contracting lane without approximating either.

## 5. Exact block compiler: skip addresses, not proof checks
At block origin B0, let A0=A_(B0), h0=(B0+1)r mod s, D0=Delta(B0). For offset j write j*r=s*q_j+t_j, 0<=t_j<s. There are precisely two possible carry branches c=0,1 with c=1 iff h0+t_j>=s. Then

    A_(B0+j)=A0+q_j+c
    h_j=h0+t_j-c*s
    D_j=D0+2(B0-N)j+j²-4N(q_j+c).

The canonical product shadow condition in branch c is the half-open interval

    max(0,2r-s+c*s-t_j) <= h0 < min(s,3r-s+c*s-t_j).

Thus for a block of length L one can compile all change points of these intervals into a sorted finite phase partition. Sweep the endpoints as bit flips to store two bitsets per partition cell; a binary search for h0 retrieves the exact actual branch masks. No address can occupy both branches. For each modulus m, compile two square-residue bitsets indexed by (B0-N mod m,D0 mod m). At offset j use the displayed defect formula modulo m, including the respective carry. Intersect the square masks with the actual phase masks before evaluating any full defect. Cache these small independent tables rather than materializing their huge joint modulus product. Step the block by the same carry update at offset L, preserving exact ascending address order. At the last partial block, mask off every offset beyond hi.

This gives exactly the same surviving addresses as pointwise modular-square tests and phase tests; no heuristic pruning. Negative defects still need rejection, surviving positive values need exact square roots and exact gcd. Extra moduli may reduce visits yet worsen wall time; do not equate fewer visits with speedup. Block length 4032 and moduli 64,63,65,11 were engineering choices, not asserted to be physical clock periods. The experimental longer list also includes 17,19,23.

## 6. Separate projective Fibonacci rays inside the existing relation family
This tests whether the two independent coordinate seeds can also extend the optimized relation collector without repeating scale charts. Let K=kN, A divide b²-K, C=(b²-K)/A. Homogenize the existing quadratic, not a new second collector:

    Q(u,v)=A u²+2buv+Cv²
    (Au+bv)²-Kv²=A Q(u,v).

The usual strip is v=1. On v=F_n, write u=j+v*m for one fixed integer m. The polynomial coefficients become A, 2v(Am+b), v²Q(m,1), and the mod-N square readout is Au+bv. For a factor-base prime ell not dividing A, roots of Q(u,1) are r_+,r_-=(±sqrt(K)-b)/A mod ell. The translated ray roots are

    j_± = v (r_±-m) mod ell.

The two v=1 root pairs seed an additive Fibonacci recurrence, so all successive ray roots follow by additions. Repeated v=1 is not independently visited. For ell|A use the exact linear or singular polynomial test, and retain exact small prime-power lifting. If (u,v)=d>1, homogeneity multiplies both square readout by d and defect by d²; if d is a unit modulo N it cannot supply a new normalized relation. If it is a nonunit, the gcd is a factor check. In the tested ray schedule v=1,2,3,5, the factors of the small possible d are already screened against N at initialization. The primitive mask can therefore be applied before collection. Retain the established exact squarefree-kernel and modular-orientation guard; no second residual graph. Reflected finite family equivalence requires caution when primitive masks differ; the final ray>1 family keys deliberately do not quotient reflection without proving mask equivalence.

The experimented extra rays share A, CRT seeds and roots; the new independent points are primitive rational directions, not redundant unit transports. However their defects tend to grow, so they can reduce relation yield per strip. A shifted v=1-only control isolates the effect of changing center. Matched fresh balanced cases below use only N and public schedules:

| bits | prior compiled (s) | extra rays (s) | shifted v=1 (s) |
|---:|---:|---:|---:|
| 128 | 0.188 | 0.191 | 0.175 |
| 160 | 0.364 | 0.590 | 0.472 |
| 192 | 1.949 | 3.273 | 2.093 |
| 224 | 9.702 | 15.236 | 10.904 |

All recovered correct factors with zero accepted kernel duplicates and zero family duplicates. At 224 the extra rays used 1.57 times the wall time of the prior compiled collector. Keep the existing collector unchanged as default; no claim of improvement over the previous 256-bit benchmark. The final conservative ray-family key was tightened after these timings; all observed family duplicate counts were zero, so it cannot change the explored families on these fixtures.

## 7. Verification and real performance
Public exact Python verification: 5,000 canonical products through 512-bit constituent integers, 15,000 transported mode checks, 20,000 exact floor/phase checks, 5,000 Fibonacci jumps, 31,200 ray root checks, 1,000 primitive scaling checks, and 37,996 independently reconstructed exact tile site checks through 512-bit targets. The Python inverse factors fresh balanced 12--40 bit semiprimes. The wide checks are identity tests, not blind 512-bit factoring.

The four private native modes also agreed exactly on the first hit and square counts on 120 small random balanced cases. The private native scan and its block compiler factored fresh balanced 40,44,48,52,56,60-bit semiprimes independently of fixture factors, with equality checks on recovered divisor, first hit address, and all pre-hit square tests. The faster basic tiles mode has the same candidate set as the scan with the same moduli. At 60 bits N=598980778785032663, factors 1004901523 and 596059181; first hit after 127,757,866 addresses. The basic mask visits 1,325,317 addresses (98.96% skipped before full defect evaluation) and extended mask visits 192,795 (99.85% skipped); these include negative defects. The aligned product is [827771077732807064,1339361738675813079], w=427179098. Verify exact square and gcd.

Latest matched times (all include precomputation):

| bits | recurrence scan s | union block s | exact tiles s | more moduli s | balanced odd trial s |
|---:|---:|---:|---:|---:|---:|
|40|0.000194|0.000313|0.005591|0.027389|0.000091|
|44|0.019498|0.016248|0.040516|0.083194|0.000619|
|48|0.021715|0.026089|0.031058|0.074428|0.004004|
|52|0.367167|0.195042|0.073388|0.097465|0.006494|
|56|0.149077|0.082349|0.049961|0.081065|0.038033|
|60|0.586046|0.275601|0.086918|0.108998|0.055444|

The 60-bit basic tiles gave 6.74x speedup against the same direct canonical inverse, but remained slower than trial division. Extended moduli prune more yet increase total time. Runtime depends on the first hit and hardware, and the inverse still covers O(sqrt(N)) addresses. The C++ inverse uses a documented N<2^60 domain with verified integer square roots (floating point only supplies an initial guess); all formula and acceptance steps are exact. The Python proof verifier has arbitrary integer precision. The prior general-factorization path is unmodified; no >256-bit blind factor claim here.

The next genuine challenge is finding a sublinear way to choose canonical product addresses using the exact trace, paired shadow and word carries, or using them to improve useful relation density in the existing collector. Coordinate scaling alone cannot improve search complexity.
