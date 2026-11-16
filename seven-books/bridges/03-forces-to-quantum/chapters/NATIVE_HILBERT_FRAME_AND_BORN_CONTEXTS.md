# Native icosian Hilbert construction and finite-context quadratic overlap

**Reconstruction and independent exact verification:** 2026-11-16.  
**Mathematical domain:** the specified 120 unit icosians of the 600-cell and their real/complex linear representation spaces.  
**Source genealogy:** early native Hilbert/Born research (2026-09-14, source blob `7a3f63f543d46f16cbad640230296603bae47fe5`); November R4 and probability-correspondence clarification (source blobs `43446a088ba9f5a4f310d37fda203ccf9709af77`, `3c806c3fa558e8b4ea92cf2ae841ad550cd52660`); checked independently here. This is NOT an assertion that any Standard Model equation, mass-energy equivalence, or physical probability axiom was inserted.

## H-1. Carrier and its unique symmetric invariant metric

Let `V=2I` be the explicitly constructed 120 norm-one Hamilton quaternions `q_g=w+xi+yj+zk`, in doubled exact golden-pair coordinates `(a+bφ)/2`; `φ²=φ+1`. Define

```
g(p,q) = Re(conj(p) q) = w_p w_q+x_p x_q+y_p y_q+z_p z_q.
```

Every unit left action `L_a(q)=aq` preserves this real symmetric positive-definite inner product. The exact R4 invariant-form solution has **real dimension four** among all real bilinear forms, not one: it consists of the metric and three independent alternating forms `Re(conj(p) q i)`, `Re(conj(p) q j)`, `Re(conj(p) q k)`. Restricting to **symmetric** bilinear forms leaves dimension one. Fixing `g(1,1)=1` gives precisely this `g`.

**Proof:** write `B(p,q)=g(p,Tq)` for the unique real-linear `T`. Left invariance under `i,j∈2I` forces `T` to commute with all quaternion left multiplications, so `T=R_h` for some quaternion `h`. The real part of `h` yields the symmetric form, and its three imaginary components yield skew forms. Exact independent linear algebra on all 16 bilinear coefficients finds invariance-constraint rank 12 (dimension four) and rank 15 after symmetric constraints (dimension one). **Uniqueness of a metric does not alone identify a physical probability rule**.

## H-2. Canonical 120→4 native frame and its exact projector

Write the vertex as a column `q_g∈R⁴`. Define the **native synthesis map**

```
F:R^120→R^4,       F e_g=q_g,
F=[q_1  q_2 ... q_120].
```

This uses the *given* icosian coordinates, not an independently fitted matrix. The source's 8+16+96 construction is symmetric under sign reversal and coordinate permutations. Exact golden enumeration gives the frame operator

```
FF^T = Σ_(g∈2I) q_g q_g^T = 30 I_4.
```

**Proof by exact counts:** with doubled integer-pair coordinates, the off-diagonal numerator sums are all zero, and each diagonal sum is `120+0φ`. Dividing by the common coordinate denominator four gives `30I_4`. Thus `rank(F)=4`, because `FF^T` is nonsingular. Its kernel in `R^120` has dimension `116`.

Let `G=F^TF`, the 120×120 quaternion-overlap Gram matrix. Multiplying the exact frame identity gives

```
G²=F^T(FF^T)F=30G,
P_geom=G/30,       P_geom²=P_geom=P_geom^T,
rank(P_geom)=4,    dim ker(P_geom)=116.
```

This is a **native orthogonal projection** in the 120-coordinate representation. No group operation has been replaced by a projection and no 120-element closure condition is imposed on linear superpositions.

A crucial distinction: the standard independent regular basis vectors `e_g` in `R^120` obey `⟨e_g,e_h⟩=δ_(gh)`; the quaternion geometric images obey `g(q_g,q_h)`, which can be nonzero for distinct labels. The raw matrix `G` has a 116-dimensional kernel and **is not** a positive-definite inner product on all `R^120`. For example `F(e_g+e_(-g))=0` even though that domain vector is nonzero. A claim that all 120 group labels are mutually independent *and simultaneously* have the 4D geometric Gram matrix as a positive-definite metric would be inconsistent.

