# String Holonomy, Part III — Fibonacci–Nielsen Interface Calculus, Flat Gauge Classification and Exact Recurrence Grammar

**Native mathematics research, 2026-11-11.** This is a complete standalone mathematical installment for Books I and II and Bridge I. It continues, but does not replace, the established Prime/Base/Comparative String framework, the exact Golden Arithmetic, the 600-cell simplicial boundary calculus, and the 23-interface-cycle proof. The objects called “connections” below are explicitly specified **mathematical group-valued transports**, not measured physical fields or the author’s as-yet-unidentified h30/1080 clock system.

**Primary verification:** `verify_nielsen_icosian.py`; **independent geometric/group cross-check:** `verify_interface_flatness_independent.py`; **independent pure-integer recurrence generator:** `verify_universal_string_annihilators.py`. Their scripts, source generators, outputs, logs and checksums are in this research package. No decimal φ approximations enter any proof witness.

## N-01. Native typed starting point

The original String Mathematics definitions are retained. A **Prime String** is a seed and recursively specified successor rule, not necessarily the number-theoretic primes. A **Base String** is obtained by applying a named operation to that parent. A **Comparative Substring** takes neighboring or several successive samples, including difference, sum, ratio where defined, product, and the explicitly *ordered* group comparisons below. A **split** retains separated channels such as sign and magnitude rather than discarding either. A Root/Terminator/Ghost claim always names its comparator: for the standard power base `n^k` under the ordinary difference `Δ`, `Δ^k(n^k)=k!` and `Δ^(k+1)(n^k)=0`. It does **not** apply to arbitrary Prime Strings or to group-word comparative descendants.

Start with `R=Z[φ]` and `φ²=φ+1`. The native pair `[a,b]=a+bφ` obeys `[a,b][c,d]=[ac+bd,ad+bc+bd]`, `φ[a,b]=[b,a+b]`, and the golden automorphism `σ[a,b]=[a+b,-b]`. The 120 unit golden quaternions of the 600-cell form the finite noncommutative group `G=2I`. Multiplication, conjugation, inversion, `-1` and σ are **different** typed operations. An element of `G` is a quaternion on the *original* carrier; `σ(q)` is in the shadow carrier `σ(G)`, which meets `G` in the shared 24-point core.

Let `A` and `B` each be the full boundary simplicial complex of a 600-cell, abstractly isomorphic to a 3-sphere. In the 216-vertex union `X=A∪_K B`, only the 24 common rational-coordinate vertices `K={k_0,...,k_23}` are identified. No additional cross-carrier edge is silently added. Two edge structures must be distinguished: **Model M**, where each half uses its intrinsic 600-cell nearest neighbors; and **Model S**, where the shadow edge complex is transported by σ from the original. They have different shadow edges. Results based only on the intersection being 24 points hold for either; statements that σ exchanges paths are stated only for Model S.

## N-02. The 23 generators are genuine interface loops (topology and integral certificate)

Choose paths `A_j:k_0→k_j` wholly within `A`, and `B_j:k_0→k_j` wholly within `B`, for `j=1,...,23`, and define based loops `ℓ_j=A_j(B_j)^{-1}`. Each half is simply connected. Collapsing the two simply connected vertex-spaces to two vertices with 24 parallel joining links preserves the fundamental-group calculation. A spanning tree contains one link; each of the remaining 23 links gives one independent free generator. Thus

`π_1(X,k_0) ≅ F_23 = ⟨ℓ_1,...,ℓ_23 | no relations⟩`.

For an independent **integral**, rather than merely mod-p, certificate, give an original oriented edge `u→v` the integer cochain `α_i(u→v)=[v=k_i]-[u=k_i]` and give all shadow edges zero. It is closed on original triangles by telescoping and closed on shadow triangles by zero. Its pairing with `ℓ_j` is `α_i(A_j)-α_i(B_j)=δ_ij`. Hence the 23 loops are independently detected over `Z`; the free-group argument shows there are no additional loop generators. The homology is `H_1(X;Z)=Z^23`. The prior exact witnesses include the 23 explicit routes and their identity 23×23 integral pairing matrix.

## N-03. Every 23-tuple is a complete **based** flat interface connection

For a finite group `G`, the free-group universal property gives a unique homomorphism

