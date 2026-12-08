# Exact curve-area and route-comparison solver
**2026-12-08 · Aaron Stewart / Prime Framework IAM · mathematical audit.**
All rights reserved under the repository's existing terms. No new license is granted.

Continuation of EXACT_AREA_STRING_CLOCK_2026-12-08.md. This audit separates
exact signed projected area, swept-area bivector, unsigned lobe/union area,
and actual surface area. It does not assign physical meaning to the result.

## 1. General area carrier
For a declared piecewise differentiable path r:[a,b] -> R^d, define
B(r)=(1/2) integral r wedge dr. Components in coordinate plane (x,y)
are B_xy=(1/2) integral (x dy-y dx).
For an OPEN path, integral y dx=[xy]_a^b/2 - B_xy.
For a CLOSED path this reduces to -B_xy. The bivector measures oriented
projected area, weighted by winding, not the unsigned area of a
self-intersecting union or the surface area of a 4D spanning surface.

B(P followed by Q)=B(P)+B(Q), when endpoints agree.
Reversing a path negates B. A linear map M sends the bivector through
the induced exterior-square map. Translation by c adds c wedge
(r(b)-r(a))/2 (zero for closed curves).
A positive scalar lift lambda=phi^k scales B by lambda^2.

## 2. Polynomial trajectories through Base Strings
Normalize a panel to t in [0,1]; the samples are r(a+j(b-a)).
Let Delta=E-I. If the declared trajectory has degree d, its derivative
in normalized t is D=log(E)=sum_{k=1}^d (-1)^(k+1) Delta^k/k.
Advance the difference hierarchy by simultaneous additions. Form
s(t)=r(t) wedge D r(t); for d>=1, degree(s)<=2d-2, since the leading
degree-(2d-1) wedge is a vector wedged with itself and vanishes.
Use the previously derived finite area operator W(Delta)=Delta/log(E)
on this product:
B=(1/2) W(Delta) [r wedge log(E)r] at the panel origin.
Degree 0 gives zero. This is exact in Q(phi).

Independent power-basis reference for r(t)=sum_j c_j t^j:
B(a,b)=(1/2) sum_{k,l, l>0} l*(c_k wedge c_l)
             *(b^(k+l)-a^(k+l))/(k+l).
104 random trajectories in 2D and 4D, degrees 0..12;
520 additional split, reversal, lift, shadow, translation identities.

Example asymmetric diamond: x=t, upper y=t(1-t)(1+phi*t),
lower y=-t(1-t)/2, 0<=t<=1.
Counterclockwise orientation gives exact enclosed area 1/4+phi/12.
Crossing cubic y=t(t-1/2)(t-1) has signed integral zero and unsigned
lobe total 1/32. The roots and signs are certified by the given factors.

## 3. Finite harmonic curves, including eccentric and asymmetric
For r(theta)=c+sum_{k>0}[u_k cos(k theta)+v_k sin(k theta)],
full-loop B=pi sum_{k>0} k(u_k wedge v_k). Cross-frequency terms
vanish over a complete turn. Ellipse is the k=1 specialization,
B=pi u_1 wedge v_1, unaffected by translation, with signed projected
area scaling by determinant under shear or other linear transforms.
For an ellipse arc, B=(c wedge (r_b-r_a)+DeltaTheta*u_1 wedge v_1)/2.

Open-interval solution: set z=exp(i theta), r=sum_k c_k z^k,
and b_m=sum_{k+l=m} l*(c_k wedge c_l). Then
B(a,b)=i*b_0*(theta_b-theta_a)/2
      +(1/2) sum_{m!=0} (b_m/m)*(z_b^m-z_a^m).
No quadrature or polygonal approximation is involved. For native clock
endpoints theta=pi*n/15, all algebraic coefficients belong to Q(zeta_60),
with i=zeta_60^15 and phi=zeta_60^6+zeta_60^-6.
The exact representation is a pair of cyclotomic-field coefficients A+pi*B.
The witness implements the field using
Phi_60(X)=X^16+X^14-X^10-X^8-X^6+X^2+1.
A general rational-angle endpoint with another denominator may require
a different cyclotomic extension; arbitrary endpoints can retain exp(i theta).

