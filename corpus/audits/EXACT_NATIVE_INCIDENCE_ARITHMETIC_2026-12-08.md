# Native projective incidence arithmetic and strict reciprocal geometry
**2026-12-08 · Aaron Stewart / Prime Framework IAM · mathematical audit.**
All rights reserved under the repository's existing terms. No new license is granted.

Continues EXACT_NATIVE_GEOMETRIC_INCIDENCE_2026-12-08.md. We distinguish
(A) projective closure under full line joins and intersections, including
ideal direction points, from (B) closure under strictly internal finite
segment crossings. The former is exactly a projective space over Q(phi);
the latter is bounded in the original convex hull but is already infinite
and contains every reciprocal-scaled carrier. These are claims about
this carrier's exact construction, not priority claims about projective
geometry, and not hardware performance or factoring claims.

## 1. Native seeds only

The 120 original vertices V are read from the embedded exact committed
vertex data in iam_exact_area_probe_2026_12_08.py. Set K=Q(phi), phi²=phi+1,
phi>1. Coordinates below are for proof and independent verification, not
externally supplied construction points. The ambient projective coordinates
are [w:x:y:z:h] (finite affine points have h=1).

| Original node | Coordinate |
|---:|---|
| 120 | (1,0,0,0) |
| 1 | (-1,0,0,0) |
| 75 | (0,1,0,0) |
| 46 | (0,-1,0,0) |
| 62 | (0,0,1,0) |
| 59 | (0,0,-1,0) |
| 61 | (0,0,0,1) |
| 60 | (0,0,0,-1) |
| 108 | (phi/2,-1/2,(1-phi)/2,0) |
| 119 | (phi/2,1/2,(phi-1)/2,0) |

Let A,B be nodes 120,1 and C,D be nodes 75,46. In the first orthogonal
coordinate plane use homogeneous notation [x:y:h]. Join AB to obtain Lx
and CD to obtain Ly. Their meet is O=[0:0:1]. The meet of AC with BD
is Dminus=[1:-1:0]; the meet of AD with BC is Dplus=[1:1:0].
Joining these yields the line at infinity L_inf. Its meets with Lx,Ly
yield H=[1:0:0] and Kdir=[0:1:0]. U=A and W=C are the two finite unit
points. The ideal direction points represent parallel lines; they are
not physical additional finite carrier vertices.

Meet the original diameter 1--120 with original chord 108--119 in the
ambient space. Both endpoints have first coordinate phi/2 and opposite
orthogonal parts. The meet is the finite point [phi/2:0:1] in the plane.
The ambient solver checks all 3-minors for incidence and uses no inversion.
Add the golden seed to itself by the arithmetic kernel below to obtain
[phi:0:1]. Frame construction and golden chord require only original nodes.
All six coordinate-axis planes are checked; the golden chord witnesses for
the first axes 0,1,2 are (108,119), (32,107), (21,101), respectively.

## 2. Geometric arithmetic

Write scalar register X(a)=[a:0:1], vertical register Y(a)=[0:a:1].
Use J(P,Q) for line join and M(l,m) for point meet (homogeneous cross
products in the working plane). Define
- Transfer T(X(a))=M(J(X(a),Dminus),Ly)=Y(a).
- Back T'(Y(a))=M(J(Y(a),Dminus),Lx)=X(a).
- Grid P(A,B)=M(J(A,Kdir),J(B,H)) for A on Lx and B on Ly.
  Thus P(X(a),Y(b))=[a:b:1].

Each output coordinate identity follows directly from the intersections:
- Addition: P(X(a),T(X(b)))=[a:b:1]; join to Dminus, meet Lx:
  [a+b:0:1].
- Negation: join T(X(a)) to Dplus; meet Lx: [-a:0:1].
- Subtraction: addition with negation.
- Multiplication: P(U,T(X(b)))=[1:b:1]. Join to O, giving y=bx.
  Meet the vertical through X(a): [a:ab:1]. Project this horizontally
  onto Ly; apply T' to obtain [ab:0:1].
- Division: take the same line y=bx and meet the horizontal through
  T(X(a)); obtain [a/b:a:1] for b nonzero. Project vertically onto Lx
  to get [a/b:0:1]. Division by zero is rejected.

