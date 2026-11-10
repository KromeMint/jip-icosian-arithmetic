# Native nested-loop overlap census: h30, h5, h6, inverse and Galois shadow

> **Clock-definition correction (2026-11-10).** The two-sided map `C_{a,b}(q)=a q b`, `ord(a)=5`, `ord(b)=6`, is a **specific test family / candidate realization** of 30-step carrier permutations. **It is not the definition of the Prime Framework's native clock architecture.** The author's clock model concerns an h30 equatorial band coordinating four distinct clocks, with inverse/orthogonal-shadow relations and nested servicing holonomies; its complete native transition/transport rule remains under reconstruction. All enumerations below are conditional on the explicit `C_{a,b}` construction, never asserted to exhaust the author's clocks. A 30-cycle orbit in `Sym(V)` must also not be confused with an element of order 30 in `2I` or with a particular H12/H24 subgroup. Do not transfer the parameterized census to the four-clock architecture without deriving an exact correspondence.

**Date 2026-11-10.** A full finite enumeration in exact integer-pair golden quaternion arithmetic. The self-contained execution code and raw log are in the current session artifact `holonomy_nested_overlap_2026-11-10.zip`, alongside a more extensive report. This chapter is a **standalone mathematical reference**, repeated inside every materially relevant book and bridge; no imported physical equations or numerical fitting enter its derivation.

## Construction

Let `V=2I` be the native 120-element group of unit icosian quaternions, defined with coordinates in `Q(φ)`, `φ²=φ+1`. A cyclic ring of size `k` is the **unoriented vertex support** `gH` or `Hg`, where `H=⟨h⟩≤V` and `ord(h)=k`, `k∈{5,6}`. The six order-5 subgroups produce **144 distinct h5 ring supports**, and the ten order-6 subgroups produce **200 distinct h6 supports**. The families of all left and all right coset **supports are identical**, although orientation and chosen generators can differ. Quaternion inversion maps each of these ring families to itself.

The two-sided candidate primary permutation under examination is `C(q)=a q b` with `ord(a)=5`, `ord(b)=6`. Across all 480 ordered choices, there are four 30-step circuits per choice: 1920 parameterized circuits, or **240 distinct unordered 30-vertex supports**. The census exhausts this particular h30 family but does not exhaust all closed graph walks.

An overlap count `|A∩B|` means shared quaternion **vertices**, not a common directed edge or a proven physical interaction.

## The entire native ring-intersection census

For distinct same-type rings, count unordered pairs; for h5×h6, count pairs with distinct type labels.

| Ring pair | Share 0 vertices | Share 1 | Share 2 | Total |
|---|---:|---:|---:|---:|
| h5–h5 | 8496 | 1800 | 0 | 10296 |
| h5–h6 | 21600 | 7200 | 0 | 28800 |
| h6–h6 | 17200 | 0 | 2700 | 19900 |

For ordered triples `(h5,h6_A,h6_B)` with `h6_A≠h6_B`, the triple intersection contains exactly one vertex for **64,800** of the 5,731,200 ordered triples, and zero for 5,666,400. None has a three-way intersection of two or more vertices.

## Transport of entire rings under h30

For any full ring `R`, `C[R]={a r b:r∈R}` is another ring of the **same size** because `a(gH)b = (a g b)(b⁻¹Hb)` and conjugation preserves subgroup order. Under the resulting permutation on the 144 h5 and 200 h6 ring supports, **every one of the 480 generator pairs** produces the same signatures:

- h5: **four 6-cycles plus four 30-cycles** (24+120=144 rings).
- h6: **four 5-cycles plus twelve 15-cycles** (20+180=200 rings).

The canonical whole-primary-loop return is identity after 30 steps: shorter and longer secondary cycles are internal orbit structure, **not** nontrivial thirty-tick closed monodromy.

## Intersections against all 240 distinct h30 supports

| Family compared with h30 | Shared 0 | Shared 1 | Shared 2 | Shared 4 | Shared 5 | Shared 6 |
|---|---:|---:|---:|---:|---:|---:|
| 144 h5 rings | 11520 | 7200 | 14400 | 0 | 1440 | 0 |
| 200 h6 rings | 18000 | 0 | 25200 | 3600 | 0 | 1200 |

For unordered distinct h30–h30 pairs, all 28,680 comparisons give: overlap `0:2400`, `2:1800`, `6:7800`, `8:7200`, `10:6120`, `12:3000`, `20:360`. All are even, consistent with the exact antipodal symmetry of h30 supports.

## Rings within each thirty-node orthogonal neighborhood

Let `O(q)={w∈V:Re(conj(q)w)=0}`, whose cardinality is 30 for every `q`. Across **all** 120 q and every ring:

