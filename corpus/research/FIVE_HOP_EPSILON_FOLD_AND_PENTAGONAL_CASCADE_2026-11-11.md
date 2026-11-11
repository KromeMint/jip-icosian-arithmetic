# Five-Hop Antipodal Development and the Ten-Part Frustration Identity
**IAM research note · 2026-11-11 · exact geometry + explicitly open transport interface**

## Scope and conventions
Let φ=(1+√5)/2. Realize the 600-cell vertices as the 120 unit quaternions of the binary icosahedral group `2I`. Its **nearest-neighbor** graph joins `q,r` when `Re(q̅r)=φ/2`. Each edge subtends `arccos(φ/2)=π/5=36°` in the round unit 3-sphere. In this note **one edge hop is not identified with** the separate implemented permutation clock `C(q)=g5 q g6`; that clock is nonlocal on the nearest-neighbor graph.

The corpus defines the positive tetrahedral angular deficit
```math
ε = 2π - 5 arccos(1/3) = 2π - 10 arcsin(1/√3).
```
The expression `ε/10` is an **exact angular identity** below. Whether it is the actual per-channel transported frustration is a **proposed field assignment**, not a consequence of adjacency alone.

## Theorem FEF-1: antipodal distance and geodesic circles
For every vertex `q`, the graph-distance shell census is `[1,12,32,42,32,1]`, and its unique vertex at distance five is `-q`. There are **exactly 12** distinct shortest paths from `q` to `-q`. All 12 paths follow a great semicircle with edge-angle `π/5`: for initial unit tangent `u ⊥ q`, the path coordinates are
```math
q_k = cos(kπ/5)q + sin(kπ/5)u,  k=0,...,5.
```
Opposite initial tangents `u` and `-u` pair the paths into six great circles. The same direction continued through the antipode gives an exact **ten-edge** great-circle loop. These are 600-cell edge paths; the fact they close does **not** determine the holonomy of an arbiter/frame connection.

**Proof:** At each vertex `q` the 12 neighbor directions are of the form `qh` for the 12 order-ten nearest-neighbor generators `h`; their real parts equal `φ/2=cos(π/5)`. For each such `h`, `h^5=-1` and `h^10=1`, so `qh^k` is a ten-edge circuit through `-q` at k=5. A path of four edges cannot connect antipodes because spherical distance is `π`, and a four-edge path has length `4π/5 < π`. A five-edge antipodal path attains equality in the spherical triangle inequality, so its arcs must be aligned on one great semicircle. The first edge chooses one of 12 tangents; thereafter the geodesic continuation is unique. Hence exactly 12 shortest paths, paired into six circles. The independent 120-vertex enumerator in `verification/five_hop_epsilon_fold_exact.py` checks the path census and equations.

## Theorem FEF-2: exact ten-part angular discrepancy
With
```math
α = arccos(φ/2) = π/5,  β = arcsin(1/√3) = (1/2) arccos(1/3),
```
one has
```math
ε = 10(α-β),   ε/10 = π/5 - arcsin(1/√3).
```
Therefore a five-edge geodesic semicircle accumulates `5α=π`; five **formal** half-dihedral-angle terms total `5β=π-ε/2`. Their arithmetic difference is precisely `ε/2`. A completed ten-edge circle gives the full angular difference `ε`.

**Proof:** `cos(2β)=1-2sin²(β)=1/3`, so `2β=arccos(1/3)`. Substitution into the definition of `ε` establishes the formula. This is angular bookkeeping between the edge length and half-tetrahedral dihedral angle; it is **not** by itself a theorem that each edge physically transports that share or that an actual loop connection has holonomy `ε`.

## Theorem FEF-3: the two pentagonal direction rings
Fix a local axis among the 12 neighbor tangents at `q`. The 12 directions decompose as `1 + 5 + 5 + 1`: the axis `u`, its negative `-u`, and two gyro-stacked pentagonal rings of five directions each, with projections on the axis `±1/√5`. Inversion `h ↔ h^{-1}` pairs the directions of the two rings; the ten ring directions define five of the six geodesic ten-circuits. The polar pair supplies the sixth circle.

This is an exact combinatorial/geometric mapping. It does **not** establish exclusion of the polar circuit from a physical frustration allocation.

## Conditional field model and discriminating tests
The proposed native allocation is `w=ε/10` per ring channel, distributed simultaneously into the two five-member rings. The scalar positive geometric cascade may admit inward and outward contributions at multiple scales. No field transport update, signed orientation, or scaling law follows from the four theorems above without an explicit native connection.

**Required directional test:** for each of the five ring-paired circuits and the polar control, construct the *actual* observer/arbiter transport `H_→` through five hops, and `H_←` through the other five. Compute (i) the scalar deviation, (ii) the group commutator / noncommuting order difference, (iii) the temporal-quintet projection `Π5`, and (iv) the sign under antipodal transport. Do not substitute endpoint-product telescoping `q_i^{-1}q_{i+1}`, whose holonomy is trivially identity for every loop, for a nontrivial observer connection.

**Ten-step versus native clocks:** the 10-edge geodesic loop, the separately defined 15-phase quintet quotient, and the 30-tick two-sided spinor clock have compatible divisibility `lcm(10,15)=30`. Equality of numerical periods is not proof of a dynamical synchronization law. Verify an actual intertwining/phase map before identifying them.

**Counterchecks and boundaries**
1. The graph has 12, not 10, nearest-neighbor directions: preserve the two polar controls.
2. A five-hop path to `-q` is not the same operation as `C^15(q)=-q`.
3. The half-dihedral angle and edge geodesic angle are different geometrical observables: their difference is exact, but transporting one along the other's path is a model choice.
4. The round-sphere Levi-Civita holonomy, a discrete frame/arbiter holonomy, and the angular deficit must not be silently equated.
5. The ten-part factor here is independent of the `φ/2` relaxation geometric series appearing elsewhere in the corpus.

## Reproduction / provenance
Run `python3 verification/five_hop_epsilon_fold_exact.py` (stdlib only). It enumerates 120 vertices, 12-regular adjacency, all shortest antipodal routes from an identity vertex, verifies great-circle continuation at each step, and tests the ring projection multiplicities. Group vertex transitivity promotes identity-centered graph claims to all vertices.

Corpus cross-reference: R7 (diameter/five-hop causal reach), R9 (frustration and temporal propagation), R21 (two five-member gyro-stacked local rings), Temporal Quintet (representation kernel), and `corpus/PROOF_PROTOCOL.md` (typed proof claims and counterexamples).

**Research status:** FEF-1 through FEF-3 are native group/geometry results. The ten-share cascade transport, orientation of the antipodal fold, and common field-expression mechanism remain to be derived and tested.
