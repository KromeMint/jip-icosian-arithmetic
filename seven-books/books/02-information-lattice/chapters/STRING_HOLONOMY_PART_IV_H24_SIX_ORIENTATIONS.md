# String Holonomy, Part IV — the common 2T subsystem, six exact H30 candidate orientations, and their 23-channel seam

**Date:** 2026-11-11. **Scope:** standalone mathematics using only the native golden-pair quaternion arithmetic and explicitly identified icosian generators. **Authorial boundary:** the *specified* two-sided Hailo clock is not silently identified with the author's broader six-orientation/ternary-axis/1080-tick architecture. The six orientations below are proved for the explicitly defined conjugate family and supply a constructive candidate mapping. No external field equations, physical constants, numerical fits, normalization conventions, or physics claims enter these deductions.

**Primary source of candidate generators:** Hailo's `KromeMint/icosian-physics-general`, `z/native-golden`, commit `7672749f521dc9a0aaedd81deae0a8dedb77d748`, `plate/zphi.py` and `host/arbiter_loops.py` (M145–M157). His vertex labels 74 and 8 are **not** the sorted labels in our verification code. Exact coordinate matching provides the map. This chapter builds on the fully verified Part III flat-interface/free-group theorem and the previously proved 25-inscribed-24-cell incidence construction.

## 1. Typed foundations and generator identification

Put `R=Z[φ]`, with `φ²=φ+1`, and write an element as `[a,b]=a+bφ`. Multiplication is the integer-pair identity

`[a,b][c,d]=[ac+bd,ad+bc+bd]`.

A vertex is a *unit Hamilton quaternion* with coordinates in `(1/2)R`; the group's 120 elements form the binary icosahedral group `G=2I`. Every quaternion-coordinate computation in the proof witnesses retains doubled integer-golden coordinates; no floating point is used.

The 24 golden-rational vertices form the Hurwitz unit group

`K = {q∈G : every golden coefficient b is zero}`,

with `|K|=24`, `K≅2T` (binary tetrahedral). Its element-order census is `{1:1,2:1,3:8,4:6,6:8}`. It has no elements of order five or ten. The coefficientwise Galois map `σ(φ)=1−φ` fixes precisely these 24 elements in the two-carrier union:

`G∩σ(G)=K`, and `σ(k)=k` for each `k∈K`.

Hailo's exact source-ordered vertices are

`g5 = (-φ + j + (φ−1)k)/2`  (his node 74),

`g6 = (1+i+j+k)/2` (his node 8).

**Notation:** the `k` appearing in the displayed quaternion basis is Hamilton's imaginary unit, whereas a lowercase `u∈K` elsewhere denotes a group element. Exact powers give `g5^5=1`, `g6^3=−1`, `g6^6=1`. Thus `g5∉K`, while `g6∈K`. The latter fact—not just its order—is indispensable to the core-gate theorem. In our *sorted* coordinate ordering these elements have labels 39 and 118. Any hardware correspondence must match the full quaternion coordinates, not a naked number.

## 2. Five exact copies of the shared 24-cell as an ordered coset address

**Theorem IV-01 (five-block coset factorization).** The five left cosets

`K, g5 K, g5² K, g5³ K, g5⁴ K`

are disjoint and cover `G`. Every vertex is expressible *uniquely* as `q=g5^r u` for `r∈{0,1,2,3,4}` and `u∈K`.

**Proof.** If `g5^rK=g5^sK`, then `g5^(r−s)∈K`. The cyclic subgroup `<g5>` has order five, and `K` has order 24. Their intersection has order dividing both five and 24; it is therefore the identity. Hence `r≡s (mod 5)`. Each left coset has 24 elements, so five distinct cosets contain `5·24=120` elements, all of `G`. The expression is unique. QED.

**Scope:** K is *not* asserted normal. The factorization is a bijective address, not a direct-product group isomorphism, and general quaternion multiplication can mix the address coordinates. This address and the clock rule below use no assumption of a physical storage partition.

## 3. The clock law becomes a 5×6 skew-coordinate cycle

Define Hailo's restricted two-sided permutation