`ρ:F_23→G` with `ρ(ℓ_j)=h_j` for every chosen tuple `(h_1,...,h_23)∈G^23`.

There are exactly `|G|^23=120^23` such **based** representations. No relation among the interface generators constrains their labels. Conversely, the 23 labels recover the representation on every word by ordered multiplication: `ρ(ℓ_{i_1}^{e_1}...ℓ_{i_m}^{e_m})=h_{i_1}^{e_1}...h_{i_m}^{e_m}`, with no commutations inserted. This is a complete representation-reconstruction theorem, not a claim that 23 scalar values reconstruct the underlying 216 vertices or an unspecified physical field.

**Exact connection construction.** Put identity transports on every original directed edge. Choose a frame `g_B` on the shadow half with `g_B(k_0)=1`, `g_B(k_j)=h_j^{-1}`, and choose arbitrary values on shadow-only vertices. Define the shadow edge transport `U_B(u→v)=g_B(v)g_B(u)^{-1}`. A path wholly within either half has identity holonomy around every contractible closed loop because the products telescope. But the original path `A_j` has identity transport and the shadow return path `(B_j)^{-1}` transports by `g_B(k_0)g_B(k_j)^{-1}=h_j`. Thus the interface loop has holonomy `h_j`. Arbitrary choices of the 23 labels are all realized by connections flat on each entire half.

**No false pure-gauge inference.** There is no globally defined single frame on the *joined* complex that restricts to both different local frames when some `h_j≠1`; those are precisely the nontrivial gluing degrees. A connection given by one global `g(v)g(u)^{-1}` has identity holonomy on **every** closed path. Local flatness and global nontrivial interface holonomy are compatible because `K` is disconnected as an intersection.

**Finite test:** the second exact icosian program constructed the two 120-site graphs, checked their 720+720 edges, found all 23 interface loops, assigned 23 labels including noncommuting `i,j`, reconstructed every loop return, and checked all 1,200+1,200 triangular boundary loops have identity transport.

## N-04. The free-group Fibonacci–Nielsen theorem

On `F_23` define the endomorphism `T` by

`T(ℓ_1)=ℓ_2`, `T(ℓ_2)=ℓ_2ℓ_1`, and `T(ℓ_j)=ℓ_j` for `j≥3`.

It is an **automorphism**, because it has the explicit two-sided inverse

`T^{-1}(ℓ_1)=ℓ_1^{-1}ℓ_2`, `T^{-1}(ℓ_2)=ℓ_1`, and `T^{-1}(ℓ_j)=ℓ_j` for `j≥3`.

Indeed, applying `T` to `ℓ_1^{-1}ℓ_2` yields `ℓ_2^{-1}(ℓ_2ℓ_1)=ℓ_1`; applying it to `ℓ_1` yields `ℓ_2`. Applying the inverse to `ℓ_2ℓ_1` yields `ℓ_1(ℓ_1^{-1}ℓ_2)=ℓ_2`. No abelianization assumption was used. This is the Fibonacci **Nielsen transformation** of a free generating pair, extended to the remaining 21 generators by the identity.

Evaluating a based representation with `ρ(ℓ_1)=x`, `ρ(ℓ_2)=y` gives the exact coordinates

`(x,y) ↦ (y,yx)`, inverse `(u,v) ↦ (u^{-1}v,u)`.

The subgroup generated by the pair is invariant: `⟨y,yx⟩=⟨x,y⟩`, because `x=y^{-1}(yx)` and `y` is available. The subgroup generated by all 23 labels also stays unchanged. Thus this transformation preserves the native H12, H24, Q8 and full-2I sectors when they are present as generated subgroups; it does not make an arbitrary 24-cell **coset** into a subgroup.

**Critical interpretation:** `T` is a legal reordering/change of the free-group generating coordinates of a flat interface representation. A physical clock would require a separately specified operator that advances that representation. We have proved an operator available to the mathematics; we have **not** proved Hailo’s or the author's h30/1080 clock implements it.

## N-05. The formal Fibonacci String and its finite icosian evaluation

