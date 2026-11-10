# The five-tetrahedral / ten-dicyclic incidence theorem

**2026-11-10. Native exact group-theoretic reconstruction.** The complete argument is reproduced in Book I, Book II and Bridge I. All finite claims below were tested independently using the explicit 120-element golden quaternion carrier and exact multiplication; no imported physical field premise is used.

## Subgroups and ordered incidence

Let `G=2I` be the 120-element native icosian group. Its five subgroups of order 24, each isomorphic to the binary tetrahedral group `2T`, are denoted `T_1,...,T_5`. Each has element-order census `{1:1, 2:1, 3:8, 4:6, 6:8}`. They form one conjugacy class and each is self-normalizing.

For every distinct `i,j`, define `S_ij=T_i∩T_j`. An exact census of the ten unordered pairs shows that `|S_ij|=6` and that all ten intersections are distinct. Each is a cyclic order-six subgroup. Thus the five H24 subgroups naturally form five abstract incidence vertices, and their ten pairwise intersections form the ten edges of the complete five-vertex graph `K5`.

The group `G` also has precisely ten subgroups of order 12, each isomorphic to `Dic3`, with census `{1:1, 2:1, 3:2, 4:6, 6:2}`; the ten H12 subgroups form a single conjugacy class and are self-normalizing. **Every cyclic order-six subgroup `S_ij` is contained in exactly one H12 subgroup `D_ij`, and each H12 contains exactly one such cyclic order-six subgroup.** Therefore

```
{H12 subgroups}  ↔  {unordered pairs of the five H24 subgroups}.
```

Note: an H12 subgroup is **not contained in either endpoint H24 subgroup**. The H12/H24 incidence is via the cyclic order-six intersection `S_ij`, not by subgroup containment.

## Second-order intersection classification

For distinct H12 subgroups `D_ij,D_kl`, the exact order of their intersection depends solely on whether their associated edges of `K5` have an endpoint in common:

```
|D_ij ∩ D_kl| = 2  if {i,j}∩{k,l} has size 1;
|D_ij ∩ D_kl| = 4  if {i,j}∩{k,l} has size 0.
```

There are exactly `30` intersecting-edge pairs and `15` disjoint-edge pairs, recovering the full H12–H12 intersection census `{2:30,4:15}`.

Thus the ten H12 subgroups themselves carry **two different canonical graphs**:
- common-endpoint graph, the line graph `L(K5)`, degree six with 30 edges;
- disjoint-endpoint graph, the **Petersen graph**, degree three with 15 edges.

These graphs are complementary on the ten H12 states. They arise entirely from subgroup intersections, not an externally imposed adjacency or physical mechanism.

## Exact incidence/string operators

Let `B` be the `5×10` integer incidence matrix, with `B_{i,\{j,k\}}=1` when `i∈{j,k}`, otherwise zero. Every row contains four ones, every column two. Distinct rows share exactly one position. Therefore

```
B Bᵀ = 3 I₅ + J₅.
```

Here `J₅` is the all-ones matrix; this is an integer identity. On the five-dimensional input space, `BBᵀ` has eigenvalue 8 on the all-ones string and eigenvalue 3 on its four-dimensional zero-sum subspace. In particular, `B` has rank five; the map from ten H12 values to five H24 aggregate values has a five-dimensional kernel.

Similarly, with `A_L` the H12 common-endpoint adjacency,

```
Bᵀ B = 2 I₁₀ + A_L.
```

Thus `A_L` has integer spectrum `6` (1 copy), `1` (4 copies), `−2` (5 copies). Its complementary disjoint-endpoint adjacency `A_P=J₁₀−I₁₀−A_L` has spectrum `3` (1), `1` (5), `−2` (4). This is a wholly native combinatorial route to a **five-state/ten-connection string operator with an exact five-dimensional kernel**. It is a candidate information/field map, not a physical law.

## Carrier conjugation covariance

Every `g∈G` permutes the five H24 subgroups by `T_i↦gT_ig⁻¹`. The same conjugation carries `S_ij↦S_{g(i)g(j)}` and `D_ij↦D_{g(i)g(j)}`. This was verified over all 120 elements. Because `−1` is central, the action factors through `G/{±1}≅A5`. The 10-state action is exactly the induced action on unordered pairs of five states.

**Crucial boundary:** this is a conjugation action. The author's four native clocks have not been proved to be this action or the previously tested two-sided map `q↦aqb`. No clock-period or physical-field statement follows without deriving a map connecting these structures.

## What it suggests for the next native mathematics

1. Examine `B` as an exact reversible/irreversible aggregation relationship: five independent H12 connection combinations lie in its kernel. Do not interpret them as data loss without a native observation and recovery rule.
2. Classify all ordered walks and holonomies on the two ten-state graphs separately, and examine their overlaps with native h5/h6 group circulations.
3. Combine `B` with the exact 600-cell shortest-adjacency qualifier `Q=(h,ν,δ²)`; identify what changes under inverse and Galois-shadow operations.
4. Test whether a **derived** native clock transition carries the H24–H12 incidence without arbitrary relabeling, and characterize its induced return on the five/ten-state structures.
5. Extend the incidence operator into complete second-order strings and their native differences/comparators. Keep every assumption explicit.

## Reproducibility

The independent finite check generated the five H24 and ten H12 subgroups directly by exact closure from all valid pairs of native group generators. It enumerated all intersections, all ten cyclic order-six subgroup inclusions, all 45 H12–H12 pairs, and tested all 120 conjugations against the induced K5 edge action. Every one of these assertions passed. This test was run in the working environment; the full script has not yet been committed to the repository.
