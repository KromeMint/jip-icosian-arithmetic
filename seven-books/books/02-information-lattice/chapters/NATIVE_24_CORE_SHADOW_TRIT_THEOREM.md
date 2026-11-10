# Native 24-core shadow geometry, exact three-gate mirror, and temporal trit theorem

**Date:** 2026-11-10. **Scope:** exact native icosian geometry and comparative String Mathematics. **No imported physical equation, fitted constant, or arbitrary normalization.** The constructions here are *not* asserted to be the author's four h30 clocks. This paper establishes a separate, precisely defined native action and states the conditions needed for a future correspondence.

**Primary output:** a 216-vertex two-carrier union partitions into nine 24-element cosets, and the 96 triangular faces of their shared 24-cell determine an exact involutive mirror. Composing that mirror with golden Galois conjugation gives a noncommuting, order-three transport; all its 64 nontrivial three-cycles obey an exact ancestor/self/child zero-sum String identity.

## 0. Exact coordinate conventions and arithmetic

Let φ²=φ+1, R=Z[φ], and represent a+bφ exactly by the integer pair [a,b]. Its sum is componentwise, product is

    [a,b]·[c,d]=[ac+bd,ad+bc+bd].

The 600-cell uses four-component quaternion vertices with each real component represented as [a,b]/2; the factor of 2 is an exact dyadic coordinate convention, not a fitted scale. Quaternion multiplication satisfies i²=j²=k²=ijk=−1. Write quaternion conjugation as q̄; quaternion inverse on the unit vertices is q⁻¹=q̄. The native Euclidean inner product is ⟨p,q⟩=Re(p̄q). All tests use integer-pair coefficients, never floating tolerances.

Construct V (the 120 unit icosian vertices) from eight signed coordinate axes, sixteen all-signed half-unit vectors, and ninety-six signed even permutations of (0,1/2,φ/2,(φ−1)/2). Exact enumeration checks 120 distinct vertices, unit norm, all 14,400 ordered group products, identity and inverses.

Golden Galois conjugation σ sends [a,b] to [a+b,−b], coordinatewise. It is a field/ring involution and multiplicative quaternion-algebra automorphism; it is *not* quaternion inversion and *not* the antipodal map. Let W=σ(V). Let K=V∩W and U=V∪W.

Define **one specific adjacency** (for this study) by

    p ~ q  iff  ⟨p,q⟩=φ/2.

This is an exact geometric relation, not a claim that all conceivable between-carrier transport must use this one adjacency. In particular, σ sends the φ/2 condition to the ψ/2 condition, ψ=1−φ; σ need not preserve φ/2 adjacency globally.

## 1. Twenty-four fixed core vertices, nine K-cosets (SC-001)

Every point of K has rational half-integer quaternion components and is individually fixed under σ. Exact enumeration finds **24** such points; they form the Hurwitz binary-tetrahedral group K≅2T, with order census {1:1,2:1,3:8,4:6,6:8}. The entire V and W each have 120 elements, and their intersection is exactly K; therefore |U|=120+120−24=216.

K is a subgroup of both V and W of index five. Thus the left K-coset partitions on the two sides are

    V = K ⊔ L1 ⊔ L2 ⊔ L3 ⊔ L4,
    W = K ⊔ L1' ⊔ L2' ⊔ L3' ⊔ L4'.

The only common vertices of V and W lie in K, so all eight outer cosets are pairwise disjoint across the two groups. Hence

    U = K ⊔ L1 ⊔ ... ⊔ L4 ⊔ L1' ⊔ ... ⊔ L4',
    |U|=24+4·24+4·24=9·24=216.

**Notational caution:** the five left cosets of K in a single carrier are NOT the five conjugate order-24 subgroups of that carrier. Only the coset containing 1 is itself K.

## 2. Inverse exchanges left/right coset descriptions: 32 outer sextets (SC-002)

K is self-normalizing in V and also in W (checked on all group elements). Inversion sends every left coset xK to the right coset Kx⁻¹. Exact left/right double-coset intersections, with the first coset K in both families, have the matrix

          Right: K   R1  R2  R3  R4
    Left K        24   0   0   0   0
         L1        0   6   6   6   6
         L2        0   6   6   6   6
         L3        0   6   6   6   6
         L4        0   6   6   6   6

Thus the 96 outer vertices of each carrier partition into **sixteen disjoint six-vertex intersections**. For any nonempty intersection xK∩Ky, choose any z in it. After left translating by z⁻¹ the intersection becomes K∩z⁻¹Kz, a subgroup of order six. Its exact element-order census is {1:1,2:1,3:2,6:2}, proving that each original sextet is a coset of a cyclic C6. The shadow has a second disjoint family of sixteen C6 sextets. Therefore the complete outer 192 vertices form 32 selected C6 coset supports; the remaining 24 vertices are K. These are *algebraic six-member circulations*, not automatically nearest-neighbor six-edge walks.

