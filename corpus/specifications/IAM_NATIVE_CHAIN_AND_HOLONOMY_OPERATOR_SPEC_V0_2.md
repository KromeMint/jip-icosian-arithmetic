# IAM native chain-and-holonomy operator specification — research v0.2

**Status:** Mathematics proved and executable. **RTL performance:** OPEN / not implemented or measured. **Do not overwrite existing carrier/clock/field RTL.**

## 1. Typed native interfaces

- `QPHI_LANES`: pair of signed coefficient integers \((a,b)\), exact \(a+b\varphi\). Dyadic or general rational scale must be an explicit register; do not silently divide by 3,5,7, or the large edge-inverse denominator.
- `ICOSIAN_VERTEX[120]`: values indexed by exact eight integer doubled-golden quaternion coordinates. Index labels in CSV are **local only**.
- `ICOSIAN_EDGE_SIGNED[720]`: oriented values over 720 canonical sorted-endpoint edges. Every clock permutation carries an orientation sign bit.
- `ICOSIAN_FACE_SIGNED[1200]`, `ICOSIAN_TETRA_SIGNED[600]`: orientable simplicial-index carrier types.
- `ICOSIAN_24CELL_VIEWS[25]`: overlapping mathematical views of the same 120 vertex values, rank 17; do not allocate 25 independent banks.
- `ICOSIAN_CLOCK_EDGE_24[24]`: 24 oriented edge orbits under the **candidate** two-sided order-30 clock. Divergence rank 3 and 21 independent invariant circulations.
- `ICOSIAN_SHADOW_CORE_216`: 216 unique quaternion vertices with 24 shared original/shadow vertex identities; software *abstract gluing* model has 1,440 edges and 23 nontrivial 1-cycles **only while no extra cross-sheet edges are added**.

## 2. Operation contracts (required exact identities)

| Name | Input → output | No-fit mathematical contract | Loss of information / dependency |
|---|---|---|---|
| `BOUNDARY_1` | edge720 → vertex120 | \(\partial_1\) signed incidences, two terms per edge | vertex total always zero |
| `BOUNDARY_2` | face1200 → edge720 | \(\partial_2\), three terms per face; \(\partial_1\partial_2=0\) | 599-dimensional face precursor ambiguity in im\(\partial_3\) |
| `BOUNDARY_3` | tetra600 → face1200 | \(\partial_3\), four terms per tetra; \(\partial_2\partial_3=0\) | one global volume-cycle kernel |
| `GRADIENT_0` | vertex120 → edge720 | \(\partial_1^T\) | loses exactly one constant scalar |
| `CIRCULATION_1` | edge720 → face1200 | \(\partial_2^T\) | annihilates gradients |
| `HODGE_EDGE_1` | edge720 → edge720 | \(7w_e+\sum_{12}\pm w_f\) | invertible on one-carrier C¹ |
| `HODGE_STRING_STEP` | edge720 → edge720 | \(s_{n+1}=L_1s_n\), annihilator \(p_{28}(E)\) | recurrence order28 ≠ spatial dimension28 |
| `HODGE_RATIONAL_INVERSE` | edge720 → edge720 | \(-\sum_{k=1}^{28}c_kL_1^{k-1}/p_0\), polynomial degree27 | exact denominator \(p_0=2295572540689612800000\), no dyadic-only assumption |
| `CLASS_SELECTOR` | vertex120 → vertex120 | nine mutually orthogonal central \(P_\lambda\), sum identity | center 9 ≠ state space 9 |
| `C7_RESPONSE` | centered vertex120 → vertex120 | nine relative-class kernel OR seven-hop polynomial OR eight nontrivial sector gains | subtract mean, preserve arbitrary source position |
| `24CELL_EDGE_CUT` | one of 25 cell indicators → edge720 | 288 nonzeros; \(L_1w=15w\); 25 cuts span rank16 | cannot produce 601 curl modes or antipodal sign |
| `CLOCK_SIGNED_TRANSPORT` | vertex/edge/face/tetra | candidate C pointwise, each higher simplex orientation parity | C^30 alone, C^15 fold alone not sufficient certificates |
| `SHADOW_SEAM_CYCLES` | original+shadow edge paths | 23 explicit closed cycles and dual 23 cochains; pairing identity | needs real seam transport to obtain nontrivial holonomy |