Verified ellipses: nine axis ratios phi^(2k) for k=0,1,2,5,10,20,40,80,160;
semiaxes a=phi^k, b=phi^-k, shear and translation, enclosed area pi.
36 independently checked open arcs.
Asymmetric harmonic x=cos(theta)+(phi/5)cos(2theta),
y=sin(theta)+(1/5)sin(2theta): signed area pi(1+2phi/25).
Cardioid x=2cos(theta)-cos(2theta), y=2sin(theta)-sin(2theta): area 6pi.
Lissajous x=sin(theta), y=sin(2theta): signed area zero, not zero union area.
16 randomized 2D/4D harmonic loops compared with independent mode formula.

## 4. Discontinuous, piecewise, and disconnected boundaries
An actually discontinuous map does not give a unique filled region from its
endpoints alone. A jump needs a declared connector or separate component.
Strict boundary mode rejects any open gap; chord mode explicitly adds
B_chord(p,q)=p wedge q/2. A vertical jump contributes zero to integral y dx,
but the closure convention is still explicit for the bivector.
For multiple independent closed components, sum their oriented results
without inventing inter-component bridges.

Verified examples:
- Step graph, heights 1 on [0,1], 2+phi on [1,3]: unsigned area 5+2phi.
- Bow tie vertices (0,0),(2,2),(0,2),(2,0): signed area 0, two disjoint
  lobe interiors total 2 after exact split at (1,1).
- Disjoint unit squares: same orientation area 2, opposite orientation
  signed total 0, no invented bridge.
- Unit circle arcs theta=0..pi/3 and 2pi/3..pi, explicit chords:
  area pi/3+sqrt(3)/4.
- Upper semicircle closed by lower parabola y=x^2-1, x=-1..1:
  area pi/2+4/3. Mixed polynomial + harmonic representations.
- Annulus: oriented component difference pi*(R^2-r^2), golden radii.

Unsigned lobe/union area requires intersection/topology or certified
sign intervals. It is not in general obtained by taking abs(B).
The witness handles the above certified examples, not general algebraic
root isolation or arbitrary self-intersecting curve arrangement.

## 5. Actual native h30 open intervals
Committed clock C(q)=g5 q g6 and its shadow are used, not relabelled nodes.
The native two-factor principal-log interpolation has frequencies 17 and 7
in theta=pi*t/15; the shadow has 11 and 1.
These frequency choices are specified by the generator, not inferred from
the sampled tick permutation alone (which permits alias branches).

Exact discrete Fourier recovery of the four modes for all four clock loops,
then verify both the state and generator derivative at all 120 states.
The Fourier result is the declared continuous path because its mode space
has the specified generator action (equivalently, the generator and phase
branch uniquely determine the solution of the linear evolution equation).
Full-loop six-component area is checked against independent quaternion
group-mean formula from the baseline audit. Every start and length 0..30
is tested for endpoint primitive vs per-tick accumulation, reversal, and
antipodal invariance. An independently computed scalar Fourier product
integral y dx is checked against the open-path endpoint identity.
Forward and backwards routes to the same endpoint close exactly to the
full-loop area difference. This is not numerical integration of chords.

## 6. Commuting-factor diamond (new native route observable)
Let L(q)=g5 q, R(q)=q g6. For each seed q and every 1<=m<=4, 1<=n<=5,
compare routes L^m then R^n, versus R^n then L^m. Because L and R commute,
their endpoints match exactly. Along each edge use the declared
single-factor principal-log continuous rotation.

Set A=2 Im(g5), B=2 Im(g6), a^2=3-phi, b^2=3.
Let L0(q)=Aq, R0(q)=qB; alpha=4pi/5, beta=pi/3.
The closed oriented difference is
D/pi = U/a + V/b,
U=(alpha/pi)(m/2) [q wedge L0(q) - R^n(q) wedge L0(R^n(q))],
V=(beta/pi)(n/2) [L^m(q) wedge R0(L^m(q)) - q wedge R0(q)].

