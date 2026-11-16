# Hurwitz 24-cell: independently checked nested cells and cycles

2026-11-11 — exact rational-coordinate independent incidence audit. This is a mathematical result, not an FPGA clock implementation.

Use the 24 Hurwitz units: eight axis units +/-1,+/-i,+/-j,+/-k, plus sixteen half-Hurwitz units (±1±i±j±k)/2. Intrinsic 24-cell nearest neighbors satisfy the unit quaternion real dot product 1/2, **not** the 600-cell nearest-neighbor criterion phi/2.

The exact f-vector is (24,96,96,24): 24 vertices; 96 native edges; 96 **triangular** 2-faces; 24 **octahedral** 3-cell facets, each with six vertices, 12 edges and eight triangular faces. Each facet contains three square edge cycles; there are **72 distinct square cycles** total. Those squares are not 2-faces, since all 2-faces are triangular.

For each coordinate index pair a<b and signs sa,sb=±1, the 6 vertices satisfying sa*x_a+sb*x_b=1 are one octahedral facet; this produces all 24 facets.

Let h=(1+i+j+k)/2, Q8={±1,±i,±j,±k}. The three disjoint vertex sets A=Q8, B=hQ8, C=h²Q8 each have eight points and support an **inscribed 16-cell**. Their 16-cell edges use longer (dot-product-zero) connections, not 24-cell edges. Each complementary 16-vertex set supports an **inscribed tesseract** with 32 native 24-cell edges and vertex degree four.

The 24-cell's intrinsic nearest-edge graph is tripartite under A,B,C:

- All 96 edges cross between different eight-point sets, **32 each** across AB, AC, BC.
- Every one of the 96 triangular 2-faces is **1+1+1**, one vertex from each set.
- Every one of the 24 octahedral facets is **2+2+2**, two vertices from each set; its graph is exactly K_{2,2,2}.

The whole 24-cell graph is connected and has cycle rank E−V+1=96−24+1=73. Its mod-2 boundary ranks, independently calculated from the exact simplicial incidence matrices, are rank(∂1)=23, rank(∂2)=73, rank(∂3)=23, giving Betti numbers (1,0,0,1). Thus every edge cycle is homologous to a sum of triangular boundaries; proper relative-quaternion transport telescopes on closed paths, though *distinct* noncommutative index-ordered path products can remain nontrivial.

**Critical type distinction:** The four H6 cosets are six-vertex quaternion algebraic sets, but are not automatically among the 24 octahedral **facets**. C4 cosets are not square faces; H3 cosets are not necessarily triangle faces. The Q8 cosets are indeed vertex sets of inscribed 16-cells, but their internal edges are *not* nearest-neighbor edges of the ambient 24-cell. The nested 24-cell's own edges are similarly not nearest-neighbor edges of its parent 600-cell.

The precise 3-color incidence law provides a possible three-class edge-loop observable. It does not itself pick a deterministic successor, a unique clock, or a physical field.

Independent verification executed in Python fractions.Fraction arithmetic, enumerating all 24 points, 96 edges, 96 faces, 24 facets, 72 squares, 3 octets and 3 tesseracts, as well as three mod-2 boundary ranks. No fitted constants or numerical tolerances.