There is nevertheless a canonical positive-definite **coherent** embedding. Set

```
W=F^T/√30 : R^4→R^120,       W^T W=I_4,
|q_g⟩ = W q_g,                ⟨q_g|q_h⟩=g(q_g,q_h).
```

All 120 embedded carrier states have norm one, live in the invariant four-dimensional image of `W`, and preserve the full native geometric overlap spectrum. The coefficient `√30` follows from the proven frame identity, not from observation or fitting. Algebraic computations need only `W^T W=I` and can avoid representing this radical explicitly. Complexification gives an honest `C^120` regular Hilbert space and an invariant `C^4` coherent subspace. The 116-dimensional orthogonal complement is also an honest part of the regular representation; it is **not** secretly identified with four-dimensional geometric states.

## H-3. Unitary compatibility and the meaning of not closing

For chosen `a,b∈2I`, define `T_(a,b)(q)=a q b` and let `P_(a,b)e_g=e_(a g b)` be its permutation action on the regular 120-label space. Exact Hamilton associativity and unit norms give

```
F P_(a,b) = T_(a,b) F,
T_(a,b)^T T_(a,b)=I_4,
P_(a,b)^T P_(a,b)=I_120.
```

Transpose these relations and use orthogonality to obtain `P_(a,b)W=WT_(a,b)`. Therefore the coherent four-dimensional subspace and the 116-dimensional kernel are invariant under this tested permutation. The full permutation and its restriction to the coherent subspace are unitary upon complexification.

This proves the **candidate representation action**, not that a particular two-sided multiplication is identical with the author's four distinct equatorial H30 clocks. Clock identity requires the separately defined physical tick, inverse/shadow registration and lag.

An amplitude `α e_g+β e_h` or `α|q_g⟩+β|q_h⟩` is a legitimate vector even when it is **not a unit icosian vertex**. The finite carrier's multiplicative closure and the amplitude space's additive closure are different typed laws. They are not contradictory.

## H-4. Squared geometric overlap as an exact native projection quantity

Let `v∈V` be a unit real quaternion vector. Its rank-one **orthogonal geometric projector** is `E_v(x)=v g(v,x)`. For another unit vector `u`, direct substitution gives

```
g(u,E_v u) = g(u,v)²,
||E_v u||² = g(u,v)²,
⟨Wu, (W E_v W^T) Wu⟩=g(u,v)².
```

Thus **once the geometric projection observable is specified**, the square is a theorem of the invariant metric and rank-one projection. It was not inserted as a separately fitted function. This is the precise mathematical hinge behind the historical statement that the native quadratic overlap was discovered before being given the familiar name Born.

**Distinct physical claim:** identifying this projection magnitude with observed relative frequencies is a correspondence to experiment; it does not follow merely from left-invariant bilinear uniqueness or a finite-group multiplication table. This distinction is retained from the November provenance account. It does not erase the native quadratic derivation.

Over the 14,400 ordered carrier pairs, the exact real overlaps are

```
{−1, −φ/2, −1/2, −(φ−1)/2, 0, (φ−1)/2, 1/2, φ/2, 1}.
```

Their exact squares form the five-value alphabet

```
{0, (2−φ)/4, 1/4, (φ+1)/4, 1}
= {0, 1/(4φ²), 1/4, φ²/4, 1}.
```

The collapse from nine to five is blindness to antipodal sign. The quadratic quantity is nontrivial and **does not by itself resolve the central spinor lift**.

## H-5. Native ray contexts: exact verification and an explicit uniqueness boundary

Identify each antipodal pair `{q,−q}` as a geometric ray. There are **60 rays**. Four mutually orthogonal rays form a tetrad, and exhaustive exact golden-pair enumeration gives **75 distinct tetrads**.

For every one of the **120** unit carrier vectors `u` and all **75** tetrads `(v_1,...,v_4)`, the exact Parseval identity is

```
Σ_(k=1)^4 g(u,v_k)²=1.
```

So the native quadratic overlap defines a nonnegative normalized frame function on all of the carrier's own measurement contexts. That is a mathematically verified compatibility result.

It is **not unique under just these 75 finite-context constraints**. Let `A` be the 75×60 integer incidence matrix with one 1 for each ray in a tetrad. Exact rational row reduction yields