Define positive words `w_0=a`, `w_1=b`, `w_{n+2}=w_{n+1}w_n`. Their lengths satisfy `L_0=L_1=1`, `L_{n+2}=L_{n+1}+L_n`, so `L_n=F_{n+1}` by the Fibonacci initial conditions. This is an identity in the *free monoid* on `(a,b)`; every letter remains present because no inverse letters occur in these formal words. For a finite-group evaluation `a↦x,b↦y`, cancellations and group relations can identify many long words. No compression of arbitrary formal words is inferred from that finite evaluation.

For `x,y∈2I`, the 14,400 ordered pair states are permuted bijectively by `T`. Exhaustive exact enumeration yields 784 circuits, lengths `{1,3,4,6,8,12,14,16,20,24,42,48,50,60,150}`. The complete length multiplicities are recorded in `nielsen_results.json` and `nielsen_circuits_784.csv` and verified in two independent mathematical workflows. This is the **same existing Fibonacci-word census**, now proved to arise from a free-group automorphism acting on interface connection labels. It is not a separately invented clock census.

## N-06. Exact scalar trace top and commutator invariant, without assuming commutativity

Let `x,y∈2I`, let `tr(q)=q+\bar q=2Re(q)∈Z[φ]`, and define `A=tr(x)`, `B=tr(y)`, `C=tr(xy)`. For unit quaternion `y`, `y²−B y+1=0` by multiplying `y+y^{-1}=B` by `y`. Then

`tr(y²x)=tr((B y−1)x)=B tr(yx)−tr(x)=BC−A`, since the real quaternion trace is cyclic for products of two factors.

Therefore the Nielsen move induces the **division-free Golden-pair polynomial update**

`(A,B,C) ↦ (B,C,BC−A)`.

It is invertible on these triples: `(B,C,D)↦(BC−D,B,C)`. Set `J=A²+B²+C²−ABC`. Direct expansion gives `J(B,C,BC−A)=J(A,B,C)` using only commutative central Golden arithmetic.

For a derivation of what `J` measures, write `x=a+u`, `y=b+v` with imaginary vectors `u,v`. Unit norm gives `|u|²=1−a²`, `|v|²=1−b²`, and `C=2(ab−u·v)`. Quaternion multiplication gives `Re(xyx^{-1}y^{-1})=1−2(|u|²|v|²−(u·v)²)`. Substitute the three preceding expressions; after cancelling the fourth-order terms,

`2Re([x,y]) = A²+B²+C²−ABC−2 = J−2`.

Hence `J=2+tr([x,y])`. Equivalently, under Nielsen,

`[y,yx]=y[x,y]^{-1}y^{-1}`;

inversion and conjugation preserve real quaternion trace, proving `J` is invariant. Every one of the 14,400 ordered pairs passed both the Golden-pair polynomial identity and the commutator formula. **J is a scalar invariant, not a complete reconstruction of `(x,y)`.**

## N-07. A proof of the 296 gauge classes and the exact 261-trace boundary

A change of frame at the common basepoint acts simultaneously on every label: `(h_1,...,h_23)↦(g h_1 g^{-1},...,g h_23 g^{-1})`. Distinct tuples related in this way represent the same **unbased** flat connection. Therefore

`Hom(F_23,2I)/2I = (2I)^23 / (simultaneous conjugation)`.

For `r` generators, Burnside's counting lemma gives

`N_r = (1/120) Σ_{g∈2I}|C_{2I}(g)|^r`.

The nine **actual** icosian conjugacy classes have sizes `1,1,12,12,12,12,20,20,30`. Their corresponding centralizer sizes are `120,120,10,10,10,10,6,6,4`, as follows directly from orbit–stabilizer: centralizer size equals `120/class_size`. Grouping the 120 elements by centralizer yields the exact general formula

`N_r = [2·120^r+48·10^r+40·6^r+30·4^r]/120`.

At `r=1`, `N_1=9`, agreeing with the nine classes. At `r=2`, `N_2=296`. At `r=23`, the same expression counts all 23-generator unbased flat connection types. **This gauge quotient is distinct from the 120^23 based representations.** It follows entirely from group enumeration and Burnside, with no fitted or physical constants. The `r=2` result was also checked by independently enumerating all 296 simultaneous-conjugation orbits of actual quaternion pairs.

