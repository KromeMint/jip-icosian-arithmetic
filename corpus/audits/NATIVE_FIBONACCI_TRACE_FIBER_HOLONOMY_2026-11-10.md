# Native Fibonacci trace-fiber holonomy and transported product tops

**General Icosian Compute · Mathematical research installment · 2026-11-10**  
**Status:** exact general algebraic proofs; independent exhaustive finite verification for the specified 120-unit-icosian group; explicitly unresolved physical/clock interpretation.  
**Source context:** continuation of *Native Fibonacci-indexed Golden Strings and ordered icosian word transport*, preserving the author's Prime/Base/Comparative String definitions, exact golden lane arithmetic and strict distinction between the *tested* two-sided h30 permutation family and the author's intended complete native four-clock architecture.

## 1. Native premises, and nothing more

Let \(R=\mathbb Z[\varphi]\), \(\varphi^2=\varphi+1\), and represent \(a+b\varphi\) exactly by the two-integer pair \([a,b]\). Golden addition and multiplication are

\[
[a,b]+[c,d]=[a+c,b+d],\quad
[a,b][c,d]=[ac+bd,ad+bc+bd].
\]

Let \(G=2I\) be the **exact** group of 120 unit icosian quaternions. Its coordinates are dyadic golden numbers (in the standard carrier construction, doubled coordinates are integral golden pairs); an exact doubled-coordinate quaternion is represented by four golden pairs. The quaternion inverse of a unit \(q\) is its quaternion conjugate, *not* its golden Galois conjugate \(\sigma\) and *not* its antipode \(-q\).

For any \(x,y\in G\), define an ordered Fibonacci-word String with

\[
T(x,y)=(y,yx),\qquad T^{-1}(u,v)=(u^{-1}v,u).
\]

The index-shift construction is a **separately defined native ordered product**; it is not automatically the author's actual four h30 clocks. The finite pair space has \(120^2=14,400\) elements. Earlier independent exhaustive enumeration found 784 complete cycles of this particular map.

## 2. Division-free three-golden-pair trace top (FTH-01)

For \(x,y\in G\), define **doubled scalar traces**

\[
A=x+x^{-1}=2\operatorname{Re}(x),\quad
B=y+y^{-1}=2\operatorname{Re}(y),\quad
C=2\operatorname{Re}(xy).
\]

Here \(A,B,C\in R\), with **no readout division by two**. Since every unit quaternion satisfies

\[
y^2-By+1=0,
\]

multiplication on the right by \(x\) gives \(y^2x=Byx-x\). Taking scalar parts, using \(\operatorname{Re}(yx)=\operatorname{Re}(xy)\), yields

\[
2\operatorname{Re}(y^2x)=BC-A.
\]

Therefore the exact three-register top is

\[
\boxed{\tau(A,B,C)=(B,C,BC-A).} \tag{FTH-01}
\]

**No normalization or multiplication-by-a-decimal-\(\varphi\) is involved.** This is a polynomial operator on the full \(R^3\), whose **physically represented finite image** \(\mathcal T=\pi(G\times G)\) is only a subset. The inverse polynomial map on the whole algebraic domain is

\[
\boxed{\tau^{-1}(U,V,W)=(UV-W,U,V).} \tag{FTH-02}
\]

Checking \(\tau\tau^{-1}=\tau^{-1}\tau=I\) is direct integer-pair substitution. Crucially, *invertibility of the trace-top update does not mean injectivity of the map from full quaternion pairs to trace triples*.

### The native third-order invariant (FTH-03)

Define the integral-golden cubic

\[
\boxed{\mathcal J(A,B,C)=A^2+B^2+C^2-ABC.} \tag{FTH-03}
\]

Under \(\tau\),

\[
\begin{aligned}
\mathcal J(B,C,BC-A)
 &=B^2+C^2+(BC-A)^2-BC(BC-A)\\
 &=B^2+C^2+B^2C^2-2ABC+A^2-B^2C^2+ABC\\
 &=\mathcal J(A,B,C).
\end{aligned}
\]

Thus the **comparative String of the cubic itself terminates immediately**:

