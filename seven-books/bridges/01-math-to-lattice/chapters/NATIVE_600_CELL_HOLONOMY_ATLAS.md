# The native 600-cell holonomy atlas — exact first complete group/class/coset layer

**General Icosian Compute — Book I / Book II / Bridge I working mathematical chapter**  
**Date:** 2026-11-10  
**Proof and evidence boundary:** The *120-element carrier group*, its nine pair/geodesic classes, the finite subgroup families, the exact two-sided test-operator family, its subgroup-coset return maps, and the nine-class algebra are fully specified and tested. **The author's four native clock circulations, six-orientation hypothesis, complete 1080-tick phase grammar, physical field laws, and the open host defects are NOT thereby reconstructed.** This atlas must not silently redefine those objects.

## 0. Native building blocks and notation

Let \(\varphi^2=\varphi+1\) and \(\psi=1-\varphi\). Represent \(a+b\varphi\) exactly by the integer pair \([a,b]\), with

\[
[a,b][c,d]=[ac+bd,\,ad+bc+bd],\quad
\varphi[a,b]=[b,a+b],\quad
\sigma[a,b]=[a+b,-b].
\]

Every quaternion coordinate is a doubled pair, representing \((a+b\varphi)/2\). Quaternion multiplication uses \(i^2=j^2=k^2=ijk=-1\), retaining order. The **carrier** \(G=2I\) is the exact set of 120 unit quaternions formed by:

* eight signed coordinate axes;
* sixteen vectors \((\pm1,\pm1,\pm1,\pm1)/2\);
* ninety-six even permutations of \((0,\pm1,\pm\varphi,\pm(\varphi-1))/2\), with independent nonzero signs.

All 14,400 ordered quaternion products close in \(G\). The element-order census is \(1:1,2:1,3:20,4:30,5:24,6:20,10:24\). **No individual icosian has order 12, 15, 24 or 30.** Such numbers can characterize subgroups, induced permutations, or paths, which must be named separately.

The scalar product is the actual quaternion inner product

\[
\langle u,v\rangle=\operatorname{Re}(u^{-1}v).
\]

The original geometric nearest-neighbor graph has \(u\sim v\) precisely when \(\langle u,v\rangle=\varphi/2\). Define the **native pair qualifier** \(Q(u,v)=(h,\nu,\delta^2)\): shortest adjacency-hop count, number of shortest vertex-paths, and exact squared chord \(\delta^2=2-2\langle u,v\rangle\). This is a geometry operator, **not** a fitted physical field strength.

## 1. Exact nine-class theorem — the central native topology (ATLAS-01)

**Theorem.** The nine distinct \(Q\)-classes of the complete 600-cell graph are exactly the nine conjugacy classes of \(2I\), viewed through the relative element \(r=u^{-1}v\).

| Label | Per-vertex size | Element order of \(r\) | \(h\) | Shortest routes \(\nu\) | \(\delta^2\) |
|---|---:|---:|---:|---:|---|
| \(K_0\) | 1 | 1 | 0 | 1 | \(0\) |
| \(K_1\) | 12 | 10 | 1 | 1 | \(2-\varphi\) |
| \(K_2\) | 12 | 5 | 2 | 1 | \(3-\varphi\) |
| \(K_3\) | 20 | 6 | 2 | 3 | \(1\) |
| \(K_4\) | 12 | 10 | 3 | 1 | \(1+\varphi\) |
| \(K_5\) | 30 | 4 | 3 | 8 | \(2\) |
| \(K_6\) | 12 | 5 | 4 | 1 | \(2+\varphi\) |
| \(K_7\) | 20 | 3 | 4 | 27 | \(3\) |
| \(K_8\) | 1 | 2 | 5 | 12 | \(4\) |

**Proof of class identification.** The quaternion scalar part of \(u^{-1}v\) is invariant under conjugation of that relative element. The explicit 120 golden coordinate values yield exactly nine distinct scalar parts and the respective cardinalities \(1,12,12,20,12,30,12,20,1\). For every representative \(r\), direct multiplication enumerates its stabilizing centralizer \(C_G(r)\). Its order is 120 for \(r=\pm1\), 10 for the four size-12 classes, 6 for the two size-20 classes, and 4 for the size-30 class. The orbit-stabilizer count \(120/|C_G(r)|\) therefore equals the entire scalar-level cardinality in every case. Consequently each scalar level is one complete conjugacy class, not an accidental union. Finally, exact breadth-first traversal and shortest-route recurrence over all 120 roots show that each scalar level has the unique \((h,\nu)\) displayed above. This checks all 14,400 ordered pairs; it is a finite exhaustive proof witness for this explicit carrier.

