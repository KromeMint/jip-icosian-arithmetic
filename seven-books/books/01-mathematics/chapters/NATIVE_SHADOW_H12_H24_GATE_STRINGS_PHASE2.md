# Native shadow holonomy, H12/H24 selection, and four-stage gate Strings

**General Icosian Compute — Mathematical Research, 2026-11-10.** This is an independent working mathematical chapter to be reproduced in full in Book I, Book II and Bridge I. All stated finite enumerations were run with **integer-pair golden arithmetic**, an independent second icosian generator, exact subgroup closures, integer-matrix identities, and exact-rational or modular rank checks. Proofs below define their premises; verified finite identities are not automatically statements about the author's actual four h30 clocks, a physical field, or a fabricated computing capability.

## 1. Exact native premises

Let \(\varphi^2=\varphi+1\). Write a golden value as the integer pair \([a,b]=a+b\varphi\), multiplying as

\[
[a,b][c,d]=[ac+bd,ad+bc+bd].
\]

Represent each of the 120 unit icosian quaternions by four doubled golden coefficient pairs. They form a group \(V=2I\) under exact quaternion multiplication. Golden field conjugation is the coefficient involution \(\sigma[a,b]=[a+b,-b]\). Apply it componentwise to form the shadow group \(W=\sigma(V)\). Their 24-element intersection \(K=V\cap W\) is the rational Hurwitz quaternion subgroup \(2T\). The carrier union \(U=V\cup W\) has \(120+120-24=216\) vertices.

The native 600-cell adjacency on the original carrier is

\[
 u\sim v\iff \langle u,v\rangle=\frac{\varphi}{2},\qquad
 \langle u,v\rangle=\operatorname{Re}(\bar u v).
\]

Use the **same written inner-product test**, evaluated on each carrier and between the two carriers, only when explicitly stated; note that \(\sigma\) transports \(\varphi/2\)-adjacency to \((1-\varphi)/2\)-adjacency, not to itself.

Every outer vertex \(x\in U\setminus K\) is adjacent to exactly three shared-core vertices. Let \(F(x)\subseteq K\) be that unordered three-vertex gate set. There are 96 such distinct gate sets on each outer carrier, and the sets coincide exactly. Thus there is a unique involution \(J\) fixing K pointwise and taking each original-only vertex to the shadow-only vertex with the same gate set. Define the **derived local composite**

\[
G=J\sigma.
\]

Exact census yields \(J^2=\sigma^2=G^3=I\), 24 fixed core vertices and 32 three-cycles on each outer carrier. The local transport \(G\) is **not** the author's defining h30 four-clock operation; the earlier test map \(q\mapsto aqb\) is another conditional operator.

## 2. Why the four ternary drivers coincide with the four H12 spokes of K

**Lemma: left-K equivariance.** For \(k\in K\) and \(x\in U\),

\[
\sigma(kx)=k\sigma(x),\qquad J(kx)=kJ(x),\qquad G(kx)=kG(x).
\]

**Derivation.** Each coefficient of k is rational, so \(\sigma(k)=k\), and field conjugation preserves multiplication. Left multiplication by a unit quaternion preserves \(\operatorname{Re}(\bar u v)\) and permutes K; consequently \(F(kx)=kF(x)\). Uniqueness of the matching outer vertex with a given gate triangle yields \(J(kx)=kJ(x)\), including the trivially fixed K case. Compose the equalities to obtain the identity for G. All 24×216 cases were also checked exactly.

The four nontrivial **right K-cosets** are \(R_i=Kq_i\), each containing 24 original-only vertices. For each representative define \(t_i=q_i^{-1}G(q_i)\). A finite exact check of just the four representatives gives

\[
t_i\in K\cap q_i^{-1}Kq_i,\qquad \operatorname{ord}(t_i)=3.
\]

The equivariance lemma then proves for all 24 vertices of each coset:

\[
\boxed{G(kq_i)=(kq_i)t_i\quad(k\in K).}
\]

The conjugate subgroup \(T_i=q_i^{-1}Kq_i\) is well-defined by the right coset, since replacing \(q_i\) with \(kq_i\) does not change the conjugate. It is a noncore H24 subgroup. Conversely if two right cosets gave the same conjugate then their representatives differ by an element of the normalizer \(N_V(K)=K\), so the cosets would agree. **Hence the four outer right K-cosets correspond bijectively to the four H24 subgroups other than K.** Their core intersections

\[
S_i=K\cap T_i
\]

are exactly the four distinct cyclic order-six subgroups inside K. Each determines a unique order-12 dicyclic subgroup \(D_i\) containing \(S_i\), namely one of the **four H12 connections incident on K** in the five-H24/ten-H12 incidence graph. The native drivers \(t_i\) are order-three generators in these four \(S_i\). This is a proved subgroup-incidence selection, not a claim that the true physical four-clock mechanism has been identified.

Since \(t_i\) lies in both K and \(q_i^{-1}Kq_i\), \(G\) preserves both left- and right-K cosets. It therefore preserves each of their sixteen nonempty size-six outer intersections. Every such sextet splits into **two disjoint G three-cycles**. All four \(D_i\) remain stable as full 12-element **sets**; the other six H12 subgroup sets do not. Stability as a set is not a homomorphism of the subgroup's multiplication.

## 3. Exact complete loop-support selection: h5, h6, H12, H24

A *cyclic coset support* is the unoriented vertex set \(gH\) for a cyclic subgroup H of the specified order. Its transport by G means applying G to each vertex, keeping the *set* of results. This is distinct from transporting a chosen generator, ordered walk or full native clock.

| Original-carrier support family | Total supports | Image is another valid support | Individually fixed supports | Image fails the family test |
|---|---:|---:|---:|---:|
| order-five cyclic cosets | 144 | 0 | 0 | 144 |
| order-six cyclic cosets | 200 | 128 | 32 | 72 |
| order-twelve dicyclic cosets | 100 | 16 | 16 | 84 |
| order-twenty-four tetrahedral cosets | 25 | 9 | 9 | 16 |

**Exact h6 refinement by common-core overlap:**

| \(|R\cap K|\) | Number of h6 supports | Outcome under G |
|---:|---:|---|
| 6 | 16 | All 16 individually fixed (within K) |
| 2 | 72 | All 72 cease being cyclic h6 coset supports at the first step |
| 0 | 112 | 16 individually fixed, 96 cycle through 32 three-state families of valid h6 supports |

The count of h6 supports by core intersection follows from the cyclic subgroup census: K has four cyclic order-six subgroups and the remaining V has six others. For each order-six subgroup H, the number of left cosets meeting K is \(|K|/|K\cap H|\). This gives four groups ×4 meeting cosets =16 meeting in six vertices; six groups ×12 meeting cosets =72 meeting in two vertices; the rest of the 200 supports are disjoint from K. All their image-preservation statements were checked over the full finite families by **two independently developed golden quaternion implementations**.

**The h5 overlap proof reduces to six subgroup checks.** K contains no element of order five. If \(R=gH\) is a left coset of an order-five subgroup and \(gh_1,gh_2\) lay in the same right K-coset, then \(gh_1h_2^{-1}g^{-1}\in K\); for distinct elements this would have order five, a contradiction. Therefore every h5 support has exactly one vertex in each of the five right K-cosets, including one fixed vertex \(k\in K\). Since G preserves these cosets and moves every outer vertex in a three-cycle,

\[
\boxed{R\cap G(R)=\{k\}.}
\]

Moreover \(R=kH\) because the unique K member lies in the left coset, and G commutes with left multiplication by k. Thus \(G(R)=kG(H)\). If G(R) were an h5 coset, then G(H), which contains the identity, would itself be an order-five subgroup. Exact examination of the **six** possible H shows this never happens; this reduces the complete 144-case assertion to six nonmembership witnesses plus the preceding group proof.