\[
\boxed{\Delta\mathcal J_n=\mathcal J_{n+1}-\mathcal J_n=0.} \tag{FTH-04}
\]

For \(x=a+\mathbf u\), \(y=b+\mathbf v\) with pure-imaginary quaternion vectors, \(c=\operatorname{Re}(xy)=ab-\mathbf u\cdot\mathbf v\). The standard quaternion product identities themselves give

\[
\operatorname{Re}(xyx^{-1}y^{-1})=1-2\|\mathbf u\times\mathbf v\|^2.
\]

Using \(\|\mathbf u\|^2=1-a^2\), \(\|\mathbf v\|^2=1-b^2\), and \(\mathbf u\cdot\mathbf v=ab-c\), expand:

\[
\|\mathbf u\times\mathbf v\|^2=(1-a^2)(1-b^2)-(ab-c)^2
=1-(a^2+b^2+c^2-2abc).
\]

Substitute \(A=2a\), \(B=2b\), \(C=2c\). It follows exactly that

\[
\boxed{\mathcal J=2+2\operatorname{Re}(xyx^{-1}y^{-1}).} \tag{FTH-05}
\]

The right-hand side explains why, on the 120-unit carrier, the invariant lies in the **nine-element commutator-scalar alphabet**. The polynomial \(\mathcal J\) and its preservation are general algebraic identities, while the **nine-valued** statement is specific to this finite carrier.

## 3. Exact image and reconstruction boundary (FTH-06)

Construct the carrier as 8 coordinate axes, 16 all-half vertices and 96 even-permuted golden vertices, multiply **all 14,400 ordered pairs** in exact doubled golden coordinates, and record their triples \((A,B,C)\). Complete finite enumeration produces:

| Quantity | Exhaustive exact result |
|---|---:|
| Full ordered quaternion pairs | 14,400 |
| Distinct native trace triples | **261** |
| Distinct closed traces under \(\tau\) | **25** |
| Simultaneous \(G\)-conjugacy classes of pairs | **296** |
| Trace triples containing one such class | 226 |
| Trace triples containing two such classes | **35** |

The last two lines explain the difference \(296-261=35\). All 35 doubled trace fibers have 120 pairs each, split into two 60-pair simultaneous-conjugation orbits. **A trace triple usually represents many specific quaternion pairs, even when it contains only one conjugacy class.** No trace-only state can reconstruct the absolute carrier orientation.

The exact fiber-cardinality census gives an independent cardinality check:

| Pairs over one trace triple | Number of trace triples |
|---:|---:|
| 1 | 4 |
| 12 | 48 |
| 20 | 16 |
| 30 | 6 |
| 60 | 152 |
| 120 | 35 |
| **Total triples** | **261** |

Weighted by their fibers, this accounts for all \(4+48\cdot12+16\cdot20+6\cdot30+152\cdot60+35\cdot120=14,400\) full states.

### Independent group-theoretic proof that there are 296 conjugation orbits

Conjugating a pair by \(g\in G\) fixes precisely those pairs whose two entries belong to its centralizer \(C_G(g)\); the number fixed is \(|C_G(g)|^2\). Exact native multiplication yields the complete order/centralizer census:

| Element order | Number | Centralizer size |
|---:|---:|---:|
| 1 | 1 | 120 |
| 2 | 1 | 120 |
| 3 | 20 | 6 |
| 4 | 30 | 4 |
| 5 | 24 | 10 |
| 6 | 20 | 6 |
| 10 | 24 | 10 |

Count pair classes by orbit-counting:

\[
\frac{2\cdot120^2+40\cdot6^2+30\cdot4^2+48\cdot10^2}{120}
=\boxed{296}.
\]

This is a proof from the exact finite-group centralizer ledger, independent of the direct orbit-partition code. The **261** distinct trace values and **35** two-class fibers still require their separate exhaustive exact trace enumeration.

### Exact sector classification of the 35 ambiguities

Every one of the 35 two-conjugacy-class trace states generates one of the *proper nonabelian* subgroups in this finite group:

| Generated subgroup size | Ambiguous trace states | Golden invariant \(\mathcal J\) |
|---:|---:|---|
| H8 | 1 | \(0\) |
| H12 | 6 | \(1\) |
| H20 | 12 | six each at \(\varphi^2\) and \(2-\varphi\) |
| H24 | 16 | \(2\) |