The 600-cell has nearest-neighbor shell counts \((1,12,32,42,32,1)\). The split into **nine** classes is finer than these six graph distances because some distances contain distinct shortest-route multiplicities.

## 2. Nine native class operators — complete integer multiplication algebra (ATLAS-02)

For each conjugacy class \(C_i\), define the **formal class sum** in the integral group algebra

\[
K_i=\sum_{g\in C_i}g.
\]

This is distinct from a 120-vertex operator with one row per vertex; the latter is its regular-action representation. Conjugation permutes each class internally, hence every \(K_i\) commutes with every group element and therefore with every other \(K_j\). The exact multiplication law is

\[
\boxed{K_iK_j=\sum_{k=0}^8N_{ij}^{k}K_k},
\qquad
N_{ij}^{k}=\#\{(a,b)\in C_i\times C_j:ab=w\},\ w\in C_k.
\]

The count is independent of the chosen \(w\in C_k\), since simultaneous conjugation bijects the factor pairs. Thus **all \(N_{ij}^{k}\) are nonnegative integers, with no arbitrary parameter**. The exact 9×9×9 multiplication tensor is supplied as `class_algebra.json` and checked entrywise by **two independent implementations**. The complete 81 ordered products commute as they must, and associativity was checked on the derived nine-dimensional regular multiplication matrices.

In particular, if \(A=K_1\) is the original 12-neighbor class and \(B=K_4\) is its Galois-corresponding 12-neighbor class,

\[
\begin{aligned}
A^2&=12K_0+5K_1+K_2+3K_3,\\
B^2&=12K_0+3K_3+5K_4+K_6,\\
AB=BA&=K_2+2K_5+K_6+3K_7.
\end{aligned}
\]

The third identity counts exact mixed-color two-step routes and was independently checked against **all 14,400** corresponding 120×120 adjacency-product entries. **Important negative result:** these class-average operators commute. A noncommuting oriented physical holonomy cannot be inferred from their central algebra alone; it needs an additional *ordered* connection operator.

## 3. All nine class channels from ONE native adjacency operation (ATLAS-03)

Let the same symbol \(A\) denote the 120×120 integer adjacency matrix induced by \(K_1\). The nine vectors \(K_0,A,A^2,\ldots,A^8\) have nine independent integer class-coefficient columns: their 9×9 determinant is

\[
\boxed{1794974714265600\ne0}.
\]

Since the entire class algebra has dimension nine, these nine powers span its rational coefficient space. The first dependence is at the ninth power. Exhaustive class convolution gives the exact minimal polynomial

\[
\boxed{
A(A-12I)(A-3I)(A+2I)(A+3I)
(A^2-6A-36I)(A^2-4A-16I)=0.
}
\]

This is equivalent to the *integer-only recurrence polynomial*

\[
\begin{aligned}
P(X)={}&X^9-20X^8+39X^7+940X^6-1584X^5\\
&-18360X^4-3456X^3+103680X^2+124416X.
\end{aligned}
\]

As \(\varphi+\psi=1\), \(\varphi\psi=-1\), the exact roots are

\[
0,12,3,-2,-3,6\varphi,6\psi,4\varphi,4\psi.
\]

The spectrum of the actual 120-vertex integer adjacency matrix has multiplicities respectively \(25,1,16,36,16,4,4,9,9\). **Verification of multiplicities:** for each integer \(n=0,\ldots,8\), the trace of \(A^n\) in the 120-element regular representation is \(120\) times the identity coefficient of the \(n\)th group-class product. This yields exact moments \((120,0,1440,7200,76320,691200,7034400,72576000,773690400)\). Solving the exact nine-root moment system gives the displayed nonnegative integer multiplicities, summing to 120. No floating-point eigenvalue fit was used.

**String Mathematics connection.** For *every* vector-valued String generated by \(s_{n+1}=A s_n\), regardless of its initial golden integer or quaternion payload coefficients (with the adjacency acting centrally and additively), the complete ninth-order comparative relationship is

\[
\boxed{P(E)s=0},
\]