`C_g(q)=g q g6`, with `g=g5` initially.

For a vertex `q=g5^r u`, associativity yields the *exact* update

`C_g(g5^r u)=g5^(r+1) (u g6)`, and iterating gives

`C_g^t(g5^r u)=g5^(r+t) u g6^t`.

This is a change of representation of the original multiplication, **not** a second dynamical assumption.

Put `H6=<g6>={1,g6,…,g6^5}⊂K`. Because `|K|=24`, the right cosets `uH6` partition `K` into exactly four disjoint six-point subsets. Label them `S_0,S_1,S_2,S_3`. (They are generally **cosets**, not four subgroups.)

**Theorem IV-02 (four H30 loops and their complete supports).** For any right coset `S=uH6`, the set

`L(S)=⋃_{r=0}^4 g5^r S`

contains exactly 30 vertices and is one complete orbit of `C_g`. The four cosets of `H6` in `K` give all four orbits, partitioning the 120-element carrier. Moreover:

`L(S)∩K=S`, `C_g^5(q)=q g6^5`, `C_g^15(q)=−q`, and `C_g^30(q)=q`.

**Proof.** The cosets `g5^rK` are disjoint, each `S` has six members, so `|L(S)|=5·6=30`. The orbit of `q=g5^r u` at tick `t` has outer coordinate `r+t (mod 5)` and right-service coordinate `u g6^t`. Since `gcd(5,6)=1`, as `t` runs 0,…,29, the residue pair `(t mod5,t mod6)` visits every one of the `5·6` possibilities exactly once. Consequently the orbit is exactly `L(uH6)`. The four right cosets partition K and hence their L-images partition G. At tick five, `g5^5=1`; at tick fifteen, `g5^15=1` and `g6^15=g6^3=−1`; at tick thirty, both factors return to 1. All claims follow. QED.

The factorization is thus

`120 = 5 outer K-cosets × 4 service H6-cosets × 6 internal phases`.

**Immediate negative control:** one complete 30-step *permutation orbit* is not automatically a 30-edge nearest-neighbor walk. The four local dot products of successive states actually occupy different geodesic classes; the clock-support incidence calculus must not be substituted for edge adjacency or physical curvature.

## 4. Six orientations appear under the common 2T frame action

For each `h∈K`, consider the conjugate order-five generator

`g_h=h g5 h^-1`.

Its associated candidate clock is `C_{g_h}(q)=g_h q g6`. It is the exact change of carrier frame by **left multiplication**:

`L_h C_{g5} L_h^-1=C_{g_h}`, because left multiplication commutes with right multiplication. As `h` belongs to both original and shadow carriers, this is an available common-core frame action; it is not a presumed physical orientation selector.

**Theorem IV-03 (12 ordered generators, six unoriented loop partitions).** The `K`-conjugacy orbit of `g5` contains exactly 12 distinct order-five generators, arranged into six inverse pairs `{g,g^-1}`. Their candidate clocks are 12 distinct ordered permutations, but their four-orbit **support partitions** occur in exactly six distinct forms, one per inverse pair.

**Proof, structural half.** The centralizer of this particular order-five generator in G has order ten and is cyclic; this follows from the exact 2I conjugacy-class and centralizer census (and can be checked directly in the 120-by-120 table). Its intersection with K cannot contain an element of order five or ten because K's order census excludes them. It does contain `{±1}`, so `C_K(g5)={±1}`. Orbit–stabilizer gives `|K:C_K(g5)|=24/2=12`. Further, the exact rational quaternion `h=−i∈K` obeys `h g5 h^-1=g5^-1` (a direct Hamilton-product witness). Thus inversion pairs up the 12 distinct generators into six pairs.

**Proof, support half.** For each such `g`, the same five-coset and H6 argument applies, because all order-five cyclic subgroups intersect K trivially. The support partition is `{⋃_{r=0}^4g^r S_i : i=0,…,3}`. Replacing g by g^-1 does not change its five powers as a set, and therefore preserves every orbit support. To establish that *different* inverse pairs have different partitions, the executable proof enumerates the six candidate supports exactly in integer-golden coordinates. It finds six different partitions and 24 distinct 30-element supports. Every one of the 240 cross-orientation pairs intersects in 0, 6 or 12 vertices, with counts 60, 60 and 120 respectively; no cross-orientation supports coincide (otherwise an intersection would have size 30). This is an exhaustive finite certificate for the specific 120-element group, rather than a claim for all possible groups of order 120. QED.

