# IAM operator specification v0.3 — typed String, Golden, Fibonacci, and Holonomy calculus

**Status:** mathematical execution contract and research prototype specification; **not RTL**. This supersedes no existing hardware implementation. It extends the reviewed Native Comparative-Operator Calculus v0.1 and Chain/Hodge operator spec v0.2 while preserving their proof scopes. No new physical source/force law is asserted.

## A. Fundamental typed objects

| Type | Representation | Mathematical invariants | Required metadata |
|---|---|---|---|
| `Int` | exact signed integer | usual integer arithmetic | implementation width/overflow proof |
| `Golden` | pair `(a,b)` meaning `a+bφ` | `φ²=φ+1`; Galois σ; `N=a²+ab-b²` | exact coefficient scale, dyadic exponent if used |
| `GoldenRational` | exact pair of rationals (or golden integer pair + nonzero rational denominator) | field operations | denominator proof/normalization |
| `QuatGolden` | ordered Hamilton `(w,x,y,z)` of golden values | `ij=k`, `ji=-k`, quaternion conjugation anti-hom | full coordinate, scale and action side |
| `Carrier2I` | one of 120 unit quaternions, canonical full-coordinate ID | closure, inverse = quaternion conjugate | full-coordinate ↔ hardware label map |
| `PrimeString<X>` | seed + total generator on X | exact recurrence rule if stated | index origin, generator version |
| `BaseString<X>` | parent Prime String + named base | typed pointwise operation | base function, provenance |
| `ComparativeString` | parent + arity + ordered comparator | declared residual/termination | comparator, sign / split policy |
| `CFinite<R>` | central monic annihilator `C(E)` plus anchors | proven recurrence; may not be minimal | coefficient order low-to-high, initial states |
| `ClockSeat` | `(plate, full_quaternion, phase, orientation)` | chosen successor/return permutation | clock operator version; M/S edge model |
| `Chain_d` | oriented simplicial d-chains | exact ∂, ∂²=0 | fixed oriented basis, d=0..3 |
| `Transport` | invertible module map on oriented edge | inverse on reversed edge | source/target fiber, left/right, matrix/generator |
| `Holonomy` | ordered product of transports along based closed path | gauge-conjugate class, word order | path, basepoint, topology model, quotient |
| `FiberReturn` | permutation of projection fiber after observable cycle | exact return factors | full/observable state maps, fiber labels |
| `SubsystemCoset` | subgroup + basepoint and operation `x⋆_u y=xu⁻¹y` | local group isomorphic to subgroup | left/right, conjugation connector |

### No implicit coercions

`E` (String index), `T` (φ multiplication), `P` (clock seat permutation), `σ` (golden Galois), antipode `-q`, quaternion inverse `q̄`, and reversal of an ordered word have distinct type signatures. A source expression requiring one may never silently use another. Original and shadow clock transports must retain which graph is used:

- `MetricShadow`: both halves have nearest-neighbor criterion real dot `φ/2`.
- `GaloisTransportShadow`: shadow edge list is **σ** of original edge list, dot value `ψ/2`, not nearest-neighbor shadow geometry.

The edge sets are disjoint. `σ` is a simplicial map only for the second by construction. The two variants can be compared but never substituted without a proof.

## B. Compiler/constructor operator signatures

```
Prime(seed:X, generator:X→X) -> String<X>
Base(parent:String<X>, operation:X→Y) -> String<Y>
Direct(parent, unary) -> String
Compare(parent, ordered_tuple_fn, arity>=1) -> String
Split(parent, parts, recombine_rule) -> String<tuple>
Delta(parent) -> Compare(parent, b-a, 2)
Ratio(parent) -> PartialString; requires denominator unit/nonzero and field proof
CentralRecurrence(poly_low_to_high, anchors) -> CFinite
FibSeed(x0,x1) -> CFinite(C1=[-1,-1,1])
GoldenShift(x) -> (b,a+b)
GoldenGalois(x) -> (a+b,-b)
GoldenNorm(x) -> a²+ab-b²
GoldenInv(x) -> Partial(Golden | GoldenRational) depending on norm
PhiPower(n:int) -> Golden, n>=0; for n<0 use unit inverse
FibIndexedPhiPower(n:int) -> Golden, n>=0; multiplicative Fibonacci, NOT CFinite
OrderedProduct(factors: list<String<AssociativeRing>>) -> CFinite upper-bound ONLY when an associative-algebra/central-coefficient closure theorem is supplied; use the proved Lucas C_k generator when all factors are additive Fibonacci Strings
Commutator(x,y) -> OrderedProduct(x,y)-OrderedProduct(y,x)
PolynomialDiagonal(g(t),k) -> C_k(E)^(deg(g)+1) with verified polynomial domain
ClockTwistedFib(P, f0,f1) -> String<VectorGolden>; recurrence E²-P E-P²
MovingFib(U_edges, f0,f1) -> String<fibers>; variable recurrence
CovariantDelta(s,U) -> String<fibers> with next-fiber values
CovariantTemporalTriple(s,U) -> next-fiber-based exact comparator
Boundary(d,chains) -> Chain_(d-1), d=1,2,3
EdgeHodge(edge) -> 720-edge String, fixed approved geometry
GaugeTransform(connection,frames) -> conjugate transports, same closed holonomy class
InterfaceCycle(i, shadow_model) -> based one-chain, i=1..23
Holonomy(path, connection) -> Aut(M_base) or a group element of 2I for based closed paths; for open paths return a typed fiber-to-fiber map, not holonomy
ProjectToA5(2I_element) -> A5 quotient, central sign discarded
```