The left/right intersection rule is independently established using a second exact carrier generator. Its uniform six-member entries follow from the single nontrivial double coset of K in each 120-element group; the actual 5×5 counts are recorded in the reproducibility log.

## 3. Adjacency separates the original/shadow exterior through K (SC-003)

Under the explicitly chosen φ/2 adjacency, **no pair of distinct core vertices is adjacent**: their inner products are rational whereas φ/2 is irrational. Exhaustive native finite enumeration yields:

| Vertex region | Number | Neighbors in V\K | Neighbors in K | Neighbors in W\K |
|---|---:|---:|---:|---:|
| K | 24 | 12 | 0 | 12 |
| V\K | 96 | 9 | 3 | 0 |
| W\K | 96 | 0 | 3 | 9 |

Thus the φ/2 graph on the 216 union has exactly two 96-vertex connected components after deleting K. The set K is a 24-vertex separating independent set: there are **no φ/2 edges directly joining the original-only to shadow-only vertices**.

This is a property of the specified φ/2 graph; do not conclude that native transport has no other possible cross-carrier operations.

## 4. The shared 24-cell has a native three-by-eight gate grammar (SC-004)

Inside K, let Q be the normal quaternion subgroup of eight elements: the identity, the central minus identity, and all six order-four elements. It has three distinct cosets in K, Q0,Q1,Q2, each of size eight, since K/Q≅C3.

The 24-cell edge relation is ⟨u,v⟩=1/2, equivalently u⁻¹v having order six. Its eight order-six differences consist of four members in each of the other two Q-cosets. Consequently this 24-cell edge graph has no edges within any Q-coset, but each vertex has four adjacent vertices in either other Q-coset.

For every outer vertex x∈U\K, exact finite enumeration finds three K neighbors under φ/2 adjacency, **one from each Q-coset**. Their unordered triple t(x)=(u,v,w), indexed by Q0,Q1,Q2, has

    ⟨u,v⟩=⟨v,w⟩=⟨w,u⟩=1/2.

The 96 possible triples are precisely the **96 triangular faces of the embedded 24-cell** (computed independently by enumerating all triples with pairwise dot 1/2). Each of K's 24 vertices belongs to 12 of these faces. Each of the three pairs of eight-element Q-cosets has 32 allowed edges; every such edge belongs to three faces. These are exact finite counts, not assumed from a drawing.

The 'three-by-eight' color or gate grammar is therefore native to the rational core. It does **not** establish the author's currently proposed ternary axes by nomenclature alone.

## 5. The unique local golden shadow reflection (SC-005)

For every triangle t={u,v,w}, exactly one original-only vertex x and one shadow-only vertex y have native φ/2 adjacency to all three gates. Therefore t defines a unique pairing V\K ↔ W\K, covering 96 vertices on each side without duplicates. The pairing was verified by two independent vertex enumerators.

**Derivation:** Let S=u+v+w. The triangle Gram matrix has diagonal entries 1 and off-diagonal 1/2, so it is positive definite (eigenvalues 2, 1/2, 1/2). In particular the three gates are independent. For a unit quaternion x satisfying ⟨x,u⟩=⟨x,v⟩=⟨x,w⟩=φ/2, symmetry implies that its projection onto span{u,v,w} is p=cS. Since ⟨S,u⟩=2,

    2c=φ/2, so c=φ/4, p=(φ/4)S.

The equalities |S|²=3+2·3·(1/2)=6 and φ²=φ+1 give

    |p|²=(φ²/16)·6=3(φ+1)/8 < 1.

Here φ<5/3 follows algebraically from φ²−φ−1=0 and the positive root; no decimal test is required. Thus the three linear constraints and the unit-sphere condition admit exactly two solutions, reflected across span{u,v,w}: x=p+n and y=p−n. The two separately enumerated carrier points with the same gates are precisely those solutions. Therefore

    **y=(φ/2)(u+v+w)−x,**
    **x+y=(φ/2)(u+v+w).**

Furthermore,

    ⟨x,y⟩=2|p|²−1=(3φ−1)/4,
    |x−y|²=2−2⟨x,y⟩=(5−3φ)/2.

This last golden chord is **shorter than a within-carrier φ/2 adjacency chord** 2−φ, since (5−3φ)/2<2−φ iff 1<φ. Yet the paired vertices are not directly φ/2 adjacent, because their dot product is not φ/2. They have graph-hop distance two through their three common core neighbors. This is an exact example of why geometric chord and adjacency hop qualifiers must remain distinct.