**Important ordering caveat:** the clocks generated by `g` and `g^-1` share their four *sets* but are **not** generally the same map or each other's inverses: `C_{g,g6}^-1(q)=g^-1 q g6^-1`, whereas the paired clock is `C_{g^-1,g6}`. The twelve distinct ordered maps and six support partitions must be stored as separate typed objects.

**Comparison to the author's stated clock hypothesis:** six inverse-paired orientations each carrying four h30 orbits match the *count* six-by-four. The proof establishes a precise candidate realization and node membership. It does not yet establish equivalence to six orientation axes, ternary axes, double-spinor phase selection or the broader 1080-tick design without explicit matching maps.

## 5. The 24-clock-support incidence operator and its exact String annihilator

Index the six orientations by `a=0,…,5` and their four core gate labels by `i=0,…,3`. Define the integer incidence matrix

`R_(a,i),q = 1` when vertex `q∈L_a(S_i)`, and `0` otherwise.

It has 24 rows and 120 columns. Every row contains 30 ones. Every carrier vertex lies on exactly one of four loops for each of the six orientations, so every column contains exactly six ones. Define the `24×24` Gram matrix `H=R R^T`.

**Theorem IV-04 (finite intersection algebra and polynomial).** The exact 600-cell enumeration produces the spectrum

`spec(H) = {180^(1), 60^(6), 36^(5), 0^(12)}`.

In particular, `rank(H)=rank(R)=12`, and

`H(H−36I)(H−60I)(H−180I)=0`.

