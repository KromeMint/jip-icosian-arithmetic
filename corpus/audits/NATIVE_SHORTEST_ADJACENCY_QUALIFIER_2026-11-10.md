# The shortest-adjacency qualifier: exact native loop-step classification

> **Clock-definition correction (2026-11-10).** The two-sided map `C_{a,b}(q)=a q b`, `ord(a)=5`, `ord(b)=6`, is a **specific test family / candidate realization** of 30-step carrier permutations. **It is not the definition of the Prime Framework's native clock architecture.** The author's clock model concerns an h30 equatorial band coordinating four distinct clocks, with inverse/orthogonal-shadow relations and nested servicing holonomies; its complete native transition/transport rule remains under reconstruction. All enumerations below are conditional on the explicit `C_{a,b}` construction, never asserted to exhaust the author's clocks. A 30-cycle orbit in `Sym(V)` must also not be confused with an element of order 30 in `2I` or with a particular H12/H24 subgroup. Do not transfer the parameterized census to the four-clock architecture without deriving an exact correspondence.

**2026-11-10 • Book I / Book II / Bridge I shared complete mathematical chapter.** The same independent derivation is reproduced in full in each relevant book. This chapter uses only native golden-ring quaternions, 600-cell adjacency, and integer path counting. No normalization fitted to observations; no imported physical equation.

## Definition and proof of finiteness

Let `V` be the native 120-element unit icosian group in quaternion coordinates over `Q(φ)`, `φ²=φ+1`. Define `u~v` exactly when `⟨u,v⟩=φ/2`. By complete finite enumeration every vertex has 12 neighbors and the shell cardinalities from any center are `(1,12,32,42,32,1)`. Hence the graph is connected with diameter five.

Define the **shortest-adjacency qualifier** `h(u,v)` as the minimum number of `~` edges in any route between `u` and `v`. Define `ν(u,v)` to be the number of **distinct shortest vertex-paths** connecting the pair. This is computed by the exact layer recurrence

```
d(u,u)=0,   ν(u,u)=1,
ν(u,v)=Σ_{w~v, d(u,w)=d(u,v)−1} ν(u,w)     for d(u,v)>0.
```

No normalization or metric is imposed after the fact. The optional native squared chord is `δ²(u,v)=⟨u−v,u−v⟩=2−2⟨u,v⟩`, fixed by the original coordinates. Record each ordered loop step by the triplet `Q(u,v)=(h,ν,δ²)` **alongside** its actual element labels, multiplication side and orientation. Distance is a discrete qualifier, not itself a law assigning a physical magnitude.

## All 14,400 ordered native carrier pairs

| h | ν | Pair count | Native δ² |
|---:|---:|---:|---|
| 0 | 1 | 120 | 0 |
| 1 | 1 | 1,440 | 2−φ |
| 2 | 1 | 1,440 | 3−φ |
| 2 | 3 | 2,400 | 1 |
| 3 | 1 | 1,440 | 1+φ |
| 3 | 8 | 3,600 | 2 |
| 4 | 1 | 1,440 | 2+φ |
| 4 | 27 | 2,400 | 3 |
| 5 | 12 | 120 | 4 |

**Proof/check:** perform BFS from every one of 120 vertices in the exact adjacency graph; count each shortest path using the displayed recurrence. The 9 rows sum to 14,400 pairs and each vertex has the asserted distance-shell census. Compute exact quaternion inner products and group by `(h,ν)`; each row produces exactly the displayed `δ²`. Therefore `(h,ν)` uniquely identifies the chord-square class even though h alone cannot distinguish the 2, 3 and 4 shell subtypes.

## Entire h5 and h6 step families

For all 24 order-five generators `g` and 120 starting positions `q`, the steps `q→qg` have two signatures: `(2,1,3−φ)` for 12 generators (1440 directed instances) and `(4,1,2+φ)` for the other 12 (1440 instances). All 20 order-six generators yield `(2,3,1)` for 2400 instances. Left multiplication produces identical totals. The finite result holds for every carrier starting point, not just a selected loop.

## Entire order-five × order-six h30 family

Let `C(q)=a q b`, with `ord(a)=5, ord(b)=6`. There are 480 generator pairs and 4 thirty-step circuits per pair. Across all 1,920 parameterized circuits, **each complete circuit has one constant Q class at all of its 30 consecutive steps**:

| h | ν | δ² | 30-step circuits | Steps |
|---:|---:|---|---:|---:|
| 1 | 1 | 2−φ | 240 | 7200 |
| 2 | 1 | 3−φ | 240 | 7200 |
| 3 | 1 | 1+φ | 240 | 7200 |
| 3 | 8 | 2 | 480 | 14400 |
| 4 | 1 | 2+φ | 240 | 7200 |
| 4 | 27 | 3 | 480 | 14400 |

These are **parameterized loops**, not necessarily distinct vertex-set supports. Proof is exhaustive exact enumeration: build the full map for every generator pair, follow all four 30-step orbits, and compute BFS+shortest-route count for all 30 successive pairs. Every orbit's qualifier sequence is constant. This is stronger than saying that a clock is sometimes graph-adjacent: there are complete h=1 primary loops and complete h=4 primary loops.

For the 480 generator pairs, 240 yield step hop histograms `{1:30,2:30,3:30,4:30}` over the 120 vertices; 240 yield `{3:60,4:60}`. The finer ν separates different geodesic multiplicities.

## Second-order accumulation is not net hop distance

For consecutive steps `u→v→w` define traversed effort `H₂=h(u,v)+h(v,w)` and net shortest displacement `N₂=h(u,w)`. These are *different* exact integers. All 57,600 clock starting positions split into just seven `(h(u,v), h(v,w), h(u,w), ν(u,w))` classes:

| first h | second h | net h | net ν | Cases |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 7200 |
| 2 | 2 | 2 | 3 | 7200 |
| 3 | 3 | 2 | 1 | 7200 |
| 3 | 3 | 3 | 1 | 7200 |
| 3 | 3 | 4 | 1 | 7200 |
| 4 | 4 | 2 | 3 | 7200 |
| 4 | 4 | 3 | 8 | 14400 |

The triangle inequality gives `h(u,w)≤h(u,v)+h(v,w)`; equality is not assumed. Repeated accumulation of the primitive hop dial and endpoint net displacement may be useful separately for later native constitutive constructions.

## Inverse and shadow distinction

Across **all 14,400** pairs, simultaneous quaternion inversion `(u,v)↦(u⁻¹,v⁻¹)`, central antipode `(u,v)↦(−u,−v)` and pair reversal preserve h, ν, and δ². This holds because each is a graph isometry, verified independently over all vertex pairs.

Golden field conjugation `σ(φ)=1−φ=ψ` is different. It takes **φ/2 adjacency** on V into **ψ/2 adjacency** on σ(V), so it preserves every h exactly if the adjacency relation is transported along with the carrier. If one instead **reselects φ/2 adjacency** on the shadow, it defines a different graph relation: original h1 is shadow h3; the classes also exchange certain h2/h4 entries. Neither is the one universal meaning of a 'shadow hop' until a graph convention is chosen.

The 216-vertex union `V∪σ(V)` is connected under a single global φ/2 adjacency rule. The 24 shared vertices have degree 24 and the other 192 degree 12. Under this **specific** rule, no shortest route between original V vertices becomes shorter through shadow vertices: all 14,400 original-pair hop counts are preserved. This need not hold for an alternative union edge rule using ψ/2 or added cross-relations.

## Why these exact qualifiers matter

Each loop can now be recorded as a complete **native string of ordered step qualifiers** rather than a misleading list of nominal 'edges'. Preserve `Q=(h,ν,δ²)`, the original quaternion step, the loop's direction and its starting seat. A future magnitude dial may select or act upon h and its finer ν class, but a conversion to field strength or temporal duration must follow from new native equations, not a fitted scale.

Next: use these Q strings to classify h5/h6 loops incident to each orthogonal partner along every primary h30. Compare junction transitions, inverse- and shadow-mapped signatures, transported cycle support, and third-order concatenations. In the shared 24-element core, track whether the simultaneous inverse, antipode and Galois shadow operations preserve or alter a junction's qualifier.

**Reproducibility:** independent standard-library Python tests executed on the full exact carrier, with raw logs and their source in `holonomy_hop_qualifiers_2026-11-10.zip` (session artifact). The BFS witness is a direct enumeration, not a numerical geodesic approximation.