The trace top maps the 296 two-generator conjugacy orbits to only **261** trace triples. Exactly 226 triples label one conjugacy orbit and 35 triples label two different orbits. Thus **there is no inverse trace-only map** back to all flat two-generator connection types. An explicit pair of inequivalent same-trace quaternion configurations is recorded in `explicit_trace_ambiguity.json`, with full exact quaternion coefficients and orbit sizes. Its witnesses are checked under *every* one of the 120 simultaneous conjugations, not merely compared visually.

## N-08. Three different “shadow/inverse” operations: an exact order-of-operations test

**(i) Golden coefficient Galois** `σ(a+bφ)=a+b(1−φ)` is a ring automorphism and extends coordinatewise to quaternion multiplication: `σ(yx)=σ(y)σ(x)`. It takes elements of original `2I` into the shadow `σ(2I)` and commutes with the Nielsen word evaluation. It is **not** global negation and does not generally preserve the intrinsic nearest-neighbor edge graph.

**(ii) Quaternion inversion** is an anti-homomorphism `(yx)^{-1}=x^{-1}y^{-1}`; its effect on a word cannot be implemented by preserving multiplication order.

**(iii) In Model S only, geometric original/shadow interface exchange** swaps the chosen routes `A_j` and `B_j` and induces the free-group automorphism `S(ℓ_j)=ℓ_j^{-1}` on **each generator**. Importantly, `S(ℓ_iℓ_j)=ℓ_i^{-1}ℓ_j^{-1}`, whereas `(ℓ_iℓ_j)^{-1}=ℓ_j^{-1}ℓ_i^{-1}`. `S` is a homomorphism determined by free generator images, **not** group inversion of every evaluated word.

For a two-generator icosian representation, compare the two coordinate actions:

`S T(x,y)=(y^{-1},x^{-1}y^{-1})`,
`T S(x,y)=(y^{-1},y^{-1}x^{-1})`.

They agree iff `xy=yx`. Counting all 14,400 exact icosian pairs yields **1,080 commuting** and **13,320 noncommuting** cases. This is an explicit failure of naive exchange/Nielsen commutativity. In Model M the intrinsic shadow edges are not the image under σ of original edges, so a geometric swap is **not** automatically a simplicial automorphism of that model; do not apply the Model-S statement there without new incidence proof.

## N-09. All 23 central spinor lifts: an exact binary String module

The quotient map `2I→2I/{±1}≅A5` has two-element kernel `{1,−1}`. Since `F_23` has **no relations**, each choice of 23 `A5` holonomies lifts independently to exactly `2^23=8,388,608` **based** 2I representations. The set of lifts is a torsor under `Hom(F_23,{±1})≅(Z/2)^23`. This proof is constructive: choose either preimage of each generator, then extend the assignment to all free-group words; there are no relators on which a choice could fail.

Write relative lift signs for the first two generators as bits `(r,s)`. Under the Nielsen move, because `−1` is central, they evolve exactly by

`(r,s)↦(s,r+s mod 2)`.

The `(0,0)` pair is fixed, and `(1,0)→(0,1)→(1,1)→(1,0)` has period three. The other 21 bits are untouched. On the complete 23-bit sign-lift space this gives `2^21` fixed states and `2^21` **three-cycles** (each containing three sign states): `2^21+3·2^21=2^23`.

The pair's group commutator is unchanged if either input is multiplied by `−1`. For `i,j∈Q8⊂2I`, `[i,j]=−1`: this is a nontrivial spinor holonomy that acts trivially by adjoint conjugation. **These signs are relative to a chosen lift.** There is no canonical global multiplicative `2I→{±1}` “sign of the quaternion,” so this is not by itself a physical sign trit or charge grading.

## N-10. The *minimal universal* constant-coefficient String recurrences

Every finite permutation `T` on a set `X` induces an invertible **linear operator** `P` on the vector space of all scalar-valued functions on `X`: `(Pf)(x)=f(Tx)`. A cycle of length `L` gives a cyclic block with minimal polynomial `X^L−1`, because all `L` cyclic basis states occur before return. For disjoint cycles, the minimal polynomial is the least common multiple of these polynomials. This is a full proof, not a numerical eigenvalue fit.