with \(E\) the forward lineage shift. The **universal minimal operator polynomial** has order nine; *particular initial Strings may require fewer than nine states*. A class operator's being polynomially derivable from \(A\) over the fraction field does **not** mean its hardware representation is zero-cost or requires no division if one explicitly reconstructs it from the power basis. The native integral class-sum basis remains available directly.

## 4. Exact Galois-shadow graph duality (ATLAS-04)

The golden field involution acts coefficientwise:

\[
\sigma(a+b\varphi)=(a+b)-b\varphi.
\]

It sends the original group \(G\) to a second 120-element quaternion group \(G^\sigma\). The two share exactly 24 rational (Hurwitz) quaternions, giving a union of \(120+120-24=216\) vertices. **\(\sigma\) is not quaternion inversion, nor the antipode \(q\mapsto-q\), nor in general a vertex permutation of the original G.**

Since golden conjugation respects quaternion multiplication and additive scalar products,

\[
\langle\sigma(u),\sigma(v)\rangle
=\sigma\!\left(\langle u,v\rangle\right).
\]

Using the same geometric nearest-neighbor condition \(\langle x,y\rangle=\varphi/2\) on **each** 600-cell, the complete nine-class exchange is

\[
\boxed{K_1\leftrightarrow K_4,\qquad K_2\leftrightarrow K_6},
\]

with \(K_0,K_3,K_5,K_7,K_8\) fixed as *class labels*. This permutes the entire exact multiplication tensor:

\[
N_{\sigma(i),\sigma(j)}^{\sigma(k)}=N_{ij}^k
\]

for all **729** class-structure entries. This class-algebra automorphism is not a claim that the two 600-cells occupy identical Euclidean edges.

**Concrete edge diagnostic.** An original nearest edge has dot product \(\varphi/2\). Its golden image has dot product \(\psi/2\), which belongs to the shadow's **three-hop, one-shortest-path** class, *not* to its nearest-neighbor graph. Conversely, a pair in the original \((h=3,\nu=1)\) class becomes a shadow nearest edge. Thus two 12-regular, disjoint edge colors are canonically associated with the carrier, and their class sums are precisely \(A=K_1\) and \(B=K_4\). Their mixed two-step counts follow the exact \(AB\) identity above.

**Negative control:** treating Galois conjugation as an ordinary 600-cell nearest-edge-preserving automorphism is false, witnessed by every one of the original 1,440 directed nearest-edge pairs.

## 5. Exact subgroup and conjugation hierarchy (ATLAS-05)

Independent subgroup reconstructions give the full order-count census:

| Group order | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 12 | 20 | 24 | 120 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Number of subgroups | 1 | 1 | 10 | 15 | 6 | 10 | 5 | 6 | 10 | 6 | 5 | 1 |

The **five H24** groups are binary tetrahedral \(2T\), each of order 24. The **ten H12** are dicyclic \(\mathrm{Dic}_3\), each of order 12. There are five Q8 subgroups of order eight, ten cyclic order-six subgroups, and six cyclic order-five subgroups. The 24 rational common vertices \(K=G\cap G^\sigma\) form a particular H24 subgroup. Conjugating \(K\) by every \(g\in G\) produces all five H24 groups. For each cyclic order-six subgroup \(S\), **the normalizer \(N_G(S)\) is an H12 subgroup**; the ten normalizers produce all H12 groups. This second construction was verified using an independent quaternion implementation, rather than relying on two-generator closure.

For any two distinct H24 subgroups \(T_i,T_j\), the intersection \(T_i\cap T_j\) is a cyclic order-six subgroup contained in exactly one H12 subgroup \(D_{ij}\). Therefore the five H24 labels support exactly ten H12 connection labels, one per unordered H24 pair. H12–H12 intersections have order two if the edges share an endpoint and order four if disjoint. This gives the previously proved line-graph/Petersen incidence system; it is not a statement that D_ij is a subgroup of T_i or T_j.

## 6. Precise candidate h30 operator and its limits (ATLAS-06)

For a chosen ordered pair \((a,b)\in G^2\) with \(\operatorname{ord}(a)=5\) and \(\operatorname{ord}(b)=6\), **define the test operator**

\[
C_{a,b}(q)=aqb.
\]

Its iterates are exactly \(C^n(q)=a^n q b^n\), since left and right actions commute. For all \(q\),