```
rank_Q(A)=42,
dim ker_Q(A)=18.
```

By contrast, functions induced by real symmetric 4×4 quadratic forms `v↦v^T M v` span a ten-dimensional `Q(φ)`-linear space on the 60 rays, with normalized trace-one quadratic forms having nine independent parameters. Therefore the context equations leave additional nonquadratic degrees of freedom.

**Constructive strictly positive negative control:** begin with the constant frame function `f_0(v)=1/4` on all 60 rays. Choose the first rational vector `w∈ker(A)` outside the ten-dimensional quadratic function space (the independent script uses canonical sorted ray ordering and exact row reduction), and let `ε=1/[8(1+max|w_i|)]`. Then `f=f_0+ε w` is strictly positive, sums to 1 on every tetrad, and is not a quadratic frame function.

The exact executed witness has:

```
ε=1/20,     min_i f_i=7/40,     max_i f_i=13/40,
SHA256(join('|',canonical 60 rational f_i))
= 725e8135adbd995e8014be99550d78e81d8024ca6cd7719df996b8f9ce9e15ea.
```

A reviewer can regenerate all 60 fractions from `verification/verify_hilbert_contexts_exact.py`, independently verify every one of 75 normalizations, check strict positivity, and verify that appending the witness raises the exact quadratic feature-matrix rank from 10 to 11. No floating-point solver, optimization black box or appeal to Gleason is needed.

**Interpretation:** native squared projection is obtained cleanly and is a valid, geometrically selected frame function. However, the finite 75-context axioms alone do **not** uniquely force it among every possible positive frame function. This independently reproduces and strengthens a limitation already noted in the 2026-09-14 source. A uniqueness theorem would need additional hypotheses (continuous frames, a specified measurement operator rule, dynamical assumptions, etc.), each declared and independently proved if introduced.

## H-6. Exactly what has and has not been established

**Executed on the clean branch (Python standard library, exact coefficients):**
1. `verification/verify_typed_bridge_exact.py`: R4 invariant bilinear dimension 4, symmetric invariant dimension 1; exact gauge-covariant injected Fibonacci recurrence; H24 projector `Q²=30Q+90J`, response on specified sector; flat pure-frame versus independent interface holonomy.
2. `verification/verify_hilbert_frame_exact.py`: `FF^T=30I_4`, Gram projector, 4/116 subspace split, nine/five exact overlaps, all 14,400 pairwise metric invariances of a two-sided carrier permutation.
3. `verification/verify_hilbert_contexts_exact.py`: 60 rays, 75 tetrads, all 9,000 state-context Parseval identities, rank-42 context constraints, rank-10 quadratic feature space, explicit strictly positive nonquadratic witness.

**Not established by these tests:** unique physical interpretation of a click probability; completion of abstract Gleason/Piron–Solèr complex-field selection; identification of abstract two-sided `aqb` with the four-clock temporal carrier; quantum-to-field coupling; experimental validation of CHSH, KS or silicon interference; physical mass, charge or an entire field equation. Those are separate theorem/observation layers and must not inherit these PASS records.

## H-7. Independent reproduction / Hailo mop checklist

```sh
python3 -B verification/verify_foundation_clean.py
python3 -B verification/verify_typed_bridge_exact.py
python3 -B verification/verify_hilbert_frame_exact.py
python3 -B verification/verify_hilbert_contexts_exact.py
```

Require stdout, stderr, exact exit status and checked-out Git commit SHA. In particular: independently construct the 8+16+96 vertices; recalculate `FF^T` as four-by-four golden-pair sums; show a nonzero vector in `ker(F)`; verify an arbitrary 120×120 Gram matrix has only rank four; enumerate 75 4-cliques in the ray orthogonality graph; compute `rank_Q(A)=42`; **recompute** rather than trust the explicit nonquadratic witness's 60 fractions; and find a case where reversed transport multiplication or a deleted injection fails. Do not identify the finite-context frame constraint with all measurements in a complex Hilbert space.

**Status:** native representation/projection mathematics substantially reconstructed and exactly reproducible. Physically typed force→quantum bridge and probability correspondence remain separate open work.