A left rotation spans a plane with q wedge L0(q) constant along its own
arc; a right rotation likewise. Their contributions above are exact
integrals, not chord areas. Under the Hodge star in orientation (1,i,j,k),
U is anti-self-dual and V self-dual; they are orthogonal. Thus
||D||^2/pi^2 = ||U||^2/(3-phi)+||V||^2/3 exactly in Q(phi).
Here ||D|| is the Euclidean norm of the bivector, NOT the area of a
minimal spanning surface and NOT a complete injective route fingerprint.

For unit q define gamma=<L0(q),R0(q)>/(a*b). The relative right rotation
acts on the anti-self-dual triple by angle 2n beta, while the left
rotation acts on the self-dual triple by 2m alpha. The perpendicular
part of each projected simple bivector has squared norm
a^2(1-gamma^2)/2 or b^2(1-gamma^2)/2. A rotation through 2x changes that
part by squared distance 4 sin^2(x) times its squared norm.
Consequently
||D||^2/pi^2 = (1-gamma^2)/2 *
 [ (alpha/pi)^2 m^2 sin^2(n beta) + (beta/pi)^2 n^2 sin^2(m alpha) ].
All factors are exact Golden operations since squared cosines/sines can be
read from the quaternion factor powers. Shadow uses psi=1-phi in the
coordinates, alpha=2pi/5, beta=pi/3. The positive square-root
normalizations are retained; do not conflate field conjugation with
an arbitrary continuous logarithm branch.

All 2,400 native factor diamonds and all 2,400 shadow diamonds had
matching endpoints, nonzero swept bivectors, exact Hodge split, and exact
norm factorization. 35 distinct squared norms in each embedding:
native 1x1 examples A,D (seeds 1,19): 773/3375-557phi/6750;
B,C (seeds 3,5): 989/6750+8phi/125.
Shadow 1x1 A,D: 341/6750+233phi/6750;
B,C: 449/6750-2phi/125, values expressed in original real phi.
128 independent single-arc Fourier checks across both embeddings.
This is the commuting-factor family, not yet the full pre-existing
time-diamond viewer network or its 1080-phase layout.

## 7. Inverse geometry
For fixed positive ellipse semiaxis a and prescribed area pi*T,
solve b=T/a exactly in Q(phi).
For fixed graph endpoints and a linear shape coefficient lambda,
B(lambda) is affine when the other coordinate is fixed; solve the
coefficient by exact nonzero area sensitivity. 80 independent examples
of each family verified against the forward area and, for polynomial
curves, the independent power-basis formula.

## 8. Golden lifted spirals
For r(t)=phi^t q(t) where q is a declared periodic finite harmonic curve,
r wedge r'=phi^(2t) q wedge q' (the radial derivative wedges to zero).
With theta=pi*t/15, b_m as in section 3, s=ln(phi)/pi, the exact
integral is the finite formal expression
B(a,b) = sum_m [i*b_m/30 *
 (phi^(2b)*zeta_30^(mb)-phi^(2a)*zeta_30^(ma))]
 /(2*s+i*m/15).
The transcendental ratio s is retained symbolically, never numerically
approximated. For the unit planar spiral this simplifies to
B=pi*(phi^(2b)-phi^(2a))/(60 ln(phi)).
All integer endpoints are exact Golden/cyclotomic coefficients.
Advancing both interval endpoints by 30 ticks scales this bivector
by phi^60. Shadow curve tests use the same positive real scale phi;
this is not a continuous real lift by negative psi.

## 9. Reproduction and boundaries
Run verification/iam_curve_area_solver_2026_12_08.py with the baseline
witness in the same directory. No third-party dependency; all mathematical
equalities use exact rationals, Golden pairs, or the explicitly defined
cyclotomic field and formal pi/log tags. Timings alone are floating point.
See verification/iam_curve_area_solver_results_2026_12_08.txt for the
full recorded output. No RTL timing, arbitrary unknown-function recovery,
general unsigned arrangement solver, pentlet implementation, or physical
interpretation is established by this audit.