\[
C^{15}(q)=a^{15}qb^{15}=q(-1)=-q,
\qquad C^{30}(q)=q.
\]

To prove the minimal period of every vertex: \(C^t(q)=q\) implies \(a^t=q b^{-t}q^{-1}\) and hence \(\operatorname{ord}(a^t)=\operatorname{ord}(b^t)\). If \(5\nmid t\), the left order is five, while the right order divides six and cannot be five. Thus \(5\mid t\); then \(a^t=1\) forces \(b^t=1\), hence \(6\mid t\). Therefore \(30\mid t\), proving every orbit has length exactly 30 and the 120 vertices form **four** such circuits.

There are 24 choices of order-five \(a\) and 20 order-six \(b\), giving 480 *parameterized candidate operators* and 1,920 parameterized oriented 30-circuits. They have 240 distinct **unoriented vertex supports**, but their ordered traversals are generally different. Their local one-tick pair qualifier is constant along each circuit because \(C_{a,b}\) is a quaternion isometry. The full 1,920-loop qualifier census is:

| \(Q\)-class of one clock step | Number of 30-circuits |
|---|---:|
| \(K_1\), nearest graph edge | 240 |
| \(K_2\), two hops/one route | 240 |
| \(K_4\), three hops/one route | 240 |
| \(K_5\), three hops/eight routes | 480 |
| \(K_6\), four hops/one route | 240 |
| \(K_7\), four hops/27 routes | 480 |

### 6.1 Four-loop signatures: a new derivation from the nine-class algebra

**Stronger theorem:** the four 30-circuits of any single candidate operator always occupy four **different** geodesic step classes; there are exactly two possible four-class signatures, distinguished by the conjugacy class of the chosen order-five generator \(a\):

| Order-five generator class | Four distinct orbit-step classes | Number of \((a,b)\) maps |
|---|---|---:|
| \(a\in K_2\) | \(K_1,K_2,K_5,K_7\) | \(12\times20=240\) |
| \(a\in K_6\) | \(K_4,K_5,K_6,K_7\) | \(12\times20=240\) |

**Proof without sorting the observed 480 outputs.** Let \(b\in K_3\) be any fixed order-six generator. For a starting quaternion \(q\), the one-step geometric class of \(q\mapsto aqb\) is determined by

\[
\langle q,aqb\rangle=\operatorname{Re}(q^{-1}aqb).
\]

Set \(y=q^{-1}aq\). As \(q\) ranges over all 120 vertices, \(y\) visits every element of the conjugacy class of \(a\) with the same multiplicity \(|C_G(a)|=10\). Two rows of the **already proved integer class algebra** are

\[
\begin{aligned}
K_2K_3&=5K_1+5K_2+2K_5+3K_7,\\
K_6K_3&=5K_4+2K_5+5K_6+3K_7.
\end{aligned}
\]

Fix one particular \(b\in K_3\), whose class has twenty elements. The number of \(y\in K_i\) for which \(yb\in K_j\) is

\[
\frac{N_{i3}^{j}|K_j|}{|K_3|}.
\]

The quotient is exact **integer counting**: all \(b\) in their conjugacy class have the same count by conjugation. For the four nonzero terms in either displayed product, this quantity evaluates to \(3\) (because the class sizes are 12, 12, 30, 20 in matching order). Each such \(y\) has ten preimages \(q\), therefore each of the four classes occurs at precisely \(3\times10=30\) starting vertices. The candidate map has four 30-cycles and, being an isometry, has a constant step class on each cycle. Hence exactly **one 30-cycle per indicated class**. This derives the two signatures independently of an empirical 480-map sweep. Both independent implementations additionally verified the signatures for all 480 maps.

The golden class involution exchanges \(K_2\leftrightarrow K_6\) and \(K_1\leftrightarrow K_4\), while fixing \(K_3,K_5,K_7\). Thus it exchanges these two mathematical signature families. **This is a verified candidate-family Galois correspondence, not a classification of the author's complete clock orientations.**

Thus only \(240/1920=12.5\%\) of parameterized candidate circuits traverse nearest-neighbor edges. **Clock tick is not synonymous with nearest-neighbor graph edge.**