For the H20 row, the exact coefficient pairs are \([1,1]\) and \([2,-1]\), respectively; their displayed scalar expressions above use \(\varphi^2=1+\varphi\). **This is a classification of the explicitly generated groups of the source pairs, not an assertion that every same-trace pair is equivalent under a native geometric mirror.** By contrast, all 152 trace states whose pairs generate the full 120-element group contain exactly one simultaneous \(G\)-conjugacy class (of size 60).

## 4. Properly defined trace-fiber holonomy (FTH-07)

Let \(\pi:G^2\to\mathcal T\) send \((x,y)\) to its three native doubled scalar registers. The exact identity in §2 is the commuting diagram

\[
\boxed{\pi\circ T=\tau\circ\pi}. \tag{FTH-07}
\]

Consider any base trace cycle \(t_0\to t_1\to\cdots\to t_{L-1}\to t_0\) of minimal length \(L\). The fiber over \(t_0\) is a finite set \(\pi^{-1}(t_0)\). Define the **actual return permutation on this fiber** by

\[
\boxed{\mathscr H_{t_0}=T^L\big|_{\pi^{-1}(t_0)}.} \tag{FTH-08}
\]

This restriction is a permutation because \(T\) is bijective and the base trace returns after \(L\) steps. If one fiber member has orbit length \(r\) under \(\mathscr H\), it has full paired-word orbit length **exactly** \(Lr\). Proof: the projection of any return must complete an integer number of base circuits, and the minimal integer number is by definition the fiber-return period \(r\).

The complete set of 25 trace base cycles has periods

| Base trace period | Number of base circuits |
|---:|---:|
| 1 | 2 |
| 2 | 1 |
| 3 | 1 |
| 4 | 3 |
| 6 | 5 |
| 7 | 2 |
| 10 | 3 |
| 12 | 3 |
| 21 | 2 |
| 30 | 3 |
| **Total** | **25** |

Every complete return permutation on its corresponding fiber has been enumerated. Its cycle lengths belong to **1,2,3,4,5**, and the resulting 784 full paired-state word circuits have exactly the earlier reported complete length census. Some particularly useful exact examples (these are *selected cases*, not all cases at that base length):

- one **1-step** trace cycle is covered by full paired-word **3-step** circuits (H8-generated sector);
- a **4-step** trace cycle has a **4-fold** return, yielding **16-step** paired-word circuits (H24-generated sector);
- a **7-step** trace cycle has a **2-fold** return, yielding **14-step** circuits (full 2I sector);
- a **10-step** trace cycle has a **5-fold** return, yielding **50-step** circuits (full 2I sector);
- a **30-step** trace cycle has a **5-fold** return, yielding **150-step** circuits (full 2I sector).

This is **nontrivial fiber holonomy for an explicitly defined operator and observation map**, not an analogy derived from shared numbers. It neither asserts nor denies that the author-defined h30/1080 physical clock uses this particular \(T\).

The complete 25×fiber return-census, including multiplicities and exact golden invariant, appears in `trace_cycles_25.csv`; every one of the 261 trace states appears in `trace_states_261.csv`.

## 5. Golden Galois shadow acts *within* the finite trace atlas (FTH-09)

On an individual golden coefficient pair \(p=[u,v]\), the exact field involution is

\[
\sigma([u,v])=[u+v,-v].
\]

It preserves sums and products, and therefore commutes with the polynomial top:

\[
\boxed{\tau(\sigma A,\sigma B,\sigma C)=\sigma(\tau(A,B,C)).}
\]

The full finite enumeration shows a **stronger, carrier-specific property**: applying \(\sigma\) to all three coordinates of any one of the 261 original trace states yields *another state in the same 261-state set*, even though \(\sigma(G)\ne G\) as sets of quaternion vertices (they share only the 24 rational-unit quaternion core).

The induced action on the 25 base trace cycles is classified exactly:

| Galois action on trace circuits | Number of trace circuits |
|---|---:|
| Pointwise fixed (every trace state fixed) | 9 |
| Invariant circuit, Galois is half-period translation | 6 |
| Exchanged with a different same-length circuit | 10 (5 pairs) |
| **Total** | **25** |

**Proof of allowed types:** on a base trace circuit of length \(L\), \(\sigma\) commutes with \(\tau\). If the circuit is mapped to itself, \(\sigma\) must act as a cyclic shift by some \(s\); since \(\sigma^2=I\), \(2s\equiv0\pmod L\). Thus \(s=0\), or \(s=L/2\) for even \(L\). The above exact counts then follow from the finite enumeration. In particular, 49 of the 261 trace states are fixed pointwise by \(\sigma\); the other 212 form 106 exchanged pairs.

**Meaning boundary:** a Galois map on the *trace coordinates* need not be an actual within-original-carrier vertex map. It is a well-defined comparison between the original and shadow mathematical realizations, not by itself an extra h30 clock.

## 6. A rigorous no-go for naive clock/word interoperation (FTH-N1)

Take the previously tested, *restricted* h30 candidate permutation

\[
C_{a,b}(q)=a q b,\quad a,b\in G,\quad\operatorname{ord}(a)=5,\quad\operatorname{ord}(b)=6.
\]

A tempting but generally wrong construction is to apply \(C\) to each member of a Fibonacci-word pair and then multiply them with the **unchanged ordinary quaternion product**. For any \(x,y\in G\),

\[
C(yx)=a y x b,\qquad C(y)C(x)=a y b a x b.
\]

Cancel the invertible factors in their written order. They are equal **if and only if** \(ba=1\). But this would force \(b=a^{-1}\) and hence \(\operatorname{ord}(b)=\operatorname{ord}(a)\), contradicting \(6\ne5\). Therefore

\[
\boxed{C(yx)\ne C(y)C(x)\quad\text{for EVERY }x,y\in G\text{ and EVERY candidate }(a,b).} \tag{FTH-N1}
\]

This is a general algebraic negative result, not a finite test failure. The 480 candidate operators were additionally checked and all failed even on the identity-pair control. **Never silently treat a two-sided affine group permutation as a group-multiplication automorphism.**

## 7. The corrected transported product (FTH-10)

Define \(e_C=ab=C(1)\), which is a group element, and the **frame-relative binary product**

\[
\boxed{u\star_C v=u\,e_C^{-1}\,v.} \tag{FTH-10}
\]

Associativity follows without commuting factors:

\[
(u\star v)\star w=u e_C^{-1}v e_C^{-1}w=u\star(v\star w).
\]

Its identity is \(e_C\), not the original quaternion identity \(1\); check \(u\star e_C=e_C\star u=u\). The inverse relative to \(\star_C\) is \(e_Cu^{-1}e_C\).

For all ordered pairs,

\[
\begin{aligned}
C(y)\star_C C(x)
&=(a y b)(ab)^{-1}(a x b)\\
&=a y b\, b^{-1}a^{-1}a x b\\
&=a y x b=C(yx).
\end{aligned}
\]

Thus \(C:(G,\cdot)\to(G,\star_C)\) is an exact algebraic isomorphism. The **properly transported Fibonacci-word top** satisfies

\[
\boxed{T_{\star_C}\bigl(C(x),C(y)\bigr)=\bigl(C(y),C(y)\star_C C(x)\bigr)=(C\times C)T(x,y).}
\]

There is no fitted normalization or additional physical parameter: the compensating element is the image of the original identity under the chosen carrier transformation itself.

### H12/H24 coset consequences

If \(H\le G\) is any subgroup (including H12 or H24), then \(C(H)=\{a h b:h\in H\}\) is a **subgroup of the transported product algebra** \((G,\star_C)\), because \(C\) is an isomorphism; its identity is \(ab\). This image **need not be a subgroup under the ordinary product**, though in special cases it can be. Consequently, preserving a transported H12/H24 algebra is a different question from preserving an H12/H24 **ordinary subgroup subset**, and from preserving the exact ordered h30 traversal.

### The precise finite 480-to-98 collapse