## 3. Exact execution order for a first software reference

1. Parse **complete doubled-golden quaternion coordinates** from `vertices_120.csv` / `glued_vertices_216.csv`; reject duplicate values; install local ID→hardware-ID map by exact matching, never ordinal guesswork.
2. Load `edges_720.csv`, `triangles_1200.csv`, `tetrahedra_600.csv` and validate every boundary reference. Confirm \(\partial_1\partial_2=\partial_2\partial_3=0\) for *every* column.
3. Implement signed edge clock mapping from `clock_orbit_id`, `phase`, and `orientation_sign`; run pointwise `C(q)=g5·q·g6` validation, not just order30/fold tests. Only then stream edge clocks.
4. Implement `HODGE_EDGE_1` using exactly 7 self-add and 12 signed-neighbor contributions (the CSV stores all 12 pairs for each edge). Preserve integer growth and output precision; no DSP/power claims without synthesis.
5. Implement `24CELL_EDGE_CUT` as a sparse vertex-to-edge incidence event and confirm the 15-eigen gate on **all 25** 24-cell supports.
6. Implement `SHADOW_SEAM_CYCLES` as **mathematical reference only** until the real 216 configuration's extra cross-sheet edges, bijections and ordered seam field connections are specified and audited.
7. Keep all exact scale factors (including C7 4/3,4/5,6/7 and edge Hodge inverse \(p_0\)) in explicit numerator/denominator registers or an independently certified rational encoding; do not relabel rational division as a free phi shift.

## 4. Required verification gates

- `G1`: native 600-cell f-vector 120/720/1200/600, valence12, triangle incidence and exact pair normalization.
- `G2`: \(\partial^2=0\), plus planted single-boundary-sign corruption must fail.
- `G3`: modular rank lower bounds at two independent primes, exact upper-bound proof recorded; 119+601=720.
- `G4`: signed simplicial clock equivariance on all edge, face and tetra simplex columns; clock pointwise quaternion transport equality.
- `G5`: candidate vertex clock 4×30 and signed edge clock 24×30, divergence rank3, invariant divergence-free dimension21.
- `G6`: 720 rows Hodge 7+12, integer polynomial \(p_{28}(L_1)=0\), Krylov minimal degree28, and planted diagonal mutation must fail.
- `G7`: 17 factor multiplicities by 17×17 **integer moment** system, full 720 accounting, exact 119/601 split.
- `G8`: rational inverse polynomial check with all coefficients and scale, plus non-terminating difference-tree negative gate.
- `G9`: all nine central class projectors mutually orthogonal, idempotent, sum I, expected regular ranks.
- `G10`: all 25 native subsystem cuts have 288 edges and eigen15, rank16, correct C 5+5+15 support cycles.
- `G11`: original/shadow core24 equality and no common intrinsic nearest edge; 216-state abstract union H1=23; 23 cocycle×cycle pairings equal I23.
- `G12`: an additional unfilled cross-sheet edge changes H1 count, demonstrating physical topology is NOT inferred from the pure gluing model; identity connection has zero return holonomy.

## 5. Measured versus unmeasured resource costs

**Mathematically counted:** every Hodge row has 12 signed neighbors and one coefficient7; each 24-cell edge cut has 288 entries; a time-String has exact minimal recurrence order28; the full rational inverse polynomial has degree27; full class projection uses nine exact central sectors totaling 120 degrees of freedom.

**Not measured:** timing, fabric area, CARRY8, BRAM, DDR, DDR bandwidth, crossbar implementation, reconnection overhead, latency, power and dynamic injection update cost. The 27-hop inverse is not automatically cheaper than a conjugate-gradient or sparse factorization method. The 23 seam cycles are not usable field holonomies without the actual edge-parallel-transport rule.

## 6. Integration must not conflate carriers

The original 120 icosians, golden shadow 120, and 24 common core vertices are coordinate-specific. Galois is **not** an isometry of the original 600-cell nearest-neighbor edge graph; its action must map to the shadow's intrinsic graph only after deriving the correct edge relation. Current Hailo source field \(\rho_{e}\) is an **edge value**, not a four-valued vertex-clock field; do not replace it with 24-cell indicators or with 23 seam topological cycles without a new source derivation.

**Status:** architecture integration specification accepted as a *test plan*, not a measured RTL design.