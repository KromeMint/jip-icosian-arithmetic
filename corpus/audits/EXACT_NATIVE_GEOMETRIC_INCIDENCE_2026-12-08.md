# Exact native geometric incidence and recursive carrier lifts
**2026-12-08 · Aaron Stewart / Prime Framework IAM · mathematical audit.**
All rights reserved under the repository's existing terms. No new license is granted.

This builds on the exact area, curve-route and prime-field audits. The object is the
committed 120-node unit 600-cell, not a sampled approximation to a general curve.
All numerical geometry uses rational golden pairs in K=Q(phi), phi²=phi+1,
with phi>1. Only elapsed time uses floating point. The quadratic field norm
N(a+b phi)=a²+ab-b² is distinct from the Euclidean squared length of a vector.

## 1. Exact affine circle and polygon census

An affine circle is the intersection of the unit 3-sphere with a real affine
2-plane, here required to contain at least three distinct carrier nodes.
Every node triple is noncollinear over K and determines a unique plane.
Left quaternion multiplication closes all 14400 products on the actual
vertex set and acts transitively and orthogonally. At the identity (node 120),
normalize the six components of (v_i-v_0) wedge (v_j-v_0) by their first
nonzero component. The 7021 pairs partition into 3931 planes. All such pairs
are checked. A plane with k nodes is counted at exactly k of the 120 nodes;
hence the global count from local incidence is 120 times local count / k.

| Nodes on circle | All circles | Great circles |
|---:|---:|---:|
| 3 | 112800 | 0 |
| 4 | 29250 | 450 |
| 5 | 1440 | 0 |
| 6 | 1400 | 200 |
| 10 | 72 | 72 |
| Total | 144962 | 722 |

Check: sum count(k)*C(k,3)=C(120,3)=280840.
For plane q+span(u,v), its center c is obtained by the exact 2x2 solve
(c dot u=c dot v=0), and radius²=1-c dot c. All incident vertices satisfy
|v_i-c|²=radius². There are 36 (k,radius²) classes.
The five-node circles split evenly between radius²=(3-phi)/5 and (2+phi)/5.
These add to one. This is a squared-radius complement, not a claim that
each plane has a canonically paired complementary circle.

Exact cyclic order is obtained by projection on two coordinates whose
direction minor is nonzero, followed by half-plane and cross-product
comparisons. The polygon area bivector B=1/2 sum v_i wedge v_(i+1)
equals the center-translated sum exactly; squared area=B dot B.
There are 37 (k,radius²,polygon area²) classes. See the full output.
These are regular or irregular inscribed chord polygons; the corresponding
continuous circle area is pi*radius², not the polygon area.

## 2. Complete strict interior chord intersection census

Among four distinct vertices of an affine circle, exactly one pairing
of chords crosses strictly internally. All three pairings are solved using
a 2x2 Gram system plus exact equality of the two reconstructed 4D points.
Every pair of crossing chords with distinct endpoints is coplanar, so the
enumeration is exhaustive for the original 120 nodes. There are 2419
crossing pairs involving the identity vertex, or 72570 distinct unordered
crossing pairs globally. Their 701 local distinct points generate 118
orbits under left multiplication, with 14041 distinct locations.

For each orbit representative x, a chord endpoint a on the original sphere
has second sphere point b=a+t(x-a), t=-2 a dot (x-a)/|x-a|².
Membership b in the native vertex set recovers all incident chords exactly.
The multiplicity census is:

| Number of crossing chords through x | Locations |
|---:|---:|
| 2 | 9120 |
| 3 | 1800 |
| 4 | 1800 |
| 7 | 960 |
| 11 | 120 |
| 13 | 240 |
| 60 | 1 |

Sum count(m)*C(m,2)=72570, independently checking all crossing pairs.
There are 20 squared-radius classes. The 60-fold point is the origin.
The highest non-origin multiplicity is 13.

## 3. Five exact radial copies of the entire carrier

Test every nonzero crossing orbit representative x against all carrier
directions v for exact x=(x dot v)v with positive scalar. Exactly five
copies are recovered, each containing all 120 distinct vertices:

| Scalar lambda | Chords per scaled vertex |
|---|---:|
| phi/2 | 7 |
| phi^-1 | 13 |
| 1/2 | 11 |
| phi^-2 | 13 |
| phi^-1/2 | 7 |

Here phi^-1/2 means (phi^-1)/2, not phi^(-1/2).
At the positive real-axis representative each chord direction is normalized
projectively. The two seven-chord shells have identical sets of seven
directions. The two thirteen-chord shells share exactly one direction
(the radial direction). The eleven-chord shell has ten orthogonal pairs.
Counts are incidences among original chords, not edges of a new polytope.

## 4. Recursive same-shell intersection lift

Homogeneity of affine chord intersection allows each recovered shell to
generate its own five scaled children, with the same crossing fractions.
All 25 parent-child combinations are verified by actual exact 4D chord solves.

Write lambda=phi^a/2^b. The five generator exponent pairs are
(1,1),(-1,0),(0,1),(-2,0),(-1,1).
For exactly n steps, 0<=b<=n and -2n+b<=a<=-n+2b.
The interval follows by choosing b factors with denominator 2 and n-b
others; their exponents form every integer from the sum of minima to
the sum of maxima. The exact-depth scale count is (n+1)(3n+2)/2.
For depths 0 through n the interval becomes -2n+b<=a<=b;
successive intervals overlap or touch as integer intervals.
The cumulative count is (n+1)(2n+1), including the parent.
No two different exponent pairs give the same scale: the algebraic
norm (-1)^a/4^b determines b, and phi>1 determines a.
Checked by explicit exponent-set recursion at every depth through 20.

| Maximum depth | Cumulative shells | Distinct vertices |
|---:|---:|---:|
| 1 | 6 | 720 |
| 2 | 15 | 1800 |
| 5 | 66 | 7920 |
| 10 | 231 | 27720 |
| 20 | 861 | 103320 |

This is only the same-shell radial lift. It is not the closure of the
whole point set under arbitrary pairwise chord intersection.

## 5. Cross-shell radial incidence

Take the six shells including original. Group nonradial endpoints by
normalized projective imaginary direction (31 groups). A chord with
endpoints from distinct shells crosses the real axis internally iff
the imaginary components are oppositely directed on the same projective
line. For nonzero components u,v on the same coordinate, t=-u/(v-u)
and x=p+t(q-p). Retain radial coordinate 0<r<1, since the original diameter
is the reference chord. Each retained location is verified independently
by the 4D line solver. Radial overlapping segments are not point crossings.

There are 32 distinct positive radii, four already in the first generation,
and 28 new. All yield complete 120-node copies by exact left action.
Combined with the initial six shells this is 34 shells / 4080 vertices.
21 radii provably lie outside the entire five-generator monoid. To test
monoid membership at any depth, first require norm ±1/4^b, b>=0; normalize
by 2^b, compare exactly against integer powers of phi, and require a<=b.
The printed list includes each exact radius, norm, old monoid membership,
and a witness pair of shell scales and original node IDs with interpolation
fraction. In particular, original node 34 and phi/2 times node 119 meet
the original diameter at r=1/3 with t=2/3. Its norm 1/9 proves this scalar
cannot arise by multiplying the original five generators.

This is a complete census for this restricted radial operation, not a
complete all-pairs crossing census across the 720 vertices nor a claim
that arbitrary geometric closure is finite. Mixed-shell intersections
can introduce new denominators, so prime reduction of such points must
also check the invertibility of the newly introduced denominators.

## 6. Universal odd-characteristic incidence certificate

Work over a residue field of the golden algebra F_p[X]/(X²-X-1).
Use both roots in split characteristic, the quadratic extension in inert
characteristic, and the residue root 3 at p=5. The nilpotent full ring at
p=5 is not being treated as a field. Characteristic 2 is excluded due
to the half-coordinate encoding. Previous work certified injectivity of
the 120 nodes in every such odd residue field.

At the identity clear denominators with D_i=2(v_i-v_0). For every pair
and every triple compute all 2-minors and 3-minors of the directions using
integer golden pairs, respectively 7021 and 273819 cases. For nonzero
wedge W, gcd(|N(W_j)|) bounds every rational prime at which all components
can vanish. Zero gcd means identically zero wedge. Complete factorizations
give candidate odd primes {3,5} for new collinear triples and {3,5,11}
for new coplanar quadruples. Test the actual wedge components at every
candidate residue field, not merely their norms.