Define the **local mirror** J on U by this pairing on the outer 192 vertices, and by J(k)=k for the 24 points of K. Then J²=I, J exchanges original and shadow exteriors, and J preserves all adjacency relations incident on K by construction. J is *not* the golden Galois automorphism σ.

## 6. The genuine second-order core gate operator and its rank (SC-006)

Define B (24×96) to have entry B[k,x]=1 exactly when k∈K and x∈V\K are adjacent. Define C (24×96) similarly for W\K. Each column has exactly three ones, one in each Q-coset; each row has twelve ones. The exact core Gram operators are equal:

    **BBᵀ=CCᵀ=12I₂₄+3H,**

where H[k,l]=1 when k⁻¹l in K has order six, and zero otherwise (including diagonal). The 12 diagonal incidences are immediate. For distinct core pairs, all 24×24 finite checks give exactly three shared neighbors if their quotient has order six, and none otherwise.

The two sums-of-cosets contrasts which are constant respectively (+1,−1,0) and (+1,0,−1) on (Q0,Q1,Q2) lie in the kernel of the positive semidefinite Gram operator: every vertex of K has four order-six neighbors in each other coset, making 12−3·4=0. Consequently Bᵀ and Cᵀ annihilate both contrasts, because 0=zᵀBBᵀz=|Bᵀz|², and similarly for C. It follows that **rank(B),rank(C)≤22**.

Independent exact modular row reductions modulo 101, 103, 257 and 1009 each return rank 22 for B, C and their cross product, so each has a nonzero 22-minor; hence their ranks over the rational/golden coefficient field are at least 22. The two explicit kernel vectors give the upper bound 22. Therefore

    **rank(B)=rank(C)=rank(BᵀC)=22.**

Let T=BᵀC (96×96). T[x,y] counts the length-two native adjacency paths x→K→y from original-only x to shadow-only y; it is a **second-order comparative gate-matching operator**. Because each x and y selects one K neighbor from each of the three Q-cosets,

    **T[x,y] = 1_{u_x=u_y} + 1_{v_x=v_y} + 1_{w_x=w_y}.**

The complete cross-carrier exact distribution is:

| Number of shared K-gate neighbors T[x,y] | Number of ordered original/shadow pairs |
|---:|---:|
| 0 | 6,528 |
| 1 | 2,016 |
| 2 | 576 |
| 3 | 96 |

Sum: 96²=9,216 pairs. Weighted sum: 1·2016+2·576+3·96=3,456=24·12·12. Each row of T has exactly 68 zeroes, 21 ones, 6 twos, and **one three**. That unique perfect-three match defines J. All row sums equal 36. Two core Q-coset contrasts are annihilated by the core incidence; the second-order cross gate operator has a 74-dimensional kernel on the full 96-dimensional exterior input over Q(φ). These are *operator-specific information limits*, not physical invisibility claims.

Across all cross-carrier pairs the full 216-graph shortest-adjacency hop distribution is 2:2,688; 3:3,648; 4:2,496; 5:384. The matched pairs specifically have h=2 and shortest-route multiplicity ν=3. For T=0, the path is longer than two steps, notwithstanding the presence of a common 24-vertex group core elsewhere.

## 7. Two involutions produce a noncommuting order-three native permutation (SC-007)

σ²=J²=I and both fix K pointwise and exchange the 96 original-only with 96 shadow-only vertices. Direct exact evaluation at all 216 vertices gives

    **(Jσ)³=I**;
    **Jσ≠σJ**.

Set G=Jσ. Its permutation action has exactly 24 fixed states (the core) and 64 three-cycles (32 on each exterior). The permutation group generated by J and σ has exactly six elements: J and σ are distinct order-two elements and their product has order three, yielding the usual S3 presentation. Its 192 exterior states split into 32 six-element S3 group-orbits, each with three original and three shadow vertices:

    |U|=24+32·6=216.

**Critical distinction:** a six-state S3 orbit is not an element of order six, and no six-step generator has been claimed. The element G has exact order three. Golden conjugation reverses its orientation:

    σGσ=G⁻¹,

because σ(Jσ)σ=σJ=(Jσ)⁻¹.

## 8. Four order-three drivers on the four outer right K-cosets (SC-008)

Let R1,...,R4 be the four right cosets Kx outside K in V. Exact evaluation shows G preserves each of these four coset supports. For any representative x_j∈R_j, form t_j=x_j⁻¹G(x_j). Each t_j lies in K and has order three. In fact, for every z∈R_j,

    **G(z)=z t_j**.

The order-three generators t_j span **four distinct order-six cyclic subgroups** H_j=⟨t_j,−1⟩ of K; these are precisely K∩x_j⁻¹Kx_j. Each right 24-member coset therefore has eight 3-cycles, giving 4·8=32 original-side 3-cycles. Its intersection with any of the four outer left cosets is a C6 coset support containing exactly two of those 3-cycles. On the shadow side the corresponding driver is t_j⁻¹ under σ.