**H12 subgroup selection:** four H12 groups meeting K in six elements remain setwise fixed; the other six meet K in four elements each, which are the only elements they retain in their original support after G. **H24 subgroup selection:** K is fixed pointwise; each other H24 subgroup meets its image in precisely six K vertices and is not preserved. In contrast, the **nine K-coset supports** (five left and five right, with shared K counted once) remain fixed under G as sets. The last statements have distinct meanings: cosets and conjugate subgroups are not interchangeable.

## 4. Full String qualifier for a three-step native local transport

For an outer vertex x, the relative right step \(x^{-1}G(x)=t_i\) has order three in K and real scalar part \(-1/2\). Hence the squared chord is exactly

\[
\delta^2(x,Gx)=2-2\operatorname{Re}(t_i)=3.
\]

Shortest-path enumeration in the exact 600-cell adjacency graph gives

\[
\boxed{Q(x,Gx)=(h,\nu,\delta^2)=(4,27,3)}
\]

for all 96 original outer steps: four hops, 27 equally short adjacency routes, and squared chord three. The 24 shared-core vertices are fixed and instead have \(Q=(0,1,0)\). Thus the new ternary transport occupies **one definite class of the previously derived native step qualifiers**. This is a discrete classification and not a physical force/magnitude calibration.

## 5. Nine-gate words and their exact overlap alphabet

Each of the 32 original-only three-step G cycles \(c=\{q,Gq,G^2q\}\) has a temporal core-gate footprint

\[
W_c=F(q)\cup F(Gq)\cup F(G^2q)\subseteq K.
\]

The three constituent gate triangles are pairwise disjoint, so \(|W_c|=9\). These 32 nine-element sets are all distinct. Under left K translation, the 32 trits are permuted and the gate sets translate with them; each of the 24 core vertices therefore occurs equally often. Counting their 32×9 total incidences proves that each core vertex occurs in exactly \(32\cdot9/24=12\) words. Each word contains three gates in each of the three K/Q8 eight-element cosets.

The full 32-choose-two test gives:

| Shared K gates between distinct nine-gate words | Unordered pairs | Squared binary-incidence separation \(\sum_{k\in K}(1_{k\in W_c}-1_{k\in W_d})^2\) |
|---:|---:|---:|
| 0 | 16 | 18 |
| 2 | 144 | 14 |
| 3 | 192 | 12 |
| 5 | 144 | 8 |

This is a **complete exact four-value overlap alphabet** for comparing full three-step histories. Every word has exactly one disjoint partner; those sixteen disjoint pairs are precisely the complementary trits in the sixteen outer six-vertex K-coset intersections. Every word has nine partners with overlap 2, twelve with overlap 3, and nine with overlap 5.

For the corresponding S3 orbit on the shadow carrier, the three shadow vertices have **the same nine-gate footprint** (because J matches individual gate triangles). Thus one nine-gate word labels one six-state original/shadow orbit and does not distinguish its two three-vertex sides; ordered vertices and carrier-side labels must also be retained when reversibility matters.

The squared incidence separation here is a new *whole-loop* qualifier, distinct from a shortest path in the 600-cell. It is an integer obtained from the native gate incidence; do not equate it with an observed field magnitude without a separate derivation.

## 6. A genuine four-stage golden/String operator from the core's multiplication classes

Let A be the exact **24-by-32 binary incidence** whose entry A_{k,c} is one if the core gate k belongs to the nine-gate word W_c. Thus every column has nine ones and every row twelve. Define

\[
H=AA^{\mathsf T}\quad(24\times24),\qquad Z=A^{\mathsf T}A\quad(32\times32).
\]

Both are nonnegative integral Gram operators built **only** from the native gate incidence. In particular, H_{u,v} is the number of three-step G histories visiting both core vertices u and v. The exact full 24×24 count is a function solely of the order of \(u^{-1}v\) in K:

| Order d of \(u^{-1}v\) | 1 | 2 | 3 | 4 | 6 |
|---|---:|---:|---:|---:|---:|
| H_{u,v} | 12 | 0 | 6 | 4 | 3 |

Let C_d be the 24×24 native 0–1 relation matrix C_d[u,v]=1 if ord(u^{-1}v)=d. The core has order census \((1,1,8,6,8)\) for d=(1,2,3,4,6), respectively, and

\[
\boxed{H=12C_1+6C_3+4C_4+3C_6.}
\]

This identity gives a **five-class arithmetic calculus**: multiplying these relation matrices closes among the same five classes. The nontrivial product table, derived by counting exact quaternion intermediates \(w\in K\) that satisfy the two relative-order conditions, is

\[
\begin{aligned}
 C_2^2&=C_1,& C_2C_3&=C_6,&C_2C_4&=C_4,&C_2C_6&=C_3,\\
 C_3^2&=8C_1+C_3+4C_4+3C_6,\\
 C_3C_4&=3C_3+3C_6,\\
 C_3C_6&=8C_2+3C_3+4C_4+C_6,\\
 C_4^2&=6C_1+6C_2+4C_4,\\
 C_4C_6&=3C_3+3C_6,\\
 C_6^2&=8C_1+C_3+4C_4+3C_6.
\end{aligned}
\]

Every product equality holds entry-by-entry on all 24×24 ordered core pairs; the five coefficients can be computed from exactly one representative for each relative element-order class once left translation invariance and the explicit finite class structure are verified. The product tables are also commutative under interchange of factors, as tested exactly; no quaternion multiplication commutativity is assumed.

**Derive the terminating String identity without guessing a polynomial.** Multiply the coefficient vector (12,0,6,4,3) in the five-class algebra. The exact powers in class order (1,2,3,4,6) are:

\[
\begin{array}{r|rrrrr}
H   &12&0&6&4&3\\
H^2 &600&384&513&484&459\\
H^3 &54456&50568&52974&52480&52002\\
H^4 &5703792&5633808&5677452&5668672&5659956
\end{array}
\]

Comparing the five components gives the exact identity

\[
\boxed{H^4-130H^3+2448H^2-7776H=0.}
\]

Factor it *after* the integer derivation:

\[
\boxed{H(H-4I)(H-18I)(H-108I)=0.}
\]

The *same* quartic holds for Z, because \((A^{\mathsf T}A)^j A^{\mathsf T}=A^{\mathsf T}(AA^{\mathsf T})^j\) and also because Z was independently tested entrywise; in general the identity for H with zero constant term implies the same for Z by \(Z^m=A^{\mathsf T}H^{m-1}A\) for \(m\ge1\).

Define the native comparative String iterates \(s_{n+1}=Hs_n\) for a 24-component vector over \(\mathbb{Z}[\varphi]\). Then the exact four-stage Root/Terminator comparison is

\[
\boxed{s_{n+4}-130s_{n+3}+2448s_{n+2}-7776s_{n+1}=0.}
\]

Equivalently, \(E(E-4)(E-18)(E-108)s=0\), where E is the next **incidence iteration**, not the author's h30 physical clock tick. Every coefficient is an integer incidence count; this statement applies to every initial vector in the specified module, not just a selected test seed.

### 6.1 Exact rank and reconstructibility limitation

Exact rational row elimination gives

\[
\operatorname{rank}(A)=\operatorname{rank}(H)=\operatorname{rank}(Z)=18.
\]

Independent modular elimination at primes 101, 103, 257, 1009 gives the same rank 18 as a separate lower-bound certificate. The quartic and exact traces of powers provide an additional independent witness: for H and Z, \(\operatorname{tr}H=288\), \(\operatorname{tr}H^2=14400\), \(\operatorname{tr}H^3=1306944\). The matrices are symmetric, and their annihilating polynomial has distinct rational roots 0,4,18,108; solving the four integer trace/multiplicity constraints gives exactly:

| Eigenvalue | Multiplicity in 24-core H | Multiplicity in 32-word Z |
|---:|---:|---:|
| 108 | 1 | 1 |
| 18 | 8 | 8 |
| 4 | 9 | 9 |
| 0 | 6 | 14 |

Hence **six independent core gate inputs and fourteen independent 32-word inputs are annihilated** by the respective Gram processes. Those are strictly defined *operator kernels*, not physical null states or lost information in the full native machine. Conversely, without retaining independent anchors, a 24-gate observation through Aᵀ cannot reconstruct all 24 arbitrary inputs and a 32-word observation through A cannot reconstruct all 32 arbitrary inputs.

## 7. Boundary and negative-result ledger

1. The **four** H12 star drivers are a verified feature of the specific derived G=Jσ mirror pairing. Their number does not prove they are the author's four h30 clocks or three ternary axes per orientation.
2. The order-3 G action is not an element of order 30 and does not reproduce the full h30 clock hypothesis.
3. G preserves outer right and left K-coset supports, but is not a global carrier adjacency isometry or a quaternion homomorphism. The h5 destruction result is a direct counterexample to any claimed universal support-preservation law.
4. The four-stage gate String is obtained from a **defined positive incidence operator**. It is *not* inferred to be time propagation, material stiffness, charge or field strength by analogy.
5. Rank-18 means a specified measurement loses distinctions; it does not mean the carrier itself is missing six or fourteen vertices.
6. The six-element S3 orbit has a three-step G driver plus a mirror, not a native element of quaternion order six.
7. All coefficients, ordering conventions and scalar domains are explicit. No tolerance, regression, Standard Model constants or empirical normalization enters.

## 8. Verification and independent implementations

The full tests reconstitute all 120 unit quaternions, all 120×120 exact multiplication entries, complete subgroup families, gate matches and both carrier sides. The principal source scripts are:

- `test_shadow_holonomy_interactions.py`: H24/H12 four-star correspondence; all support images of orders 5/6/10/12/20/24, and all H12/H24 subgroup support images.
- `test_ring_selection_rule.py`: complete h5/h6 support selection grouped by size of intersection with K, including 3-step image cycles.
- `test_six_subgroup_reduction.py`: K-left equivariance proof witness and six-case reduction for all h5 support intersections.
- `test_trit_gate_strings.py`: uniform hop Q=(4,27,3), 32 complete trit gate strings, pairwise overlaps, 16 disjoint matched pairs, and 3/3/3 K/Q8 partition.
- `test_gateword_operator.py`: independent exact symbolic spectrum/rank, pairwise overlap histogram, and matching of disjoint gate words with six-node outer supports.
- `test_core_gate_string_polynomial.py`: independently executed rational elimination, all 24² order-class incidence counts, the exact quartic for both 24×24 and 32×32 operators, all basis-string certificates, exact trace moments.
- `test_core_class_fusion.py` / `test_class_algebra_poly.py`: raw five-class multiplication structure and integer coefficient-by-coefficient fourth-stage proof.
- `independent_shadow_holonomy_transport.py` and `independent_core_gate_polynomial.py`: **a separately written native golden-quaternion vertex and multiplication implementation**, recreating all h5/h6 preservation counts, nine-gate words, class operator, quartic, and modular ranks, without importing the primary icosian generator.

All scripts were executed to completion. Captured stdout, script sources, and SHA256SUMS.txt are bundled with this report. Historical source texts were **not modified**. This report does not prove a link to the author's complete native clock equations or any experimental physics prediction.

**Next exact task:** derive incidence and orientation-preserving transport of the 32 nine-gate words under the native icosian inverse and the four author-defined h30 clocks, **once those clock operators have been recovered explicitly from the historical ordered strings**. The verified algebra here is ready to compare against that independent clock definition.