**Boundary:** This is the exhaustive \(\operatorname{ord}(a)=5\) × \(\operatorname{ord}(b)=6\) *test family*, not the author's full four-clock, six-orientation, 1080-tick or physical clock definition. The test operator repeats after 30 ticks; its 1080th iterate is simply its 36th completed return, without proving any new phase structure.

## 7. The full transported-subgroup coset bundle (ATLAS-07)

For any subgroup \(H\le G\), distinguish a **left coset** \(gH\) and a **right coset** \(Hg\). One candidate tick acts on these sets by the exact identities

\[
\boxed{C(gH)=(agb)(b^{-1}Hb)},\qquad
\boxed{C(Hg)=(aHa^{-1})(agb)}.
\]

These follow by moving the fixed outer factors past each element of the set; no assumption of commutativity is made. Consequently, the *subgroup label* of a transported left coset is conjugated by \(b^{-1}\), while that of a transported right coset is conjugated by \(a\). They are not the same operation.

Among the H24 labels, \(a\) induces one 5-cycle; \(b^{-1}\) induces a 3-cycle plus two fixed labels. Among H12 labels, \(a\) induces two 5-cycles; \(b^{-1}\) induces three 3-cycles and one fixed label. These actions were checked across all 480 candidate maps. For H24, the fixed labels are precisely the two H24 subgroups containing the cyclic group generated by \(b\); for H12 the fixed label is the unique H12 containing that cyclic order-six subgroup.

**Important correction to naive coset counting:** five *conjugate H24 subgroups* all share the identity, while five *left cosets of one fixed H24* partition all 120 vertices. Those are different five-element collections.

Enumerate the union of the cosets of **every conjugate subgroup** of a given family; the induced candidate tick permutes this finite bundle. All 480 ordered generator pairs produce the following identical exact return profiles:

| Subgroup family | Subgroup copies | Cosets per subgroup | Total bundle cosets | Coset-set return cycles |
|---|---:|---:|---:|---|
| Cyclic H5 | 6 | 24 | 144 | \(4\times6+4\times30\) |
| Cyclic H6 | 10 | 20 | 200 | \(4\times5+12\times15\) |
| Q8 / H8 | 5 | 15 | 75 | \(5\times15\) |
| Dic3 / H12 | 10 | 10 | 100 | \(2\times5+6\times15\) |
| 2T / H24 | 5 | 5 | 25 | \(2\times5+1\times15\) |

These counts are for *coset subsets*, not disjoint subsets covering G once: the bundle combines multiple conjugate subgroup partitions. One vertex can inhabit many members of a bundle. They are also not hypothetical subgroups of orders 15 or 30.

**Why the short returns are exact:** All H6, H8, H12 and H24 subgroups contain central \(-1\). Hence \(C^{15}(gH)=-gH=gH\) as a vertex **set**, so their bundle periods divide fifteen. H5 lacks \(-1\), hence its coset sets cannot be fixed at t=15: they return at periods 6 or 30. This proves the period restrictions before enumeration; the exact multiplicities above come from the complete coset-table sweep.

### 7.1 Fiber monodromy: the coset returns while its vertices do not

For the tested operator, all vertices belong to 30-cycles. If a coset \(S\) returns **as a set** after a minimal \(\ell\mid30\) ticks, the internal map \(C^\ell|_S\) decomposes into cycles of length \(30/\ell\). The exact internal return signatures are:

| Bundle | Coset-set period \(\ell\) | Number of coset-set orbits of that period | Permutation on each returned coset |
|---|---:|---:|---|
| H5 | 6 | 4 | one 5-cycle |
| H5 | 30 | 4 | five fixed vertices |
| H6 | 5 | 4 | one 6-cycle |
| H6 | 15 | 12 | three 2-cycles |
| H8 | 15 | 5 | four 2-cycles |
| H12 | 5 | 2 | two 6-cycles |
| H12 | 15 | 6 | six 2-cycles |
| H24 | 5 | 2 | four 6-cycles |
| H24 | 15 | 1 | twelve 2-cycles |

**Example:** A complete 24-element H24 coset can return to the *same set* after five clock ticks, but its 24 individual vertices are still moving as **four six-step cycles**. This is a concrete distinction between geometric return, configuration return and local-state return. The table was directly verified for a representative candidate map; its period profiles were independently checked across all 480 pairs, and the internal cycle lengths follow from the proven free 30-step vertex action.

## 8. All thirty orthogonal partners: the exact relative-frame transport (ATLAS-08)