- h5: `|O(q)∩R|` equals 0 in 1,440 cases, 1 in 14,400 cases and 5 in 1,440 cases.
- h6: `|O(q)∩R|` equals 0 in 8,400 cases, 2 in 14,400 cases and 6 in 1,200 cases.

Thus there are fully embedded h5 and h6 ring supports in orthogonal neighborhoods; describing an orthogonal node as having only one servicing loop would omit other valid full-loop incidences.

## Galois-shadow overlap and common ring selection

Define `σ(a+bφ)=a+b-bφ` and apply to each quaternion coordinate. The original `V` and shadow `σ(V)` have 120 elements each, share `K=V∩σ(V)` with 24 elements, and have 216 distinct vertices in their union. `σ` is a golden field involution, **not** quaternion inversion or loop reversal.

Every original h5 ring meets K at exactly **one vertex**. The h6 rings meet K at 0 vertices (112 rings), 2 (72 rings) or 6 (16 rings).

Across original versus shadow ring supports:

| Ring comparison | 0 shared | 1 shared | 2 shared | 6 shared |
|---|---:|---:|---:|---:|
| h5 × shadow h5 | 19872 | 864 | 0 | 0 |
| h6 × shadow h6 | 38832 | 0 | 1152 | 16 |
| h5 × shadow h6 | 27360 | 1440 | 0 | 0 |
| h6 × shadow h5 | 27360 | 1440 | 0 | 0 |

There are **16 entirely identical h6 ring supports shared by the original and shadow carriers**, all lying in K; **zero identical h5 ring supports**. Shared geometric support does not imply shared directed orientation.

Against the 240 original h30 supports: shadow h5 overlaps have counts `0:25920,1:8640`; shadow h6 overlap counts are `0:41280,2:6336,4:288,6:96`.

## Mathematical consequences and follow-up tests

1. **Different incidence mechanisms:** original h5/h5 and h5/h6 supports intersect at single vertices; original h6/h6 supports can intersect at two vertices. Neither proves common **directed** edges, which must be tested separately.
2. **Loop-object transport is more structured than vertex return:** h5 features 6- and 30-step secondary cycles; h6 features 5- and 15-step secondary cycles, inside a 30-step primary motion.
3. **Golden shadow selects sixteen h6 supports but no h5 supports** as entire common rings. This is an exact selection property under a specific, explicit field conjugation.
4. **Distinct primary h30 supports intersect nontrivially:** 240 support sets are not four isolated rings; they overlap at 2,6,8,10,12 or 20 vertices, besides disjoint pairs.
5. **Next:** enumerate orientations, directed edges, common h5/h6 incidence paths, loop-object intersections under successive primary ticks, and third-order ordered ring triples. Distinguish all relative-frame changes from an invariant closed transport.

## Reproducibility and boundaries

The source and logs were independently executed in the research environment as `native_icosian_exact.py` plus `test_nested_loops.py`. All coefficients are exact. This census completely covers the specified native 5-/6-cyclic coset supports and the 480 two-sided 30-cycle clock maps; it does **not** enumerate every graph-theoretic closed walk or prove a physical force/field/clock. The existing 600-cell coordinate construction, including its original halves, is a geometric definition rather than a fitted normalization.

## Verified graph-adjacency boundary

The native 600-cell graph edge criterion is `⟨u,v⟩=φ/2`, which in the doubled-coordinate integer-pair implementation corresponds to dot numerator `(0,2)` (the raw dot numerator must be divided by four). A separate exact test checked whether the algebraic ring supports consist of graph-edge paths:

- **h5 and h6 cyclic rings:** no two distinct vertices of an individual ring are immediate 600-cell graph neighbors. They are algebraic coset circulations, not paths of nearest-neighbor graph edges.
- **h30 two-sided generator-step census:** 480 generator pairs ×120 starting vertices = 57,600 directed step instances. Exactly **7,200** meet the true `φ/2` nearest-neighbor criterion (**12.5%**). The remaining 50,400 are not nearest-neighbor graph edges. This is an aggregate and does not imply identical proportions in every individual h30 loop.
- Exact doubled-coordinate step dot products (with counts): `(-2,0):14400`, `(0,0):14400`, `(-2,2):7200`, `(0,2):7200`, `(0,-2):7200`, `(2,-2):7200`.

Thus two intersecting ring supports cannot be interpreted as sharing a **directed traversal edge** without a separately specified edge transport. The two-vertex intersections of distinct h6 supports are antipodal pairs rather than nearest-neighbor shared edges. The comparison is reproduced by `test_graph_vs_group.py` in the updated execution archive.