**Reconstruction gates:** proof of recurrence, exact anchors and validity segment, coefficients central where needed, no unproved quaternion factor commuting, no omitted sign, no zero-denominator inverse, declared fiber location, exact scaled widths, no insertion of source events inside a homogeneous recurrence without reset/forcing term.

## C. Proven recurrence family signatures (low-to-high coefficients)

- `C_1(E)=E²-E-1`: `[-1,-1,1]`.
- `C_2(E)=E³-2E²-2E+1`: `[1,-2,-2,1]`.
- `C_3(E)=E⁴-3E³-6E²+3E+1`: `[1,3,-6,-3,1]`.
- `C_k`: integer Lucas-only paired quadratics; guaranteed `k+1` output anchors for arbitrary data, perhaps lower minimal order for particular products.
- `D_t=tF_t`: `(E²-E-1)^2`, generically four initial values.
- `g(t)F_t^k`, nonzero polynomial degree `d`: `C_k(E)^(d+1)`, minimal `(k+1)(d+1)` if defined over characteristic zero.
- Clock-twisted `s_t=P^t f_t`: `(E²-PE-P²)`, with **operator** coefficients (not scalar ordinary coefficient arrays).
- Variable connection: `s_(n+2)=U_(n+1)s_(n+1)+U_(n+1)U_n s_n` with chronological order preserved.
- `L1` 720-edge Hodge: proven `p28(L1)=0`, and its own time String has recurrence `p28(E)`; spatial storage remains 720 registers before independent compression.
- `π1` of the specified 216-vertex 24-point-glued two-carrier complex: free `F23` (topological group, **not** an ordinary Fibonacci sequence); basis loops `ell_1..ell_23` with independent integer cocycle evaluation.

### Temporal predecessor/self/child comparison

For an additive Fibonacci recurrence `f_(n+1)=f_n+f_(n-1)` in one fixed module, `f_(n-1)+f_n+f_(n+1)=2f_(n+1)`. With transport, compare all samples at seat `n`:

`T_n = U_(n-1)s_(n-1) + s_n + U_n^(-1)s_(n+1) = 2U_n^(-1)s_(n+1)`.

For central sign-lift bits, a separate binary recurrence `(a,b)→(b,a+b mod2)` has one fixed state and a 3-cycle. Do **not** replace either with the historical Prime-state sign trit until an explicit map and test exist.

## D. Holonomy implementation gates

**Mathematical operator steps (no hardware cost assumed):**

1. Declare original/metric shadow versus original/Galois-transported shadow graph. Enumerate exact 216 coordinate IDs and 24 shared-core IDs by equality, not by local 1–120 numbering.
2. Construct complete edge incidence and oriented face boundaries; check ∂1∂2=∂2∂3=0.
3. Choose 23 based original/shadow interface loops `ell_i`; return path and **inverse path** arrays with orientation signs.
4. Verify 23×23 integer cocycle pairing matrix is the identity. Store the chosen `k0` and ordered `K` basis to reproduce labeling.
5. Attach arbitrary invertible unit-quaternion or exact R-linear maps to directed edges with `U(reverse)=U(edge)^(-1)`.
6. For each triangle, test ordered face holonomy; distinguish globally flat, subsystem-flat, and nonflat connections.
7. For each interface loop compute left-to-right or right-to-left ordered product **consistent with chosen transport action**; reject unbased or type-mismatched paths.
8. Test simultaneous gauge conjugation at basepoint, central `±1` lifts and image under `2I→A5`. The pair `i,j` must have commutator `-1` in the chosen witness connection.
9. If a physical IAM operator is proposed, separately measure the actual clock permutes all 120 coordinates, the same edge model, and the exact gate transports. No historical clock operator is replaced by the generic two-sided `aqb` test.
10. Only after passing all algebraic gates should the RTL team measure equal-workload area, carry depth, timing/route, word width, injection repair, and power.

## E. Cost and information contracts — not free by symmetry

A 23-generator holonomy representation is a *topological labeling of flat connections*, not proof that 23 hardware scalars suffice to store 216 vertex states or 1440 edge transports. The 49 inscribed 24-cell sums have rank 33 only, and their kernel is enormous. Nine central class readouts are exact for **conjugacy-invariant** sources but are not a lossless encoding for arbitrary localized defects. Any compiler using them must retain unobserved channels or refuse full reconstruction.

The mathematical `φ` multiplication is add/relabel, but a variable golden multiply uses variable integer products. The matrix/channel lowerings can move costs among adders, LUTs, FF, CARRY8 and timing paths; zero DSP does **not** prove add-only, lower resource or low power. Signed digit registers require explicit zero-detection, digit-set and carry rules before a cost assertion.

### Stage-gated disposition

- `ACCEPT/PROVED`: typed String hierarchy; golden and Fibonacci arithmetic; Lucas symmetric-power `C_k`; covariant difference, clock-twisted Fibonacci, `F23` gluing topology, chosen flat-connection holonomy and central binary lift freedom.
- `VERIFIED FINITE`: all 120 icosians, 24 shared sites, dual graph edge-model distinction, 23×23 cocycle witness, i/j commutator −1, 2400 face-flatness checks in both shadow models, native ratio gap, temporal triple, seed trajectory and integer product tests.
- `OPEN`: native 1080 clock phase/orientation map, dynamic injections, physical meaning, calibrated data requirements, RTL lowering and power/area/routed timing.
- `REFUTED`: Galois equals antipode; sigma sends original nearest neighbor to intrinsic shadow nearest neighbor; all multiplicative Fibonacci words are C-finite; all ring multiplication is shift/add without variable products; a 49-view readout inverts arbitrary 216-state data.