The **orthogonal neighbor set** at a vertex \(q\) is

\[
\mathcal O(q)=\{w\in G:\langle q,w\rangle=0\}
               =q\mathcal C_4,
\]

where \(\mathcal C_4\) is the *entire 30-element conjugacy class of order-four pure-imaginary icosians*. It is not an order-30 quaternion subgroup. The two-sided test operator is an isometry, so \(C(\mathcal O(q))=\mathcal O(Cq)\) for all 120 seats; this was verified explicitly.

For a partner \(w\in\mathcal O(q)\), define the two distinct relative elements \(x=q^{-1}w\) and \(y=wq^{-1}\). Under \(q'=aqb\), \(w'=awb\), direct ordered multiplication gives

\[
\boxed{x'=b^{-1}xb},\qquad \boxed{y'=aya^{-1}}.
\]

The first action on the 30 order-four elements consists of **ten 3-cycles**; the second of **six 5-cycles**. This follows from their conjugation orders dividing three and five respectively (the central cube \(b^3=-1\) acts trivially), and no order-four element commutes with either chosen noncentral generator (their centralizers contain only orders dividing six and ten). The complete exact 30-element permutation check passed.

These are two *relative-coordinate* actions on the same orthogonal scope, not a claimed identification with four physical h30 clocks, and not an independent five-/three-state physical field.

## 9. Inverse, antipode, Galois, and genuine holonomy are distinct (ATLAS-09)

1. **Antipode:** \(\alpha(q)=-q\). On each original graph it preserves pairwise adjacency and all \(Q(u,v)\) when applied to both endpoints. It coincides with \(C^{15}\) in the restricted candidate family.
2. **Quaternion inversion:** \(\iota(q)=q^{-1}=\bar q\) for unit quaternions. Applied to both endpoints it preserves \(Q\); it changes ordered multiplication by reversing factors, \((xy)^{-1}=y^{-1}x^{-1}\). It exchanges left and right cosets.
3. **Golden Galois:** \(\sigma([a,b])=[a+b,-b]\) coefficientwise. It sends G to Galois-shadow \(G^\sigma\), changes nearest-edge classes as in §4, and preserves quaternion-product order because it is a coefficient-field automorphism.
4. **Candidate tick:** \(C_{a,b}(q)=aqb\). Under inversion, \(\iota C_{a,b}\iota(q)=b^{-1}qa^{-1}\): the multiplication sides swap. Under Golden Galois, \(\sigma C_{a,b}\sigma^{-1}\) is \(q\mapsto\sigma(a)q\sigma(b)\) on the shadow group. Neither identity proves that \(\iota\), \(\sigma\) or the antipode is the author's four-clock shadow operation.
5. **Pure-frame return:** If relative frame transport is defined only by \(U_{m\leftarrow n}=q_mq_n^{-1}\), its product around *any* closed vertex circuit telescopes to the identity. Therefore the appearance of a loop or a nonzero quaternion commutator does **not** establish nontrivial geometric holonomy unless a separately defined, gauge-consistent connection rule has a nontrivial return map.

**Needed but not yet established:** An exact source-derived four-clock successor map, phase/orientation selector, independent tertiary phase, and transport of every 30-partner neighborhood and H12/H24 junction across the author's full h30 / possible 1080-tick history. There is no need to rename the established group-theoretic structures to make up missing clock operators.

## 10. Prior 216-vertex inverse/shadow layer — explicitly scoped

Previously executed exact studies (separate reproducible packages) establish: the shared 24-element rational subgroup, nine size-24 cosets in the 216-element union relative to the chosen common subgroup, a three-core-neighbor original/shadow matching and a specific local gate reflection \(J\). The composition \(J\sigma\) yielded 64 three-cycles outside the fixed core, and their temporal three-state sum vanished. A later core-incidence history operator on 32 trit histories obeyed a fourth-order relation and had rank 18 in its specified 24-state gate space. These results are **not being rerun or silently re-proved in the present atlas**; their full original scripts and logs remain in the earlier shadow-phase proof packages and standalone chapters.

The new nine-class Galois duality is compatible with that construction but must not be identified with the *local reflection* J. The three operations \(\sigma\), J and quaternion inversion have different domains and incidence effects.

## 11. Hailo's latest engineering checkpoint — factual ledger, not mathematical proof