| p | Residue root(s) | New collinear triples globally | New rank<=2 quadruples globally |
|---:|---|---:|---:|
| 3 | inert | 400 | 74400 |
| 5 | 3 | 1440 | 261000 |
| 11 | 4 or 8 (each) | 0 | 18000 |

Counts are per realization; local counts are multiplied by 120/3 or
120/4. Exact quaternion left action survives reduction. Outside the
listed primes, collinearity and coplanarity relations of original
vertices are preserved (affine rank tests through rank three only).
This is not a universal rank-four preservation claim.

For metric geometry, consider norm²(u wedge v)=det(Gram(u,v)).
Its prime factors bound all possible failures of plane metric
nondegeneracy. Unlike the affine rank test, this can vanish on a nonzero
bivector. The exact exceptional odd primes are
{3,5,7,11,29,41,61,109,241}. Test all original 3931 planes through the
identity and choose any surviving independent pair in each reduction.

| p | Original planes through identity with degenerate metric |
|---:|---:|
| 3 | 370 |
| 5 | 786 |
| 7 | 300 |
| 11 | 360 |
| 29 | 180 |
| 41 | 390 |
| 61 | 210 |
| 109 | 90 |
| 241 | 180 |

Both embeddings give the same count where split. All original planes
retain rank two, but different original planes can merge after reduction.
These counts are of original planes, not counts of distinct reduced
planes. Outside the listed primes Gram matrices of all original planes
are invertible. At exceptional primes a plane may still exist yet fail
the ordinary center/radius solve; finite-field norms are quadratic forms,
not nonnegative lengths.

An additional certificate: two positive first-generation radii have
coincident complete reduced carriers iff their quotient is +1 or -1,
because scalar multiplication preserves the reduced unit norms only for
these scalars. Norms of squared-scale differences bound the exceptions.
Testing them yields exactly the same odd prime set {3,5,11} as the
coplanarity exceptions. No causal equivalence is claimed.

## 7. Exact higher-dimensional measure

With unit circumradius, define the original edge graph by v_i dot v_j=phi/2.
Each vertex has 12 neighbors. Enumerate all four-cliques, check every one
is a supporting tetrahedral facet with exactly its four vertices on the
hyperplane, each triangle is shared by two tetrahedra, and facet adjacency
is connected. These certify the closed tetrahedral boundary of the convex
hull: every ridge of the listed facets already has its two incident
facets, and the actual convex polytope's facet graph is connected.

| Vertices | Edges | Triangular faces | Tetrahedral facets |
|---:|---:|---:|---:|
| 120 | 720 | 1200 | 600 |

Edge length² = 2-phi = phi^-2.
Triangle area² = 3 phi^-4/16.
Tetrahedron volume² = phi^-6/72.
The origin is interior by antipodal full-dimensional symmetry; cone each
facet to the origin. All 600 determinants have absolute value 1/(4 phi),
computed independently using 4x4 determinants. This is a golden unit
after localization at 2, so these specific four-simplices retain
nonzero determinants in every odd residue field. Their real four-volumes
sum to

    Vol_4 = 600/(24*4*phi) = 25/(4*phi).

The scaled carrier has hypervolume lambda^4 * Vol_4. Determinants for
five scalar lifts were independently checked. The finite-field
determinant assertion is not a positive volume assertion in the field;
division by 24 also requires characteristic different from 2 and 3.

## Reproduction and boundaries

From the repository root run:
    python3 verification/iam_native_geometric_incidence_2026_12_08.py

It imports the earlier exact-area baseline and uses the committed IAM
carrier data embedded in that baseline via its parser. The output uses (a,b) to mean a+b*phi.
See the recorded full results in the adjacent verification text file.
All claims are scoped to enumerated geometry, exact algebra and proofs
above; no novelty/priority, physical, cryptographic performance, or
general numerical analysis claim is made. The next test is the closure
under mixed-shell incidence and its relation to constructive field
arithmetic, not an assumption that the closure equals Q(phi).