The product \(\star_C\) depends only on \(e_C=ab\), not on the separate factors \(a,b\). Exhaustively generating every 24 order-five and 20 order-six element choice yields exactly **98 distinct** products \(\star_C\), all with identities of orders 3, 4, 5 or 10:

| Order of transported identity \(e_C\) | Different identities | Maps per identity |
|---:|---:|---:|
| 3 | 20 | 6 |
| 4 | 30 | 4 |
| 5 or 10 | 48 | 5 |
| **Total** | **98** | **480 contributing maps** |

This is an **exact finite reduction of algebraic product types**, not a reduction of the 480 distinct vertex permutations into 98 equivalent clocks. The identity and example generator pair for every distinct product appears in `twist_identities_98.csv`.

## 8. Fifteen-tick antipode changes the native product (FTH-11)

For the tested family, left and right multiplication commute as **actions**, so

\[
C^t(q)=a^t q b^t,\qquad e_t=C^t(1)=a^t b^t.
\]

Since the generator orders are 5 and 6, \(a^{15}=1\) and \(b^{15}=b^3=-1\) (the latter is the unique order-two element of \(2I\)). Thus

\[
\boxed{e_{15}=-1,\qquad e_{30}=1.}
\]

Every \(e_0,\ldots,e_{29}\) is distinct: if \(a^t b^t=a^s b^s\), cancellation implies \(a^{t-s}=b^{s-t}\). This element lies in the intersection of cyclic subgroups of relatively prime orders 5 and 6, hence is 1. Therefore \(t-s\) is divisible by 5 and 6, so \(t\equiv s\pmod{30}\).

Transporting multiplication by the tick iterates gives \(u\star_t v=u e_t^{-1} v\). In particular,

\[
\boxed{u\star_{15}v=-uv,\qquad u\star_{30}v=uv.} \tag{FTH-11}
\]

And the exact, otherwise easy-to-miss sign control is

\[
(-y)\star_{15}(-x)=(-y)(-1)(-x)=-(yx)=C^{15}(yx).
\]

Naively multiplying the antipodal states with the original product instead gives \((-y)(-x)=yx\), the **wrong lifted sign**. So a half-clock return can preserve the abstract transported product while reversing the ordinary product sign. This is an exact double-cover bookkeeping result, *not* a derivation of a charge sign, physical force or new clock family.

## 9. Exact verification, negative controls, and incomplete connections

Two distinct native integer-golden icosian implementations were used. The first generates 120 quaternions and enumerates 14,400 pair states, 261 trace states, 25 trace circuits, conjugacy and full fiber-return partitions. The second constructs quaternions with independently authored scalar/vector multiplication code and reproduced the same independent counts, golden top identity, Burnside count, Galois trace orbit action, and the transported product results. Additional tests checked all 480 candidate h30 permutations, 98 transported product types, all full ordered pairs for a representative map, and every candidate's 15/30-tick central sign.

**Verification is explicit, but it is not a statement of physical implementation**. The test sources, actual logs, checksum manifest and deterministic machine-readable 261/25/98 ledgers are attached in the companion reproduction package. Mathematical results such as the invariant, the no-go and transported product are universal proofs over their defined domains; the values 261, 25, 296, 98 and the specific cycle counts are **finite carrier-specific censuses**, not universal group theorems.

**Negative controls retained:** (i) ordinary product covariance fails for every order5/order6 candidate; (ii) the original quaternion pair is not reconstructible from three scalar registers; (iii) field conjugation is not a vertex automorphism of the single original 120 carrier; (iv) product return for the *transported algebra* is not a proof of physical holonomy; (v) scalar commutator invariance does not imply equality of ordered commutator elements; (vi) no hardware LUT/power/speed benefit can be inferred from state-count reduction without a matched implementation.

## 10. Next exact mathematical task

The next actual native-clock step must specify the author's **ordered** four-clock transition and its action on the relevant pair, H12/H24, and shadow objects. For that derived transition, check whether the observation map \(\pi\) remains equivariant, whether a locally transported product exists, and whether the fiber-return permutation is nontrivial. The present \(\tau\)-top provides a completely specified reference and a stringent negative test for the restricted two-sided candidate.

**No historical source documents or existing core equations were modified to establish this result.**