| Kernel | Joins | Meets |
|---|---:|---:|
| Add | 4 | 3 |
| Negate | 2 | 2 |
| Subtract | 6 | 5 |
| Multiply | 7 | 5 |
| Divide (nonzero divisor) | 7 | 5 |

There is no scalar division in the raw homogeneous cross-product
kernel itself, including the geometric division operator. Coordinates
are homogeneous, not normalized lengths. The implementation has a
separately tested raw mode, no normalization in the kernel path. The
large-width programs use exact projective rescaling between kernels
to control coefficient growth; equality of projective points is tested
by all pairwise cross minors. Decoding a scalar may require a field
division and hardware representation costs still require investigation.
No constant bit-complexity claim follows from constant incidence counts.

## 3. Exact closure theorem

Every element x of K has the form (a+b*phi)/c with a,b,c integers,
c != 0. Starting from constructed O,U,phi, integer programs made from
binary additions and geometric negation generate a,b,c. The arithmetic
kernels then generate x. Conversely, original coordinates are in K
and every well-defined projective join or meet preserves K. Thus the
set of finite scalar registers generated in projective line incidence
is exactly K; the scalar projective line also contains its point at
infinity.

The planar grid constructs every [x:y:1] for x,y in K. For arbitrary
nonzero (x,y), its ideal direction [x:y:0] is obtained by joining the
finite point to O and meeting L_inf. Therefore closure in the working
plane is the full PG(2,K).

The ambient theorem uses the remaining native orthogonal directions.
For each j=1,2,3, the plane of axes 0 and j supplies the diagonal
direction transfer from the first scalar register to axis j. All four
axis ideal points are constructed by frame joins/meets. To combine
an already constructed finite vector P with nonzero components in
earlier axes and a nonzero point Q on the next axis, let P_inf,Q_inf
be their respective ideal directions (already constructed). They
are independent because their supports are disjoint. The two
lines P--Q_inf and Q--P_inf meet at P+Q, the fourth parallelogram
vertex. Its ideal direction is the meet of O--(P+Q) and
P_inf--Q_inf. Skip zero terms. This induction constructs every finite
[x0:x1:x2:x3:1] and every ideal point [x0:x1:x2:x3:0] with nonzero
first four components. Every projective point has one of these forms.
Since joins and meets cannot leave K, the ambient projective point
closure is exactly PG(4,K), using only point joins and line meets.

Tests: 984 real-field operation checks across six orthogonal coordinate
planes; 250 raw homogeneous equality checks; 250 conjugate-shadow
checks using the conjugated carrier coordinates and same integer
programs; 240 ambient affine-point and 232 nonzero ideal-point
constructions over real, conjugate, and selected residue fields.
Large coefficient integer programs at 16,32,64,128,256,512,1024 bits
use geometry to construct both operands, then independently compare the
four binary operations against exact golden pair arithmetic. See timings
and incidence counts in the output. These are tests and the preceding
coordinate identities are a general proof, not extrapolation from samples.

## 4. Strict internal finite chords: all reciprocal-scaled carriers

No ideal points, extended lines, or parallel constructions are needed
for this separate theorem. The real segment closure is defined by
adjoining the unique point in the strict interior of two segments
whose endpoints are already available.

In the first two coordinates use the following actual chord crosses
(all unshown coordinates zero):
- C=(-1/2,+1/2): chords 1--75 and 28--31.
- D=(+1/2,-1/2): chords 46--120 and 90--93.
- X_2=(1/2,0): diameter 1--120 and chord 88--107.
- Y_2=(0,1/2): diameter 46--75 and chord 12--119.

Let X_n=(1/n,0), Y_n=(0,1/n), where X_1,Y_1 are original unit nodes.
The segment joining X_n to C crosses Ly at
Y_(n+2)=(0,(1/n)/(1+2/n))=(0,1/(n+2)). Similarly join Y_n to D and meet
Lx to obtain X_(n+2). For all n>=1 the relevant segment parameter is
2/(n+2), strictly between 0 and 1, and the diameter parameter is
(1+1/(n+2))/2, also strictly between 0 and 1. Thus both intersections
are strict. The two initial pairs cover the odd and even sequences,
so every positive integer n yields X_n and Y_n. This produces
unbounded denominator primes, not just powers of 2.