The four C3 drivers are **computed**, not selected as an arbitrary four-cycle convention. Their precise relation to the author's four h30 clocks and six orientation hypotheses is **open**.

## 9. Exact ancestor/self/child zero String for every nontrivial circuit (SC-009)

For any original-only or shadow-only vertex q, write q0=q, q1=G(q), q2=G²(q). On its corresponding right K-coset, G is right multiplication by t with t³=1 but t≠1. Since the nonzero quaternion ring has no zero divisors,

    (t−1)(t²+t+1)=t³−1=0

implies t²+t+1=0. Therefore

    **q0+q1+q2 = q(1+t+t²)=0.**

The same identity holds at every cyclic starting seat. In String Mathematics notation for the specific G-iterated String s_n=Gⁿ(q),

    **(I+E+E²)s=0**,

where E means the next-state shift in this *derived* three-step process. Its successive comparative sum String is the identically zero Root. The three states are also mutually equally separated:

    **⟨q_i,q_j⟩=−1/2** for all i≠j,

because the nontrivial order-three unit quaternion has scalar real part −1/2. Exact integer-pair tests confirm all 64 three-cycles individually. For any k∈K, G(k)=k and k+k+k=3k≠0; the theorem deliberately **excludes the 24 fixed states**.

This delivers a concrete, derived temporal trit sum using only native quaternion-group operations and the original comparative String concept. It does **not** imply that every h30, h5 or h6 holonomy has this same trit Root.

An independent *mirror parity comparator* also holds on every paired face:

    r(x,y;u,v,w) = x+y−(φ/2)(u+v+w) = 0.

An injection perturbing just x by ε while preserving the other four inputs yields r=ε exactly; simultaneously perturbing x by +ε and y by −ε yields r=0, showing the comparator has a nontrivial failure mode and cannot certify arbitrary multi-node corruption without additional independent checks.

## 10. Mandatory negative results and operator boundaries (SC-010)

1. **J is not a global 216-graph automorphism.** Of all unordered vertex pairs, comparing φ/2 adjacency before and after J gives 1,152 preserved edges, **288 edges destroyed and 288 non-edges promoted to edges**. The 576 incident-on-K edges remain preserved. The local mirror is a *core-gate* symmetry only, not an isometry of the entire φ/2 graph.
2. **J is not a quaternion-group homomorphism from V to W.** Of 14,400 ordered products, 7,488 happen to match J(xy)=J(x)J(y), while **6,912 fail**. A universal multiplication claim is false.
3. **σ is not J.** σ maps φ/2 adjacency to ψ/2 adjacency. The pair-matching J instead preserves φ/2 adjacency to K. None of the 96 original/shadow mirror pairs is simply y=σ(x) or y=−σ(x).
4. **G need not preserve all same-side adjacency.** The exact three-step return proves a permutation identity, not a global geometric rigid-body rotation, an actual device clock or a physical field equation.
5. **The rank-22 gate is not a universal lossless encoder** of 96 degrees of freedom. The two null contrasts in K and the 74-dimensional kernel on 96-side inputs are exact operator-specific limitations; recovery requires more observations or independent constraints.
6. **The user's true h30 equatorial four-clock architecture remains separate.** No assumption equating G, J or σ with one of those four clocks has entered any derivation.

## 11. Reproducibility, independent checks, and next mathematical questions

The execution archive contains exact sources, raw stdout logs and SHA-256 fingerprints. The primary suite builds native vertices, subgroups, cosets, adjacency and String data from integer-pair quaternions. A **second independently implemented 120-vertex generator and multiplication routine**, imported from the earlier standalone native-icosian exact census, reproduces the nine-coset intersection, all 96 triangle/paired apex identities, the 96² gate-overlap histogram, the 288 mirror adjacency failures, the G³ identity, all 32 mixed S3 orbits and the 16 local C3 h6 translations. All checks are integer exact. There is no floating-point tolerance. Golden-chord *ordering* can be certified by the positive-root inequalities, not by decimal arithmetic.

**Outstanding proof work:** derive a compact group-action proof of the exact 96-triangle matching independent of carrier enumeration; classify how the 32 six-state S3 orbits meet every h5/h6/H12/H24 incidence object; recover and compare the author's historical four actual h30 clock strings; classify actual inverse/orthogonal shadow maps as distinct from σ and J; and investigate the two exact vanished K-coset contrast modes with fully specified observations and finite-string boundary conditions. None of this is assumed complete by the present report.

**Status:** finite carrier tests executed and independently reproduced; derived identities mathematically proved on their stated domains; true physical/dynamical identification open.