The cyclotomic factorization `X^L−1=∏_{d|L}Φ_d(X)` gives an **integer-only polynomial generator**: the minimal polynomial is the product of exactly those `Φ_d` for which at least one cycle length is divisible by `d`. Integer polynomial multiplication and exact monic division construct the factors without evaluating a root or φ. The independent program verifies for **each** cycle length that the resulting coefficient polynomial reduces to zero modulo `X^L−1` and proves minimality by exhibiting a cycle requiring each factor.

For all 14,400 pair states: the least common return period is `8,400`, while the minimal universal polynomial `p_pair(E)` has **degree 252**. Its exact 252-stage integer coefficients and cyclotomic factor indices are in `universal_annihilators.json`.

For the 261 trace states: the least common return period is `420`, while the minimal universal polynomial `p_trace(E)` has **degree 54**. The trace permutation is a quotient of the full pair permutation, and `p_trace` divides `p_pair` exactly over the integers. Every scalar observable sampled along the associated finite-state trajectory obeys its respective universal recurrence.

**Reconstruction boundary:** minimal *universal temporal recurrence* degree is not spatial storage dimension, not the minimal recurrence for every particular String, and not an implementation cost. A 54-stage trace relation does not reconstruct 261 arbitrary initial scalar observables, much less 14,400 quaternion pairs. No association between the 8,400/420 return periods and the historically proposed 1,080-tick clock is established.

## N-11. An exact noncommutative defect/repair comparator

For any group-valued String `h_n`, define the **left ordered recurrence residual**

`d_n^L=h_{n+2}(h_{n+1}h_n)^{-1}`.

Then `h_{n+2}=d_n^L h_{n+1}h_n`, and the whole String is uniquely reconstructed from `h_0,h_1` and all ordered `d_n^L` by induction. The corresponding right residual is `d_n^R=(h_{n+1}h_n)^{-1}h_{n+2}` and satisfies `d_n^R=p_n^{-1}d_n^L p_n`, where `p_n=h_{n+1}h_n`. Unless the residual is central relative to `p_n`, the two residual registers are **not interchangeable**. An unrecorded residual cannot be reconstructed from just the clean recurrence and two anchors.

**Explicit Q8 failure of naive Fibonacci-exponent injection.** Let `h_0=i`, `h_1=j`, and at the first recurrence step insert a left residual `d_0=j`; use identity residuals thereafter. The clean sequence has `h_4^{clean}=j`, and the actual injected sequence also has `h_4^{inj}=j`, while multiplying the clean state by the naive `d_0^{F_3}=j²=−1` gives `−j`, not `j`. Every equality is exact in the quaternion multiplication table and checked by the source program. Thus a noncentral defect does **not** have a general scalar/Fibonacci-exponent Green function. Repair requires retaining the ordered injection grammar, not inferring independent additive contributions.

## N-12. What is and is not established

**Proved abstractly:** the rank-23 free group and its representation classification; Nielsen automorphism/inverse; subgroup preservation; the trace-top polynomial and Fricke identity; Burnside count of gauge classes; the central-lift torsor; the minimal-polynomial theorem for finite permutations; and ordered residual reconstruction. These are derived within named mathematical domains.

**Exhaustively verified for the native finite group:** all 120 quaternions, 14,400 pair moves, 784 word orbits, 296 gauge pair orbits, 261 scalar trace states and their 35 ambiguous fibers, 1,080/13,320 exchange cases; all 23 freely assigned loop transports with 2,400 flat triangle checks; complete 252- and 54-stage integer annihilators. The scripts directly implement separate constructions and include failing controls.

**Not established:** that the author's actual six orientations / four h30 arbiter loops / 1,080-tick clock furnish the Nielsen automorphism; that interface holonomies are physically induced rather than chosen connection labels; that an edge-density or curvature observable equals a trace top; that the finite-state recurrence reduces hardware storage; that any FPGA timing/power/LUT advantage is achieved. No original Golden Arithmetic, String Mathematics primary file, or deployed IAM RTL is overwritten by this chapter.

**Further exact proof targets:** identify real clock loop words in the `ℓ_j` basis; calculate the induced endomorphisms on `F_23` and test whether they are automorphisms; map native edge transport to the 23 interface labels without inserting fitted gates; test the clock-map action on the 23-bit sign-lift module; and produce an injection-aware RTL oracle with identical arithmetic/scale assumptions before making a hardware claim.