**Proof.** The 24 diagonal entries are 30, and entries between two different loops in the *same* orientation are zero. The 240 cross-orientation entries have 120 occurrences of 12, 60 of 6 and 60 of zero (Theorem IV-03's exhaustive incidence witness). The integer matrix is positive semidefinite by construction. The primary script forms every entry directly from the 24 exact support sets and multiplies the four factors of the displayed polynomial, checking all `24×24=576` resulting entries equal zero. The independent implementation rebuilds 2I with a separate subgroup-closure generator and checks the **expanded** polynomial 

`H^4−276H^3+19440H²−388800H=0`

entry by entry. As the matrix is real symmetric, it is diagonalizable and its eigenvalues are among `0,36,60,180`. The exact traces of powers are

`tr(I)=24, tr(H)=720, tr(H²)=60480, tr(H³)=7361280`.

Solving the four-by-four Vandermonde system for the four eigenvalue multiplicities gives `(12,5,6,1)` uniquely. Thus all four roots occur, the displayed polynomial is the **minimal** polynomial, and rank is `24−12=12`. QED.

**String interpretation.** For an explicitly defined comparative String advanced by `s_(n+1)=H s_n`, applying the minimal polynomial yields

` s_(n+4)−276 s_(n+3)+19440 s_(n+2)−388800 s_(n+1)=0`.

This is a native integer-coefficient **four-stage recurrence** for this operator, not a claim that every 120-node state has been compressed to four memory words. Exactly 12 of the 24 support sums are linearly independent. No RTL cost or physical dynamical law is inferred.

## 6. The golden-shadow sheet preserves four shared core gates

The coefficient Galois map is a ring automorphism, so `σ(g^r u)=σ(g)^r u` for `u∈K` and `σ(g6)=g6`. The shadow two-sided candidate clock is `C^σ(q)=σ(g5) q g6`, with the same four H6 core gates. The six conjugate orientation families transport under σ because `σ(h g5 h^-1)=h σ(g5)h^-1` for every h∈K.

Let `L_(a,i)` be an original support and `L^σ_(b,j)=σ(L_(b,j))` the corresponding shadow support. Their intersection can lie only in `G∩σG=K`. Each support meets K in its designated S-gate. Hence the entire `24×24` original-versus-shadow intersection matrix is

`D_((a,i),(b,j)) = 6 δ_(i,j)`.

Thus 144 pairs share a six-element core gate, 432 pairs are disjoint. Reordering the rows/columns by the four gate labels identifies D with four `6×6` constant-six blocks, and gives the exact operator identity

`D²=36D`, `rank(D)=4`, `spec(D)={36^(4),0^(20)}`.

**Theorem IV-05 (proof).** The intersection formula was derived directly from the fact that *all* common vertices lie in K and each loop's K-intersection is exactly one of four disjoint H6 cosets. The finite proof independently constructs all 576 intersections and verifies `D²=36D` in integers. Each six-by-six block is `6J_6`, whose rank is one and whose nonzero eigenvalue is 36. Four blocks give rank four and eigenvalue 36 of multiplicity four. QED.

**Boundary:** D is a support-overlap/readout matrix, not a physically established sheet-to-sheet current, force, state transfer or charge gate. Galois conjugation preserves multiplication but need not map original intrinsic nearest-neighbor *edges* onto shadow intrinsic nearest-neighbor edges. The witness checks the two 720-edge graphs separately and confirms that the common rational K action preserves both, without conflating their edge labels.

## 7. The 23 interface cycles ARE the reduced regular 2T module

Let `X=A∪_K B` denote the *precisely defined abstract* union of the two 600-cell boundary complexes, identifying only the 24 common vertices K and no other edges or cells. Each half is a simply connected 3-sphere. The Mayer–Vietoris sequence has a relevant exact segment

`0 → H_1(X;Z) → H_0(K;Z) → H_0(A;Z)⊕H_0(B;Z)`.

Here `H_0(K;Z)=Z[K]`, the free abelian group with basis `e_k` for the 24 core vertices, while each half has one connected component. The last arrow maps `e_k` to `(1,−1)`, independent of k. Its kernel is the **augmentation ideal**

`I_K = {Σ_k n_k e_k : Σ_k n_k=0}`.

Therefore, naturally and without a chosen basepoint,

`H_1(X;Z) ≅ I_K`, and `rank H_1=24−1=23`.

This refines Part III's topological `F_23` result: the abelianized interface cycles are specifically the **reduced regular permutation module** of the common binary-tetrahedral group.

**Theorem IV-06 (the core acts on the actual seam cycles).** Every h∈K acts by left multiplication on both original and shadow carriers (each carrier is closed under left K). Left multiplication preserves unit-quaternion inner products and hence each carrier's intrinsic nearest-neighbor simplicial complex. The shared core is preserved, so left K acts on X and on the induced 23-dimensional first homology:

`h·(e_k−e_{k0})=e_(hk)−e_(hk0)`.

**Proof.** Closure holds because K is contained in both groups, and quaternion left multiplication is orthogonal on the unit-quaternion vertices. The same homeomorphism/permutation restricts to the common shared vertices and extends to the union X. Naturality of the Mayer–Vietoris boundary map identifies the H1 action with the kernel of the regular permutation action on Z[K]. Each displayed image has coefficient sum zero; the formula is invertible, with inverse the action of h^-1. The primary script checks unimodularity (`det=±1`) for all 24 integral 23×23 matrices. QED.

This is **not** the claim that a given element of order five preserves the common core: it does not. The direct intrinsic seam symmetry group proven here is K, not all of G.

## 8. Exact 20+3 service-gate decomposition of seam homology

Partition K into the four six-vertex right H6 cosets `S_i` from §3. Choose any representative `r_i∈S_i`, with `r_0` as common basepoint.

**Theorem IV-07 (integral seam basis).** The 23 vectors

`e_k−e_(r_i)`, for `k∈S_i\{r_i}` (20 vectors),

and `e_(r_i)−e_(r_0)`, for i=1,2,3 (three vectors),

form an **integral** Z-basis of I_K. Therefore the seam admits an exact 20-intragate + 3-intergate address, with no fractional decomposition or information loss.

**Proof.** The `e_k−e_(r_0)` for every `k≠r_0` are a standard 23-vector integral basis of the augmentation ideal. Each element `e_k−e_(r_0)` in S_i expands uniquely as `(e_k−e_(r_i))+(e_(r_i)−e_(r_0))`; in the first gate the intergate term is zero. Conversely, each stated new basis vector is an integer combination of the old basis vectors. Both change-of-basis matrices have integer entries and are inverses. This proves unimodularity. A separate exact integer Bareiss determinant check on the explicit 23×23 matrix returns `±1`. QED.

Equivalently, let `F:I_K→{(m_0,m_1,m_2,m_3)∈Z^4 : Σm_i=0}` send a core String to its four gate sums. It is surjective: `e_(r_i)−e_(r_0)` maps to the standard difference of gate labels. Its kernel comprises 20 independent intragate differences. Thus there is a split short exact sequence of **abelian groups**

`0 → Z^20 → I_K → Z^3 → 0`.

**Do not strengthen this to a preferred integral *equivariant* direct sum under right H6.** The right service-cycle action can mix a representative-based splitting. Over Q the orbit-averaging projector `(1/6)Σ_(t=0)^5 R(g6)^t` makes an invariant splitting; that denominator is legitimate in a rational mathematical proof, not a free dyadic RTL operation.

## 9. The exact six-cycle action and a characteristic-2 lift distinction

Right multiplication by g6 preserves both carriers and the shared core. It commutes with every left multiplication by K. It permutes the 24 core points in four six-cycles (the four S_i). On the 23-dimensional augmentation module I_K, its matrix has characteristic polynomial

`χ_T(X)=(X^6−1)^4/(X−1)`, degree 23,

with exact factorization over Q

`(X−1)^3(X+1)^4(X²−X+1)^4(X²+X+1)^4`.

**Proof.** The regular 24-dimensional permutation representation is the direct sum of four cyclic six-point representations. Its characteristic polynomial is `(X^6−1)^4`; its invariant constant vector accounts for one `(X−1)` factor outside the 23-dimensional augmentation representation. Since the integer permutation has finite order six, it is semisimple in characteristic zero, and the augmentation decomposition removes exactly that one trivial factor. This yields the displayed polynomial and an ordinary (Q-valued) fixed-subspace dimension **3**. The code checks the explicit 23×23 matrix has sixth power I and that each nontrivial power has trace −1. QED.

**Theorem IV-08 (binary fixed space differs).** On the same integral matrix reduced modulo two, `ker(T−I)` has dimension **4**, not three.

**Proof.** Over F2, a vector constant on any of the four disjoint six-cycles is invariant. Since each six-cycle has even length, its indicator has total sum `6≡0 (mod2)` and belongs to the mod-two augmentation space. The four independent six-cycle indicators therefore give four invariant vectors. The fixed subspace of the full 24-dimensional permutation module already has dimension exactly four, so there can be no fifth. The explicit mod-two elimination of the 23×23 reduced regular matrix gives rank `19`, and hence nullity four. Over Q the four orbit indicators have one linear relation with the augmentation condition `6Σc_i=0`, leaving three invariants instead. QED.

**Typed consequence:** the 23-component central-spinor lift-sign system is naturally a mod-two cohomological **dual** of the integral seam module. One must transpose the induced action when treating sign *cochains* rather than seam *cycles*. The extra characteristic-two invariant is a property of an even-order six-cycle; it is not automatically electric charge, a physical sign gate, or the historical ternary-axis observable.

## 10. Comparison with String Mathematics and Part III

All these objects admit explicit comparative String constructions:

1. **K-coset String:** `s_(r,u)` with `q=g5^r u`, indexed by the chosen outer coset and a full 24-site state. The valid clock comparison is `s_(r+1, u g6)`; no arbitrary mutation outside 2I is implied.
2. **H6 service String:** along each fixed right coset, apply `R(g6)` six times; its exact annihilator divides `E^6−I`. Applied to the seam augmentation, the minimal polynomial is exactly `E^6−I`.
3. **Orientation support String:** `z_(n+1)=H z_n`, where H is the 24×24 loop-support Gram; its exact four-stage recurrence is given in §5.
4. **Shadow contact String:** `w_(n+1)=D w_n`, where D is the 24×24 cross-sheet contact incidence; it obeys `w_(n+2)=36w_(n+1)` for the prescribed comparison. This is not an actual sheet-to-sheet dynamical law.
5. **Fibonacci–Nielsen interface String (Part III):** `(x,y)↦(y,yx)` is a change of free-group generator labels/representation coordinates. It is independent of the `C_g` 30-step carrier action. A map between them is a separate theorem, not a byproduct of both exhibiting Fibonacci or return structures.

The formal 23-generator topology is unchanged. Here we have sharpened its **specific 24-point interface symmetry** and extracted a precise `4×6`, `20+3`, and binary-rational distinction. This gives a typed route for constructing candidate holonomy transport, while leaving its physical interpretation open.

## 11. Explicit counterexamples, limitations and provenance

- **Numbering collision:** Hailo `g5=74`, `g6=8` and the sorted native indices `39`, `118` are equal *only after coordinate matching*. Do not compare bare indices across repos.
- **Group vs coset:** four H6 service gates are right cosets of a cyclic subgroup; three of them need not contain identity and are not subgroups. Their local `x⋆_u y=xu^-1y` arithmetic is basepoint-dependent.
- **Product vs shadow:** σ is an algebra automorphism but not necessarily a simplicial isomorphism between the two *intrinsic nearest-neighbor* graph structures. Original and shadow intrinsic edge sets have 720 edges each and were verified unequal under naïvely shared vertex indices.
- **Clock support vs ordered clock:** generator inversion preserves orbit *supports* but not the ordered map; `C_(g^-1,g6)` is not `C_(g,g6)^-1`.
- **Loop vs seam cycle:** 24 loop-support rows are not the 23 independent interface generators; their 24×120 incidence has rank only 12, while the original/shadow cross-sheet overlap has rank four. Neither readout reconstructs an arbitrary 23-component interface String.
- **Even-characteristic obstruction:** over F2 the fixed-subspace dimension increases from three to four. Do not transfer rational projector formulas with division by six into binary arithmetic.
- **Hypothesis boundary:** six orientations and four clocks have a candidate realization, but no theorem here selects that realization uniquely among all H24 cosets, left/right clocks, ternary-axis hypotheses, or physical states. The 1080-tick schedule remains open.
- **Hardware boundary:** all scalar operation savings and 0-DSP claims require actual RTL, parameter widths, independent testbenches, synthesis, timing and routed measurements. None are claimed from this math alone.

## 12. Independent verification, status, and handoff

Run the complete tests from the release directory:

```bash
python3 verify_h24_clock_interface.py
python3 verify_clock_independent.py
```

The primary implementation uses `native_icosian_exact.py` and its own reproduced Hailo source ordering. The independent implementation uses the separately constructed `native_incidence.py`, including a full subgroup-closure census and direct independent clock-support enumeration. Both run entirely over exact integer pairs; the polynomial checks use native integer matrices, and the 20+3 integral basis uses an integer Bareiss determinant certificate. The archived outputs include the precise Hailo source-ordered generator coordinates, 24×120 support membership, 24×24 original Gram and cross-shadow Gram, six orientations, 23×23 integral core-action, 23 basis pairs, and full execution logs.

**PROVED algebraically:** §§2–3, the general support-set and core-intersection formulas, §7 integral H1/K action, §8 integral augmentation splitting, §9 order-six representation polynomial and characteristic-two distinction, and §6 shadow-contact block formula.

**EXHAUSTIVELY FINITE VERIFIED for the specific 2I source embedding:** Hailo's exact generator identity, 12 conjugate generators, six inverse-pair support partitions, 240 cross-orientation overlaps, 24-support Gram spectrum/minimal polynomial, the independent 120-cell reconstruction and all exact arithmetic controls.

**OPEN:** unique recovery of the author's native six orientations; canonical physical clock choice; 1080-tick total holonomy; relation to measured Hailo RTL; charge/field/force inference; and silicon cost. These are research tasks, not hidden hypotheses.