The screenshot supplied on 2026-11-10 reports all five named RTL testbenches (`tb_zforce_class`, `tb_zweak`, `tb_zcolour`, `tb_zforce4`, `tb_orbit_engine_z`) passing in both `typical` and `off` modes with the planted faults firing. It also reports five host checks with return code 0: `r40_force_law`, `r12_partner_sets`, `rung_resolution`, `notation_map`, `pick_s_literal`.

**Two host tests remain reported defects, return code 1:** `rho_hat_moments` (81/120 numbering gate) and `curv_e_edge_graph` (Milnor + F1's curvature-edge closure). The source explicitly says these are *real defects, not regressions*. They have **not** been overridden by any atlas result.

The screenshot's xck26 OOC resource snapshot reports 0 DSP and 0 BRAM across its listed modules. Some lines report positive WNS; others have no WNS. These are **source-reported isolated synthesis measurements**, not evidence here of final routed power, all-clock timing, end-to-end deployment or physical orbital validity. The screenshot also notes an isolated OOC generic-leakage contamination corrected before its tabulation; the underlying logs have not been reproduced in this session.

**Specific falsifiable curvature-edge diagnostic suggested by §4:** for every contested edge, record the original nearest predicate \(\langle u,v\rangle=\varphi/2\), the transported golden predicate \(\langle\sigma(u),\sigma(v)\rangle=\psi/2\), and the independently defined shadow-native nearest predicate \(\langle\sigma(u),\sigma(v)\rangle=\varphi/2\). They are *not equivalent*. If the failing host closure mixes them, it would be a mathematical domain mismatch; if it uses a correctly typed rule already, the failure remains for separate investigation. **No causal diagnosis is claimed without source and negative-control reproduction.** Similarly, an index/numbering mismatch at 81/120 needs an explicit bijection between vertex values and numbering before any renumbering is justified.

An earlier independent H30 multi-sheet handoff in `KromeMint/icosian-216-coresident` reports local tick projection preserved over 25,920 plate/slot positions, with A+B full-state cycles 540×30, 36×90 and 36×180. Its distinction between local quaternion return and plate-sheet return must be preserved: a 180-cycle can have the same quaternion and a different plate halfway through. **Those historical hardware/permutation checks were not rerun in this mathematical sweep.**

## 12. Separate statuses, negative controls and next formal obligations

**Proved by explicit finite algebra plus complete enumeration:** the nine class equalities; native class multiplication and associativity; nine-stage minimal polynomial/spectrum; Galois distance-class permutation; exact 480-family candidate orbit decomposition; H5/H6/H8/H12/H24 coset-bundle transport and fiber return; order-four relative-frame 10×3 and 6×5 actions; independent normalizer construction of H12/H24.

**Verified observations from supplied engineering material (not independently reproduced):** five RTL testbenches agree across both debug modes; the five clean host gates; xck26 OOC resource numbers; residual orbital comparisons and their unresolved discrepancies; historical 216-sheet covering simulations.

**Negative/prohibitive results:** Galois shadow does not preserve the nearest-edge graph; group-class averages commute and cannot by themselves encode a noncommuting oriented transport; no 2I element is order 15 or 30; coset set-return is not vertex return; a pure-frame closed path gives identity holonomy; two real host failures remain open.

**Open, not promoted:** the actual four native h30 clocks, six ternary orientations, full 1080-tick signed phase sequence, top/field couplings and complete nontrivial return maps; why the two screenshot host gates fail; whether the nine-class operator is **the exact resolvent** implemented in Hailo's R40/force RTL (requires an equation-to-equation and RTL-to-arithmetic correspondence); any new silicon advantage or physical law.

### Reproducibility contract

Included in the companion ZIP are two independently written exact icosian/group constructions, four new executable audit scripts with their logs, full class structure constants, machine-readable summaries, the complete chapter and SHA-256 hashes. The native 600-cell basis comes from actual doubled golden coefficient pairs; all graph and group tests use exact Python integers. `class_algebra.py` additionally uses SymPy **only** for exact symbolic integer/rational rank, polynomial factorization and golden-root spectral-multiplicity verification, not as an imported physical axiom, numerical fitter or finite-geometry oracle. The fully independent comparison of all 729 class constants uses standard-library-only arithmetic.

**Research decision:** Publish this as an exact *first atlas layer* and retain a proof gate on every further physical, clock or compute interpretation.