Left multiplication by any actual carrier unit q is an orthogonal
permutation of the original nodes; it maps the whole proof to the
plane of q and q*i. No constructed point is supplied to this transformed
construction: original endpoints are selected by the verified node
action and the required segment solves are repeated. Hence (1/n)V
lies in the strict finite-segment closure for every positive integer n.
The reciprocal shells have distinct positive radii, so this closure
is infinite, although contained within the original convex hull.

The verifier checks 2048 scalar reciprocal constructions with n through
1024 on two axes, and reconstructs each of the 2040 distinct vertices
of 17 complete reciprocal shells using all 120 rotated native frames.
Only real chord intersection uses a strict order test; finite fields
have no compatible positive order. This is a subset theorem, NOT a
claim that the bounded real segment closure equals all finite K points
in the hull.

## 5. Prime-field residue realizations and reciprocal clocks

Reduce original coordinates in any odd residue field F of the golden
algebra. Inert p gives F_(p²), split p gives either F_p projection,
and p=5 gives the residue projection phi=3 (not the nonreduced ring).
The original half-coordinate encoding excludes p=2. The two diagonal
directions ±1 stay distinct at every odd p; horizontal and vertical
directions are independent. The golden seed intersection has coinciding
first coordinate phi/2 and nonzero opposing orthogonal parts whose
second coordinates differ by 1. Therefore the frame and golden seed
work universally over these fields even at the prior affine/metric
exception primes. The formulas in section 2 require no metric and work
over any field of odd characteristic with the native seed. The only
arithmetic singularity in the declared kernels is division by zero in
the given field. A nonzero
element of the full split or ramified algebra need not be a unit;
we do not claim the same division kernel on those rings.

The construction generates the prime subfield via additions of unity,
and for inert p the quadratic extension via a+b*phi. Thus the same
closure proof gives PG(2,F), PG(4,F), and all scalar registers in F.
The finite tests generate every scalar in each tested field before
operations, not by injecting arbitrary scalar coordinates.
For fields of size <=121 all binary input pairs are checked including
zero denominators being rejected for division (all nonzero divisors
are legal in a field); for larger fields use 500 reproducibly random
binary pairs. Negation is exhaustive for all generated positions.
20 residue realizations at 13 odd primes (including both projections
when split); 67592 generated scalars; 235858 arithmetic comparisons.
All exceptional primes from the preceding geometry audit are covered.

The corner seeds C and D also survive every odd residue field: the ambient
chords 28--31 and 90--93 have third and fourth coordinate differences 1,
independent of the planar diagonal direction, and their midpoint lies on
the corresponding planar chord. Their defining lines are distinct.

For the strict reciprocal ladder, the same incidence operation in
homogeneous coordinates gives X_n=[1:0:n], Y_n=[0:1:n], even at n=0
mod p. Joining X_n to C and meeting Ly gives Y_(n+2), with no
division by n. Similarly for D. Thus on the paired horizontal/vertical
registers the step n -> n+2 has period exactly p for every odd prime:
2 is nonzero and invertible and the additive order of 2 is p. The p
distinct positions include a single ideal point at n=0, then recover.
A single alternating-axis register returns to the *same axis* after
2p steps; the paired synchronous register is period p. This orbit
uses only the prime subfield even for inert characteristic. It is not
a prime-finding or speedup claim: the modulus is given.

## Reproduce

From repository root, with the earlier three verification modules present:

    python3 verification/iam_incidence_arithmetic_2026_12_08.py

The final output is recorded alongside the script. The build tests use
golden-pair arithmetic to evaluate incidence; the constructive programs
are joins and meets with original node seeds. No physical interpretation,
hardware synthesis, novelty/priority claim or asymptotic advantage is
asserted. Next useful test: characterize the strictly bounded closure
beyond reciprocal shells, measure homogeneous coefficient-growth and
projective rescaling costs, and explore native geometry as a compilation
target for arbitrary exact golden-field arithmetic programs.
