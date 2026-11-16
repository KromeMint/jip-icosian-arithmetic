# Book III-B — Native H24 / 24-cell subsystems (reconstructed exact stage)

**Reconstructed 2026-11-16.** Based on the carrier in Book III and a separately re-executed exact witness. No imported physical constants or prior PASS labels are part of the proof.

## One 24-element subgroup versus 25 inscribed 24-cells

Let `G=2I` be the 120-element group generated in the clean Book III. Define `K⊂G` as the 24 elements with all doubled-golden coordinate numerators rational (zero φ coefficient). Under Hamilton multiplication `K` is a closed subgroup of order 24, the binary tetrahedral `2T`.

Conjugate `K` by every group element `g`: the exact set `{gKg^-1 : g∈G}` contains **5 different subgroups**, each of size 24. The intersection of any two distinct conjugates has **6 elements**. These are *overlapping subgroups*, not five disjoint carrier partitions.

From these five conjugates, enumerate all left cosets and all right cosets. Each family yields five different five-cell partitions of the 120 vertices. Their union consists of **25 distinct 24-element cells**, arranged in a `5×5` incidence grid: one left/right coset intersection represents each cell.

## Exact grid identities

Label cells `C_(i,j)` with `i,j=0..4`. The exact set-intersection rule is

```
|C_(i,j) ∩ C_(k,l)| = 24 when (i,j)=(k,l);
                       =  0 when (i,j)!=(k,l) and (i=k or j=l);
                       =  6 when i!=k and j!=l.
```

Across all 300 unordered pairs of distinct cells, the independent witness returns **100 disjoint pairs** and **200 six-vertex intersections**. Each of the five rows and five columns is a complete partition of all 120 vertices. Thus **ten** five-cell partitions are supplied by the grid.

Every vertex belongs to five distinct cells. The five column addresses it receives, one per row, form an even permutation of `(0,1,2,3,4)`; antipodal vertices have the same address. This yields **60 projective addresses**, each doubled into two opposite icosian vertices.

The 25-cell disjointness graph is the 5×5 rook graph with strongly regular parameters `(25,8,3,2)`.

## Relative geometry, shadow, and carrier scope

The 24-cell's internal adjacency (inner product `1/2`) is distinct from the 600-cell's outer nearest-neighbor adjacency (inner product `φ/2`). A 24-cell edge is not automatically a direct parent carrier edge. The exact witness checks two-hop relations and their multiplicities; this distinction matters for any proposed transit/bus timing.

The independently replayed `reference_24cell.py` further checks the Galois-shadow vertex union as **216 distinct vertices** with **49 distinct 24-cell supports** in that combined construction. These counts certify the stated coordinate/set representation, not a physical memory capacity or a fifth clock.

## Execution witness and limits

- Source: `verification/reference_24cell.py` (historical immutable blob `ec0470c2e736ca43ba4fbd5ecaa3a070c8ad9b1e`), which reconstructs the 120-element multiplication table with Hamilton's **correct** j-row.
- The clean-branch GitHub Actions workflow has re-executed this entire source with assertions enabled and exit code 0: [run 43860228290](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43860228290).
- This exact incidence geometry does not, by itself, establish a lossless silicon bus, any source of physical mass, the Born identification, or a forced Hamiltonian ordering. These belong to separate typed proof stages.

### Rebuild obligations retained

The archived corpus also contains historical H12, H30, clock-family, inverse/shadow, nested-carrier and fivefold quintet research. The independent subgroup and quintet candidates have their **own** workflow jobs; they should be incorporated only with explicit scope and branch-SHA-bound execution evidence rather than the unsupported November 10 `foundation_exact.py` PASS.
