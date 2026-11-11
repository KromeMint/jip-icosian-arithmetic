# Native String Holonomy — full mathematical foundations, twisted Fibonacci calculus, and 23 original/shadow interfaces

**Research installment, 2026-11-11.** Status: **complete formal mathematics for the particular typed graphs and connections defined below**; exhaustive exact native verification for the finite examples; no physical holonomy, charge, four-clock/1080-tick identification, or FPGA improvement claimed. This is the stand-alone String Holonomy section complementary to the String Mathematics / Fibonacci / Golden Arithmetic chapter. It uses the original Prime/Base/Comparative/Split String vocabulary without replacing it.

## SH-01. Why a String needs a transport rule before its differences can be compared

In ordinary String Mathematics a String is a sequence `s_n` of values in one fixed additive group, and the difference is `Δs_n=s_(n+1)-s_n`. On the 600-cell a value can live at vertex, edge, face, 24-cell, clock phase, or shadow subsystem; two successive samples may therefore lie in **different fibers**. Subtracting them without a rule identifying their fibers is not a typed operation.

Let `R=Z[φ]` and let each fiber `M_v` be an additive R-module (often the same four-coordinate quaternion representation placed at different carrier seats). For a directed edge `e:v→w`, choose an **invertible R-linear map** `U_e:M_v→M_w` and require `U_(e⁻¹)=U_e⁻¹`. For a path `γ=(v_0,...,v_L)`, define its *ordered* transport

`U_γ = U_(v_(L-1)→v_L) ... U_(v_0→v_1)`.

When `v_L=v_0`, this is the **holonomy** of the specified connection around the loop. For an open path, it is a map between two fibers, not yet a loop holonomy. Scalar/string inputs can be measured along the path with their own local values; a return of vertex labels alone is not necessarily a return of values or transports.

The **covariant comparative substring** is

`(∇_U s)_n = s_(n+1)-U_n s_n`, `U_n:M_(v_n)→M_(v_(n+1))`.

It is the ordinary difference at `U_n=I`, and it is the `r`-tuned difference when `U_n` is multiplication by a central constant `r`. Thus the historical tuned comparator becomes a special case of a **transport-aware String comparator**, with the required extra fiber-type data made explicit.

### SH-02. Gauge covariance and honest return conditions

Choose independent invertible local changes of frame `g_v:M_v→M'_v`. Set `s'_n=g_(v_n)s_n` and `U'_e=g_w U_e g_v⁻¹`. Then direct substitution gives

`∇_(U') s'_n = g_(v_(n+1)) ∇_U s_n`.

For a closed path based at `v`, the ordered holonomy changes only by conjugation:

`U'_γ=g_v U_γ g_v⁻¹`.

Therefore **the identity/nonidentity distinction and the conjugacy class of the holonomy are frame-independent** (for a fixed chosen connection and closed path). The literal matrix components generally depend on the chosen frame.

If all transports are **pure frame changes** `U_(v→w)=g_w g_v⁻¹` using a globally defined `g_v`, then products telescope:

`U_γ=g_(v_L)g_(v_0)⁻¹=I` for every closed loop.

Thus frame changes *alone* cannot manufacture nontrivial holonomy. On a lifted quaternion path ending at the antipode `q_L=-q_0`, the **spinor lift** may return a central `-1` while its adjoint action returns the identity. A path that returns only in a quotient is not the same as a loop in the full 2I state space. Every such claim must specify its fiber and quotient.

### SH-03. A group-valued comparative String and full ordered reconstruction

For group-valued samples `q_n`, define the right relative comparison `d_n=q_n⁻¹q_(n+1)` (or separately the left relative comparison `q_(n+1)q_n⁻¹`). The ordered reconstruction is

`q_n=q_0 d_0 d_1 ... d_(n-1)`.

This follows by cancellation of consecutive products in the **displayed order**, without commutation. Similarly, if `U_n` acts by left multiplication then `q_n=U_(n-1)...U_0 q_0`. These right/left conventions are distinct and cannot be exchanged in the noncommutative quaternion group.

The return of a *comparative observation* is weaker than the full state return: if a projection `π:X→Y` is compatible with a state permutation `T:X→X` and an observable permutation `τ:Y→Y`, a closed observable `L`-circuit induces a **fiber-return permutation** `T^L|_(π⁻¹(y))`. Its nontriviality is a precise monodromy/holonomy of the defined finite map, even though `τ^L(y)=y`. A fixed observation does not reconstruct the hidden state unless that fiber permutation is the identity and the initial fiber label is known.

## SH-04. Clock-twisted Fibonacci Strings: the new exact bridge

Let `P` be an invertible R-linear operator on an R-module `M`. The specific restricted icosian test clock `C(q)=g_5 q g_6` induces a **permutation** `P` of 120 vertex seats, with `P^30=I` and `P^15` the antipodal **relabeling**, not scalar negation of a stored value. The choice of `g_5,g_6` with orders five and six defines a mathematical test; it does not assert the author's complete h30/four-clock geometry.

Let `f_n∈M` obey the ordinary Fibonacci String rule `f_(n+2)=f_(n+1)+f_n`. Define the transported String

`s_n=P^n f_n`.

Then, since `P` commutes with integer scalars,

`s_(n+2)=P s_(n+1)+P² s_n`.

**Proof:** `s_(n+2)=P^(n+2)(f_(n+1)+f_n)=P(P^(n+1)f_(n+1))+P²(P^n f_n)`. Hence the **covariant Fibonacci comparator** is

`C_(F,P)(E)=E²-PE-P²`, and `C_(F,P)(E)s=0`.

Over the golden coefficient field, its exact factorization is

`E²-PE-P²=(E-φP)(E-ψP)`

because `φ+ψ=1`, `φψ=-1`, and the shift `E`, constant operator `P`, and central golden scalars commute. **All coefficients can be represented as exact native operator/scale pairs.** A factorized mathematical identity is not a measured free RTL implementation.

**Negative control:** a generic transported String `s_n=P^n F_n v` will **not** satisfy the untwisted additive Fibonacci recurrence `s_(n+2)=s_(n+1)+s_n`, because successive factors sit in different carrier seats. Nor is `s_n` generally 30-periodic: `P^30=I`, but the Fibonacci amplitude `F_(n+30)` differs from `F_n`. A periodic seat schedule does not imply periodic data.

For a time-variable connection define `G_0=I`, `G_(n+1)=U_n G_n` and `s_n=G_n f_n`. Then exactly

`s_(n+2)=U_(n+1)s_(n+1)+U_(n+1)U_n s_n`.

This is the **variable-connection covariant Fibonacci rule**. Its proof is the same distributive substitution as above, and **the ordered product `U_(n+1)U_n` must not be reversed**. The sequence can use arbitrary invertible local quaternion transporter maps; an ordinary constant-coefficient polynomial annihilator does not automatically exist when `U_n` varies.

### SH-04a. A genuine covariant temporal trit comparison — without inventing a sign trit

The historical temporal comparison considers **ancestor, self, and child**. In a moving seat those are values in three different fibers; they must be transported before addition. For the connections of SH-04 define at the middle seat

`T^U_n = U_(n-1)s_(n-1) + s_n + U_n⁻¹s_(n+1)`.

The variable-connection Fibonacci rule in the form `U_n⁻¹s_(n+1)=s_n+U_(n-1)s_(n-1)` gives the exact comparator identity

`T^U_n=2U_n⁻¹s_(n+1)`.

**Proof:** substitute the previous Fibonacci identity into the first displayed sum and collect the three terms. This works for central golden coefficients and for *additive* quaternion module values under invertible R-linear transports. It fails if the transport is omitted, if a nonlinear injection breaks the recurrence, or if one replaces the sum by a noncommuting quaternion product. In the 30-tick candidate clock with `U_n=P`, the independent program tested 39 positions across every one of the 120 golden-valued seats and found exact equality.

The *central binary signs* associated with lifts of a Fibonacci word have their **own** distinct arithmetic `(r,s)→(s,r+s mod 2)`: one fixed zero pair and one 3-cycle on the other three sign pairs. A binary two-register period-three transformation is **not** yet the author's Prime-state sign trit, h12/h24 clock label or physical charge. Comparing them requires a defined map, not an analogy.

## SH-05. Fibonacci *word* String holonomy is a distinct object

The 2I-valued Fibonacci word is the **nonlinear ordered** comparator

`T(x,y)=(y,yx)`, `T⁻¹(u,v)=(u⁻¹v,u)`.

This is not `E²-E-I`; it is a reversible permutation of the finite set `2I×2I`. Earlier independent exact enumeration produced **14,400** pair states and **784** full word circuits. It also produced a complete lower-dimensional observable top.

For unit icosians write doubled trace registers

`A=2Re(x)`, `B=2Re(y)`, `C=2Re(xy)` in `Z[φ]`.

For the same ordered word step, quaternion quadratic identity `y²-By+1=0` gives

`(A,B,C)→(B,C,BC-A) =: τ(A,B,C)`.

**Proof:** `2Re(y²x)=B·2Re(yx)-2Re(x)=BC-A`. The map is polynomially invertible on the full golden triple domain by `τ⁻¹(U,V,W)=(UV-W,U,V)`. It preserves

`J(A,B,C)=A²+B²+C²-ABC`, because substituting `(B,C,BC-A)` causes the quartic terms to cancel and leaves exactly `J(A,B,C)`.

The standard ordered quaternion commutator identity gives

`J=2+2Re(xyx⁻¹y⁻¹)`.

Thus its **ordinary difference String** `ΔJ_n=0` has a constant Root immediately, whereas the full ordered quaternion word can continue through a long cycle. This is an exact demonstration that a simple terminated *observable* String does not imply state closure.

The previous exhaustive data distinguish **261 trace triples**, **25 trace cycles**, **296 simultaneous 2I-conjugacy classes of pairs**, and **784 full quaternion-word circuits**. Thirty-five trace triples contain two different simultaneous-conjugacy classes; a trace triple is not an inverse address for the quaternion pair. Full fiber-return permutations have factors up to 5. These counts are previously verified finite results, not newly re-derived by this chapter's short algebraic proof.

**Scalar golden-indexed contrast:** `Q_n=φ^(F_n)` obeys `Q_(n+2)=Q_(n+1)Q_n` but is *not C-finite* in any fixed linear finite-order sense; it grows faster than exponentially. Only after restricting the word to a finite reversible group does a general period-based annihilator become available. Do not import a 2I word circuit period into the unbounded golden-number String.

## SH-06. The native simplicial String complex, typed by degree

The original nearest-neighbor 600-cell boundary has exact object census

`120 vertices → 720 undirected edges → 1200 triangular faces → 600 tetrahedra`.

Fix orientations and let `∂1:C1→C0`, `∂2:C2→C1`, `∂3:C3→C2` be the integer signed boundary matrices. Each consecutive composition is identically zero, because every codimension-two face of an oriented simplex appears twice with opposite signs:

`∂1 ∂2=0`, `∂2 ∂3=0`.

The verified rational ranks are `119,601,599`, so in a single 600-cell every 720-dimensional edge cochain decomposes into an `119`-dimensional exact-gradient part and a `601`-dimensional circulation part, with no first cohomology. **A vertex String cannot reconstruct arbitrary edge Strings.** This directly answers a type boundary in the 600-cell research: Hailo's edge `rho_hat_e` cannot be silently replaced by a four-valued node-clock lookup.

For an edge String, the exact Hodge operator

`L1=∂1^T∂1+∂2∂2^T`

acts on 720 integer/golden edge registers. The previous exhaustive native proof produced a degree-28 monic integer minimal polynomial `p28`, with nonzero constant and no root at 1; hence `p28(L1)=0`, `L1⁻¹` is a finite degree-27 rational polynomial in `L1`, and `p28(E)` annihilates each scalar component of the String `L1^n f`. That recurrence is finite but does **not** give an ordinary-difference Root or reduce 720 independent initial edge inputs to 28.

The 25 inscribed 24-cell membership vectors `b` obey `A b=3(1-b)` for the nearest-neighbor adjacency A. Their edge cuts `∂1^T b` are 15-eigenvectors of `L1`, spanning a 16-dimensional subspace. This is a native subsystem-to-edge String bridge; which part of a physical source lives in it remains a separate measurement.

## SH-07. Two different shadow edge constructions — an essential non-equivalence

Let `G=2I` be the original 120 vertex quaternions, `W=σ(G)` their golden Galois images, and `K=G∩W` the 24 shared rational-coordinate vertices. Exact native enumeration gives `|G∪W|=216`.

**Model M (intrinsic-metric shadow):** independently build each half's nearest-neighbor graph using the same real 600-cell dot-product criterion `<u,v>=φ/2`. Both halves then have their own `720` nearest-neighbor edges and form their own simplicial 600-cell boundaries. Galois is an algebra homomorphism on quaternion multiplication **but not a graph isomorphism** from the original metric graph to the shadow metric graph.

**Model S (algebraically transported shadow):** define shadow edges **by transport** `E_W^σ={ (σ(u),σ(v)) : (u,v)∈E_G }`; carry every face and tetrahedron across σ. This is another abstract 600-cell simplicial complex with exactly the same `120/720/1200/600` incidence counts, and σ is now a simplicial isomorphism *by construction*. But these edge pairs satisfy `<σ(u),σ(v)>=σ(φ/2)=ψ/2`, **not** the shadow's intrinsic nearest-neighbor criterion `φ/2`.

These two shadow edge sets have **no common edges**. Both are legitimate *different* mathematical constructions; they cannot be merged by relabeling and assumed to preserve the same geodesic, curvature or clock edges. This is one of the most important source-reconciliation boundaries in the expanded mathematical corpus. It is proved by applying the exact ring automorphism σ to the native dot product and independently enumerated over all original nearest-neighbor edges by two golden quaternion implementations.

## SH-08. The 216-vertex gluing has 23 independent interface cycles

Choose either Model M or Model S for the shadow simplicial boundary, and construct the abstract complex `X` by taking the union of the two 600-cell boundaries **identifying only the 24 shared vertices K**. Do **not** add any other cross-sheet edge, face or tetrahedron. In both constructions the original and shadow edge sets are disjoint and the common 24 vertices have no nearest edges between themselves within either half.

The two carrier boundaries are combinatorial 3-spheres: each is connected and simply connected and has `H3=Z`. Gluing along 24 isolated points therefore creates a graph of two simply connected spaces with **24 separate connectors**. One connector joins the two spaces; every other connector adds one independent circle. By the generalized van Kampen theorem for disconnected intersections, or by contracting paths within each simply connected piece in a graph-of-spaces model, the exact fundamental group is

`π1(X) ≅ F_23`, the free group on **23 generators**.

Abelianizing gives `H1(X;Z)=Z^23`. Since the pieces carry independent 3-dimensional fundamental classes, `H3(X;Z)=Z²`, and the positive-dimensional second homology remains zero. Together with connectedness the Betti numbers are

`(β0,β1,β2,β3)=(1,23,0,2)`.

The exact simplicial census `f=(216,1440,2400,1200)` and ranks `(rank∂1,rank∂2,rank∂3)=(215,1202,1198)` independently yield the same Betti numbers and Euler characteristic `216-1440+2400-1200=-24`.

### SH-09. Constructive cycles and integer dual comparison Strings

Fix base shared vertex `k0∈K`. For each of the other 23 shared vertices `kj`, choose any original-carrier edge path `A_j:k0→kj` and any intrinsic-metric shadow path `B_j:k0→kj`. Define the signed 1-chain

`ℓ_j=A_j - B_j` (follow A_j forward, then B_j backwards).

Its boundary is `∂1ℓ_j=(kj-k0)-(kj-k0)=0`. Therefore every `ℓ_j` is a closed interface cycle.

To certify these cycles are **not merely combinations of triangular boundaries**, define the integer edge 1-cochain `α_i` by:

- on oriented **original** edge `(u→v)`, `α_i(u,v)=[v=ki]-[u=ki]`;
- on every oriented **shadow** edge, `α_i=0`.

Inside the original complex α is a vertex derivative so it sums to zero around every triangular face; inside the shadow complex it vanishes identically. Thus α is a global closed 1-cochain. Evaluate it on ℓ_j: its original path telescopes to `[kj=ki]-[k0=ki]=δ_ij`, while its shadow term is zero. Hence

`<α_i,ℓ_j>=δ_ij` for all `1≤i,j≤23`.

This exact **23×23 identity pairing** proves independent nontrivial cycle classes. The 23 interface classes exhaust H1 by the 23-dimensional upper bound from the gluing. Our deterministic exact programs constructed all 23 paths and evaluated all 529 integer pairings in both native quaternion implementations.

In **Model S only**, choose `B_j=σ(A_j)`. Because each `kj` is fixed by σ and σ transports every original edge to a shadow edge of Model S,

`σ(ℓ_j)=σ(A_j) - σ(σ(A_j))= -ℓ_j` as a signed 1-chain, and the induced based loop maps to `ℓ_j⁻¹`.

**Do not apply this claimed simplicial symmetry to Model M.** σ(original nearest edge) is not an intrinsic shadow nearest edge. In the free group `F23`, sending each generator to its inverse defines a group automorphism, **not** the anti-homomorphism `w↦w⁻¹` on arbitrary words (the latter also reverses factor order). This distinction is essential for ordered quaternion holonomy.

## SH-10. Exact nontrivial 2I holonomy: both halves flat, interface not flat globally

The 23 free generators allow a representation `ρ:π1(X)→2I` determined by **any chosen 23 ordered group elements** `h_1,...,h_23`. This is not an empirical claim: a map from a free group is uniquely defined by its images on a free generating basis, without additional relations. Up to a global change of fiber frame, two representations related by simultaneous conjugation have gauge-equivalent based Wilson loop data.

There is an explicit **local transport realization** of every such assignment, including noncommuting gates. On all edges of the original 600-cell set `U_A(v,u)=1`. On shadow vertices choose a frame label `g_B(x)∈2I` with

`g_B(k0)=1`, `g_B(kj)=h_j⁻¹` for `j≥1`, and `g_B(x)=1` for every shadow-only outer vertex.

Define the transport on a directed shadow edge `u→v` by left multiplication by `g_B(v)g_B(u)⁻¹`. This is **pure gauge and flat on the shadow half**: the ordered product on any closed shadow-only triangle or loop telescopes to identity. The original half is identically flat as well. But around the mixed interface loop `ℓ_j`, original transport is 1 and the return shadow path transport is `g_B(k0)g_B(kj)⁻¹=h_j`. Therefore

`Hol(ℓ_j)=h_j`.

This exhibits a **nontrivial global connection that is flat on each entire subsystem**, with all holonomy residing in their mismatch at the 24-point interface. It is not a chosen physical IAM field; it is an existence and reconstruction theorem for mathematical transport assignments on the specified graph-of-spaces.

For a concrete witness set `h_1=i`, `h_2=j` and all other `h_j=1`, where `i,j` are native Q8 elements inside 2I. The ordered commutator loop has holonomy

`[i,j]_group = i j i⁻¹ j⁻¹ = -1`.

The center `Z(2I)={±1}` makes this central result **invisible under the adjoint orientation action** (`Ad_(-1)=I`), while the spinor lift retains it as a sign. Two independently implemented exact icosian multipliers verified the ordered commutator, both half-flatness conditions and the conjugation identity. The result needs neither imported electromagnetic charge nor a field-strength interpretation.

The quotient `2I/{±1}≅A5`. Every fixed `A5` representation of the free group `F23` has **exactly 2^23 distinct 2I lifts** as based homomorphisms, because each of the 23 free generator images has two independent preimages under the central covering. There are no relators to impose additional sign constraints. This is a clean algebraic **binary** sign-register result. It is not the author's separately hypothesized three-valued Prime-state sign, nor a statement that `2^23` signals are physically independently stored.

## SH-11. Connecting 24-cell, H12/H24 and six-vertex gate subsystems

Every 24-cell support `C=uH` with `H≅2T` a subgroup and `u∈C` has the **basepoint-relative** local multiplication

`x⋆_u y=xu⁻¹y`.

Writing `x=u h_x,y=u h_y` gives `x⋆_u y=u h_x h_y ∈C`. Thus it is associative, has identity `u`, inverse `u h⁻¹` for `x=u h`, and supplies a complete copy of `H` on a translated 24-cell without asserting the translated set is a subgroup under *ambient* multiplication. The same proof applies to cyclic-six hexagon and two-vertex antipodal cosets. The choice of basepoint is part of the type and must be retained.

A transport of the local multiplication between two cosets `uH` and `vH` can be chosen as `x=u h→v h` and is an isomorphism of these **basepoint-relative** products. Between conjugate subgroups `H` and `H'`, a connector conjugating `H→H'` must be recorded. Around a loop, these connector choices determine a holonomy and cannot be inferred from overlapping subset cardinalities alone.

For the 216-node original/shadow union, the 49 overlapping inscribed 24-cell readouts have rank 33, so their 49 totals cannot reconstruct all 216 vertex fields, let alone all 1440 oriented-edge fields. In particular, 23 interface cycles are not interchangeable with 23 independent physical degrees of freedom until an edge-connection representation and a state-to-holonomy map are specified. A future operator can map edge transports to generator holonomies, but its order conventions, inverse, gate selection and physical semantics must be measured separately.

## SH-12. Generalized String Holonomy grammar and reconstruction contracts

A mathematically valid typed grammar can now declare:

```
Prime(seed, generator)
Base(parent, pointwise_operation)
Direct(parent, unary_operation)
Compare(parent, ordered_operator, arity)
Split(parent, components, reconstruction_contract)
LinearRecurrence(parent, central_monic_polynomial)
FibSeed(a,b,tagged_seed_channels)
Golden(pair, optional_dyadic_scale)
QuatGolden(ordered_coordinates, optional_dyadic_scale)
Seat(plate, vertex_full_quaternion, clock_phase, orientation)
Chain(degree=0|1|2|3, model=M|S, oriented_basis)
Transport(edge, invertible_linear_map, action_side, model)
CovariantDifference(section, transport)
CovariantFib(section, transport_sequence)
Holonomy(closed_path, ordered_transports, basepoint, gauge)
ObservableFiberReturn(full_state_map, projection, observable_cycle)
SubsystemCoset(subgroup, basepoint, local_product)
```

Every recurrence must identify **which** index shift it annihilates and whether it acts on scalars, componentwise quaternion values, a vertex state array or a fiber-valued section. A valid mathematical annihilator requires a proof; its **minimality** requires another proof/certificate. The actual physical four-clock successor and 1080-tick phase operator remain unassigned and cannot be silently replaced by the mathematically tested `C(q)=g5 q g6` family.

A correct reconstruction record includes: source generator/seeds, comparator and domain, full initial anchors, recurrence or transport validity segment, all sign/orientation labels, adjacency model M versus S, subgroup basepoints, source/injection events, output fiber and exact width/scale conditions. If any comparator is nonlinear, if a quotient observation is lossy, if a Galois map changes the edge relation, or if an injection violates recurrence, **stop automatic reconstruction unless a separate proof covers that case**.

### SH-12a. Holonomy Strings over time, not merely one static loop

Choose based loops `ℓ_1,...,ℓ_23` and an **explicitly declared** succession of edge connections `U_e(n)` indexed by an external experimental time `n`. The resulting full **holonomy Strings** are

`H_j(n)=ordered_product_(e along ℓ_j) U_e(n) ∈2I`.

Their native *right relative comparative substring* is the ordered group quotient

`D_j(n)=H_j(n)⁻¹ H_j(n+1)`, so that `H_j(n)=H_j(0)D_j(0)...D_j(n-1)`.

This is an exact, lossless reconstruction of the full based holonomy **if the initial lift and every ordered difference are retained**. The scalar comparison `2Re(H_j(n))` is central under conjugation and takes one of the nine native scalar values, but it is many-to-one; it cannot reconstruct the group element or the original edge connections. Reduction to the `A5` orientation quotient additionally identifies `±H_j` and erases the central spin sign. A change in a scalar class readout does not by itself identify a physical field-strength change or an element of the historical sign trit.

For each oriented triangle `f`, define `W_f(n)` as its ordered three-edge connection product. `W_f=1` is an *exact local flatness test*; the example in SH-10 has `W_f=1` for **every** triangle in each 600-cell, yet its mixed-interface loops have nontrivial `H_j`. This separates local curvature certificates from global interface holonomy without relying on unmeasured physical interpretation. To make a running IAM computation, the operator must include an actual measured time update `U_e(n)→U_e(n+1)` and an injection repair rule; neither is implied by the geometry alone.

## SH-13. Proof and verification classifications

**PROVED as general identities:** typed covariant difference and gauge covariance; transport product ordering; pure-frame no-go; clock-twisted Fibonacci factorization and variable-connection rule; trace-top update/invariant; general free-generator representation theorem; basepoint-relative coset algebra; the Model S Galois loop inversion law; the `2^23` central lifts of fixed A5 representations.

**PROVED for the defined finite combinatorial models via exact enumeration and explicit witnesses:** `120/720/1200/600` per 600-cell; `216` shared-carrier sites, `24` fixed core vertices; Model M versus Model S edge distinction (their 720-edge sets are disjoint); Betti `(1,23,0,2)` and `π1=F23` for the specified gluing; 23 explicit cycles with 23 integer cocycles; exact nontrivial chosen `2I` holonomies `i,j,-1` and flatness on all shadow triangular faces.

**PREVIOUSLY INDEPENDENTLY VERIFIED, not reclassified as new work:** 784 quaternion Fibonacci word circuits, 261 trace triples, 25 trace circuits, 35 ambiguous conjugacy fibers, 49 overlapping 24-cell readouts of rank 33, nine central adjacency operators and the exact degree-28 720-edge Hodge recurrence.

**DISPROVED for the stated domains:** `σ` equals the antipodal fold; `σ` preserves nearest-neighbor metric edge pairs between the two carriers; a loop of pure quaternion frame changes alone yields nontrivial adjoint holonomy; a 30-periodic seat permutation forces a Fibonacci-amplitude String to be 30-periodic; trace-only states uniquely reconstruct all quaternion states; 49 aggregate values fully reconstruct 216 independent inputs.

**OPEN:** which (if any) of the 23 abstract interface holonomy generators correspond to actual wired IAM gate loops; complete native four-clock/1080-tick phase definition; orientation and charge/Prime-state sign semantics; actual edge density `ρ_hat_e` on arbitrary injected states; exact synthesis, routing, timing, power and injection-aware data reconstruction on the KV260.

**Historical sources preserved:** String Mathematics modules 1–6, the quaternion v4/v5/v6 studies, the user's native clock-scope document, and the native 600-cell/216 state verification notebooks. No previously reported physical or engineering statement is upgraded by the mathematical existence of these connections.

---

# Part II — Complete proof obligations: covariant String reconstruction, 600-cell topology, 24-cell projectors and ordered holonomy

**Publication note (2026-11-11):** This is part of the same self-contained chapter, not a supplementary link hiding the proof. All maps below have declared domains and source/target fibers. “Holonomy” means an **ordered connection return**; a closed seat orbit without a connection is not automatically holonomy. All statements concern the explicitly chosen 600-cell and original/shadow graph models, not an asserted physical gauge or the unverified historical 1080-clock successor.

## P-H.1. Covariant comparison and changes of frame

Let `M_v` be a left module over `R=Z[φ]` for every seat `v`, and for each oriented edge `e:v→w` choose an invertible `R`-linear transporter `U_e:M_v→M_w` with `U_(e^-1)=U_e^-1`. For an oriented path `(v_0,...,v_n)` write

`G_n=U_(n-1) ... U_1 U_0 : M_(v0)→M_(vn)`, `G_0=I`.

**Theorem P-H1 (covariant comparator).** `∇_U s_n=s_(n+1)−U_n s_n` transforms covariantly under arbitrary local invertible frame changes `h_v:M_v→M'_v`.

**Proof:** the transformed transport is `U'_n=h_(n+1)U_n h_n^-1`, and the transformed section is `s'_n=h_ns_n`. Then

`∇_(U')s'_n=h_(n+1)s_(n+1)−h_(n+1)U_n h_n^-1 h_n s_n=h_(n+1)∇_U s_n`. ∎

For a based closed loop `γ` at `v_0`, each intermediate `h_v` cancels in the ordered product, leaving `Hol'(γ)=h_(v0) Hol(γ) h_(v0)^-1`. Thus its group conjugacy class and the identity test are gauge-independent. **If** every transporter is a pure frame difference `U_(v→w)=g_w g_v^-1` for a single globally defined field of frames, every based loop telescopes to identity. A nontrivial interface representation therefore requires additional edge-connection data, not merely choosing a different quaternion seat at each tick.

## P-H.2. Exact forced Fibonacci Green String and injection localization

We add a proof that was missing from the first holonomy release.

Let `U_n:M_n→M_(n+1)` be invertible `R`-linear maps, not necessarily mutually commuting, and define `G_n=U_(n-1)...U_0`. Let an **inhomogeneous covariant Fibonacci String** satisfy

`(1)   s_(n+2)=U_(n+1)s_(n+1)+U_(n+1)U_n s_n+r_n`, with `r_n∈M_(n+2)`.

**Theorem P-H2 (full reconstruction).** Given initial anchors `s_0,s_1`, every `U_n`, and every residual `r_n`, the complete future is uniquely determined. Explicitly, with `f_n=G_n^-1 s_n` and `e_n=G_(n+2)^-1 r_n`, for all `n≥2`,

`(2)   f_n=F_(n-1) f_0+F_n f_1+Σ_(j=0)^(n-2) F_(n-j-1) e_j`, and `s_n=G_n f_n`.

**Derivation, line by line:** multiply (1) on the left by `G_(n+2)^-1`. Since `G_(n+2)=U_(n+1)G_(n+1)=U_(n+1)U_nG_n`, the two first terms become `f_(n+1)` and `f_n`. The recurrence reduces exactly to

`(3)   f_(n+2)=f_(n+1)+f_n+e_n`.

For `n=2`, (2) reads `f_2=f_0+f_1+e_0`, exactly (3). Assume (2) at both indices `n` and `n+1`. Summing them and adding `e_n`, then using `F_(m+1)=F_m+F_(m-1)` on each coefficient, gives `F_(n+1)f_1+F_n f_0` and each residual coefficient `F_(n+1-j)`, including the new `F_1e_n=e_n`. This is precisely (2) at index `n+2`. The proof uses **only additions and integer Fibonacci coefficients** in a left module and does not commute the noncentral `U_n` with one another. ∎

**Corollary (single disturbance).** If exactly one residual at index `j` is nonzero, the correction to any later state is

`δs_n=G_n F_(n-j-1) G_(j+2)^-1 r_j` for `n≥j+2`, and zero before. Thus an injected disturbance has an exact transported Fibonacci impulse-response coefficient, **provided** the propagation remains linear and all transport maps are recorded. A finite residual String plus both anchors is lossless. An unrecorded residual is not reconstructible from the clean recurrence.

**Gauge test.** Under frame changes `h_n`, the residual becomes `r'_n=h_(n+2)r_n`, while `G'_n=h_nG_nh_0^-1`; thus `e'_n=h_0e_n` and formula (2) transforms exactly into `s'_n=h_ns_n`. Injection localization is not an artifact of a particular global frame.

**Failure controls:** (i) Delete a nonzero `r_j`: the predicted `s_(j+2)` differs immediately by that residual. (ii) Reverse `U_(n+1)U_n`: for noncommuting quaternion left actions it gives the wrong transport. (iii) Project to `2Re` or a quotient before keeping the lift: the projection can discard the information needed for full reconstruction. (iv) If the injection changes `U_n` itself, an old transporter history is invalid; a new, piecewise connection must be recorded. Neither periodic carrier seats nor a zero residual elsewhere repairs that missing information.

## P-H.3. The Fibonacci-word top is not the additive Fibonacci String

In the finite native unit quaternion group `G=2I`, define the ordered word transition `W(x,y)=(y,yx)`. The inverse formula is

`W^-1(u,v)=(u^-1 v,u)`, because `W(u^-1v,u)=(u,u(u^-1v))=(u,v)`.

Therefore `W` permutes the finite set `G²`, and each trajectory is periodic. This is a **nonlinear multiplicative recurrence**, not `E²-E-I` on an additive module.

Write `A=2Re(x)`, `B=2Re(y)`, `C=2Re(xy)` in `Z[φ]`. For every unit quaternion `y`, the identity `y²−By+1=0` follows from `y+y^-1=B` and `yy^-1=1`. Left or right multiplying that identity and taking the real part yields

`2Re(y²x)=B(2Re(yx))−2Re(x)=BC−A`.

Hence the three-register comparative String step is the polynomial permutation

`(A,B,C)→(B,C,BC−A)`, with inverse `(u,v,w)→(uv−w,u,v)`.

**Invariant derived without a borrowed black box.** Let `tr(q)=2Re(q)`; then `tr(q)=tr(q^-1)` for unit quaternions, `tr(ab)=tr(ba)` and `tr(q²)=tr(q)²−2`. Substitute `x^-1=A−x`, `y^-1=B−y` and expand **in order**:

```
tr(x y x^-1 y^-1)
 = AB tr(xy)−A tr(x y²)−B tr(x y x)+tr((xy)²)
 = ABC−A(BC−A)−B(AC−B)+(C²−2)
 = A²+B²+C²−ABC−2.
```

The middle equality uses `tr(x y²)=BC−A`, `tr(x y x)=tr(x² y)=AC−B` by cyclicity of the scalar real part, and `tr((xy)²)=C²−2`. Therefore

`J=A²+B²+C²−ABC=2+tr([x,y]_group)`.

The same identity can be checked by substituting `(B,C,BC−A)` into `J`; every quartic and cubic term cancels, giving the original `J`. Hence the invariant `J_n` has the **ordinary-difference Terminator** `ΔJ=0`, even when the underlying pair-state String has a long cycle. **Invariant closure, trace-fiber closure and complete quaternion closure are three different predicates.**

## P-H.4. Why the 600-cell chain complex has 119 gradients and 601 circulations

The 600-cell is a convex 4-dimensional polytope. Radial projection from an interior point maps its boundary homeomorphically to `S³`. Its boundary triangulation has 120 vertices, 720 edges, 1200 triangular faces and 600 tetrahedra. Define oriented simplicial chain groups `C_i≅Z^{f_i}` and the usual signed boundary of a simplex by deleting each vertex with alternating sign. Every codimension-two face occurs twice with opposite signs, so `∂1∂2=∂2∂3=0` as exact integer matrices.

**Rank proof over Q:** the boundary complex is connected, so `rank∂1=120−1=119`. A 3-sphere has `H1=H2=0` and `H3≅Z`. Consequently `ker∂1=im∂2`, whose dimension is `720−119=601`; thus `rank∂2=601`. Finally `ker∂3` is one-dimensional, so `rank∂3=600−1=599`. The Euler identity `120−720+1200−600=0` agrees with `χ(S³)=0`.

For cochains over Q or a characteristic-zero extension, the standard dot pairing gives the orthogonal Helmholtz decomposition

`C^1=im(∂1^T) ⊕ im(∂2)`

because `∂1∂2=0`, their dimensions are `119+601=720`, and their intersection is zero over a positive definite real embedding. Thus a 4-valued vertex-loop lookup **cannot** represent arbitrary 720-dimensional edge data. This is a type obstruction, not a competing force law.

## P-H.5. The exact 25-cell grid and a 16-dimensional native projector

Let `H_1,...,H_5` be the five native order-24 binary-tetrahedral subgroups. Their five left-coset partitions and five right-coset partitions intersect in 25 distinct inscribed 24-cell supports `C_(a,b)`. Each left partition intersects each right partition in exactly **one support**. From the native coset calculation, `|C_(a,b)∩C_(c,d)|` is 24 if the two supports coincide, 0 if their row or column coincides but the supports differ, and 6 otherwise.

Let `B` be the `25×120` membership matrix and `H=BB^T`. Write `R=I_5⊗J_5` for equal-row indicators, `C=J_5⊗I_5` for equal-column indicators and `J=J_25`. Entrywise incidence counting gives

`H=30I_25+6(J−R−C)`.

This formula is an **integer identity**, not an approximation. Decompose the 25-coordinate space into: the constant vector (dimension 1), zero-sum row modes (dimension 4), zero-sum column modes (dimension 4), and matrices with every row and column sum zero (dimension 16). On these subspaces, `H` acts by multiplication with `120,0,0,30`, respectively. Thus

`spec(H)=120^(1),30^(16),0^(8)`, `rankB=17`, and `H(H−30I)(H−120I)=0`.

Set `Q=B^TB` on the 120 vertices and `J120` the all-ones matrix. Since `B 1_120=24·1_25` and `B^T1_25=5·1_120`, the constant mode has `Q1=120·1`, while the 16-dimensional nonconstant image has eigenvalue 30. Therefore

`Q²=30Q+90J120` and `Π=(Q−J120)/30`

satisfies `Π²=Π`, `Π1=0` and `rankΠ=16`. **The expression uses denominator 30:** it is an exact rational/golden-field projector, not automatically an integer-only free RTL gate.

## P-H.6. Why the 24-cell readout projector is exactly Hailo's eigenvalue −3 channel

Let `A` be the 120×120 nearest-neighbor adjacency of the original 600-cell, valence 12. For any inscribed 24-cell membership vector `b`, we have the native incidence identity

`A b=3(1−b)`.

**Proof of the uniform three:** if two points lie in the same 2T coset, their relative group element lies in 2T, which has no order-10 elements, while nearest-neighbor 600-cell edges have relative order 10. Hence there are **no internal 600-cell edges** within the support. Exactly `24×12=288` edges leave it. The complement has 96 vertices and is a single orbit under the left/right action of the relevant 2T subgroup (because for `g∉H` the distinct conjugates meet in C6, so `|HgH|=24×24/6=96`). This action preserves nearest-neighbor adjacency and the support, so all 96 outside vertices have equal numbers of adjacent support vertices. Since there are 288 crossings, that number is `288/96=3`. ∎

For a column `b`, `(A+3I)b=3·1`. Summing over membership columns and using `B^T 1_25=5·1` gives the matrix identity

`AQ+3Q=15J120`.

On the 16-dimensional range of `Π`, `Q` acts as 30 and `J120` as zero, so `AΠ=−3Π`. Thus the native 24-cell readouts provide the **entire eigenvalue −3 sector**. If Hailo's C7 response is `(I−A/12)^{-1}` restricted to mean-zero inputs, its gain there is

`1/(1−(−3)/12)=4/5`.

Hence the sector's exact response to an arbitrary mean-zero source `f` is

`x_(-3)=(4/5)Π f=(2/75)(Q−J120)f=(2/75)Q f`.

The last simplification uses `J120 f=0`. This is an operator identity for this *sector only*. It does not show the whole 120-dimensional response can be reconstructed from just 25 readouts, and it is **not a routed FPGA optimization measurement**.

**Edge consequence.** With vertex graph Laplacian `L0=12I−A`, `L0b=15b−3·1`. For `w=∂1^T b`, the 1-form Hodge operator `L1=∂1^T∂1+∂2∂2^T` gives

`L1 w=∂1^T(∂1∂1^T)b=∂1^T L0 b=15w`, because `∂2^T∂1^T=0` and gradients kill constants. The 25 cuts span a 16-dimensional edge subspace because `rankB=17` and the only constant vector in its image is removed by `∂1^T`. Each 24-cell has 288 nonzero crossing-edge entries and 432 zero ones. This is a **fully derived subsystem-to-edge String channel**.

## P-H.7. The 28-stage edge Hodge polynomial: what constitutes a proof certificate

Let `L1` act on the 720 oriented edge registers of the *single* 600-cell. The previous verified construction found the monic degree-28 integer polynomial

```
p28(X)=(X−15)(X−14)(X−12)(X−9)(X−8)(X−7)(X−5)(X−4)
      × (X²−20X+80)(X²−18X+36)(X²−15X+55)(X²−14X+44)
      × (X²−11X+23)(X²−11X+27)(X²−10X+5)(X²−9X+9)
      × (X⁴−22X³+165X²−484X+464).
```

**Rigorous finite verification path (not mere interpolation):** construct the integer edge boundary matrices from the exact golden 600-cell; form `L1` by sparse integer multiplication; evaluate the product polynomial on an oriented basis edge `e0` **exactly over Z** using 28 sparse matrix-vector multiplications and integer additions; check the resulting 720-vector is the zero vector, not within a tolerance. Independently enumerate the 2I×2I isometry action on the undirected edges and verify that the orbit of `e0` is all 720 edges. The corresponding signed action on edge chains commutes with `L1` because simplicial boundary is natural under incidence-preserving permutations. Thus `p28(L1)e0=0` implies `p28(L1)e=0` for every edge basis vector, hence the **full matrix identity** `p28(L1)=0`. Minimality is separately certified by an order-28 scalar Krylov recurrence over two distinct primes: any integer polynomial of lower degree annihilating `L1` would reduce to an annihilator of that stream, contradicting its modular linear complexity 28. This certificate is implemented in `native_operator_toolbox_2026-11-11/verify_edge_hodge.py`; the exhaustive source, logs, factor coefficients and clock-independent edge table remain in the prior research release.

Because the constant coefficient `p28(0)=2295572540689612800000` is nonzero, writing `p28(X)=Σ_{j=0}^{28}c_jX^j` gives

`L1^-1=−(c_1 I+c_2 L1+...+c_28 L1^27)/c_0`.

This is an exact **rational polynomial inverse**, not an inverse over the ring of integer matrices, nor a claim that a physical inverse costs zero cycles. A String `s_n=L1^n v` obeys `p28(E)s=0`, but no arbitrary 720-edge source can be reconstructed from 28 scalar anchors. The temporal recurrence order and spatial input rank are different quantities.

## P-H.8. Two 600-cell copies glued at 24 points: explicit homotopy computation

Take the original 600-cell boundary `A≃S³` and its shadow boundary `B≃S³`. Identify their common 24 rational quaternion vertices `K={k0,...,k23}` and no other edge, face, or tetrahedron. In Model M use independent intrinsic nearest-neighbor edge graphs; in Model S transport the shadow's whole simplex set under golden Galois. These are different complexes, but **each is individually a 3-sphere** and the intersection consists of 24 discrete points.

**Topology proof.** Connect `k0` to every other `kj` by a selected path inside `A` and inside `B`. Both half-spaces are simply connected, so the only noncontractible generators arise from choosing one A-path and returning via its B-path, giving 23 free generators `ℓ_j`. There are no relations among them: any relation would reduce via filling disks within the simply connected halves to a relation in the graph with two vertices and 24 connecting links; that graph has a spanning tree of one link and 23 non-tree edges and hence fundamental group `F23`. The same graph-of-spaces argument preserves the independent 3-sphere top classes. It follows that

`π1(A∪_K B)≅F23`, `H0≅Z`, `H1≅Z^23`, `H2=0`, `H3≅Z²`.

**Explicit chain proof.** Choose paths `A_j:k0→kj`, `B_j:k0→kj` and form `ℓ_j=A_j−B_j` as an oriented 1-chain. Its boundary is zero. For each `1≤i≤23`, define the integer cochain `α_i` on an original edge `(u→v)` by `[v=ki]−[u=ki]` and set it to zero on all shadow edges. It vanishes on the boundaries of every original triangle by telescoping, and on shadow triangles identically. Then

`⟨α_i,ℓ_j⟩=δ_ij`.

Therefore the 23 classes are independent over **Z**, not just modulo a prime. Since the graph-of-spaces proof gives an upper bound 23, they form an integral basis. The exact combined simplex counts are `(216,1440,2400,1200)` with ranks `215,1202,1198` and Betti `(1,23,0,2)`; the Euler characteristic is `−24`, agreeing with `χ(S³)+χ(S³)−χ(K)=0+0−24`.

**Galois model boundary.** In Model S the shadow simplex is `σ` of an original simplex, so choosing `B_j=σ(A_j)` yields `σ(ℓ_j)=−ℓ_j` as a chain. On free-group generators, `σ` maps `ℓ_j→ℓ_j^-1`, but on an ordered word it applies this replacement **without reversing the order of the factors**. It is not the group anti-automorphism taking an arbitrary word to its inverse. Model M does not have that simple σ simplicial correspondence: original nearest-neighbor edges have dot product `φ/2`, but their σ-images have `ψ/2`, not the intrinsic shadow criterion `φ/2`.

## P-H.9. Complete flat-on-halves / nontrivial-on-interface construction

Fix arbitrary 23 group elements `h_1,...,h_23∈2I`. All original edges get identity transport. On the shadow half define a vertex frame `g_B` with `g_B(k0)=1`, `g_B(kj)=h_j^-1`, and `g_B(x)=1` at every shadow-only vertex. Define the ordered transport on shadow directed edge `(u→v)` by

`U_B(u→v)=g_B(v)g_B(u)^-1`.

For **any** closed path wholly within shadow, the product telescopes to identity. The same holds for original paths. But for `ℓ_j` (original from k0 to kj, shadow return from kj to k0), the return shadow transport is `g_B(k0)g_B(kj)^-1=h_j`, so `Hol(ℓ_j)=h_j`. Thus the complete 23-tuple is realized by a **flat-on-each-half** connection on the union. There is no contradiction with the pure-frame no-go: there is no single global `g` whose restriction is constant 1 on the original half and equals the chosen nonconstant `g_B` on the shared core unless all `h_j=1`.

Choose `h1=i`, `h2=j` inside the quaternion `Q8⊂2I`. Then `[h1,h2]=i j i^-1 j^-1=−1`, as `ij=k`, `ji=−k`, `i^-1=−i`, `j^-1=−j`. The result acts trivially on orientation vectors by conjugation but is a nontrivial sign in the double cover. The 23 chosen `h_j` are **connection input data**, not measured intrinsic holonomies of the bare vertex geometry.

Since the free group `F23` has no relations, an `A5=2I/{±1}` homomorphism is lifted by choosing either of the two central quaternion preimages for each generator; hence there are exactly `2^23` based lifts. Gauge-equivalent quotienting by simultaneous conjugation is a **different** count and must not be conflated with the based-lift count. These are binary central-lift choices; no prime-state sign trit is derived from them.

## P-H.10. Holonomy Strings as comparative information, not automatic physical degrees of freedom

Let each edge carry a time-indexed transport `U_e(t)∈2I` and let `H_j(t)` be the ordered product on a fixed based interface loop. Define the right-relative comparative String

`D_j(t)=H_j(t)^-1 H_j(t+1)`.

Then `H_j(t)=H_j(0)D_j(0)...D_j(t-1)` in exactly that order; proof is consecutive cancellation `H_j(t)D_j(t)=H_j(t+1)`. Storing only `2Re(H_j(t))` records one of nine scalar conjugacy classes and loses direction, quaternion axis, and potentially central lift information. An adjoint/SO(3) readout identifies `H` with `−H` even when the native spinor return distinguishes them.

**Flatness test:** the ordered transport around every original or shadow triangular face must equal 1 if one claims a flat connection on that half. Only then do the 23 free interface generators give the whole based holonomy representation without additional face curvature data. If a triangle transport is nontrivial, the local connection has curvature and the simple `F23` flat-representation classification does **not** model its full edge-wise information. New edge junctions or a different gluing graph also change the fundamental group and must force rederivation.

**Typed implementation contract:** the cache key must include the full original/shadow graph model, oriented edge/face or vertex type, group lift and action side, transport ordering, baseline seeds, residual String, normalization/scale rules, exact winding path, and whether a claim is a guaranteed annihilator or proved minimum. No live IAM clock, physical field or optimization follows without a measured input-to-connection map and routed hardware tests.

---

# String Holonomy, Part III — Fibonacci–Nielsen Interface Calculus, Flat Gauge Classification and Exact Recurrence Grammar

**Native mathematics research, 2026-11-11.** This is a complete standalone mathematical installment for Books I and II and Bridge I. It continues, but does not replace, the established Prime/Base/Comparative String framework, the exact Golden Arithmetic, the 600-cell simplicial boundary calculus, and the 23-interface-cycle proof. The objects called “connections” below are explicitly specified **mathematical group-valued transports**, not measured physical fields or the author’s as-yet-unidentified h30/1080 clock system.

**Primary verification:** `verify_nielsen_icosian.py`; **independent geometric/group cross-check:** `verify_interface_flatness_independent.py`; **independent pure-integer recurrence generator:** `verify_universal_string_annihilators.py`. Their scripts, source generators, outputs, logs and checksums are in this research package. No decimal φ approximations enter any proof witness.

## N-01. Native typed starting point

The original String Mathematics definitions are retained. A **Prime String** is a seed and recursively specified successor rule, not necessarily the number-theoretic primes. A **Base String** is obtained by applying a named operation to that parent. A **Comparative Substring** takes neighboring or several successive samples, including difference, sum, ratio where defined, product, and the explicitly *ordered* group comparisons below. A **split** retains separated channels such as sign and magnitude rather than discarding either. A Root/Terminator/Ghost claim always names its comparator: for the standard power base `n^k` under the ordinary difference `Δ`, `Δ^k(n^k)=k!` and `Δ^(k+1)(n^k)=0`. It does **not** apply to arbitrary Prime Strings or to group-word comparative descendants.

Start with `R=Z[φ]` and `φ²=φ+1`. The native pair `[a,b]=a+bφ` obeys `[a,b][c,d]=[ac+bd,ad+bc+bd]`, `φ[a,b]=[b,a+b]`, and the golden automorphism `σ[a,b]=[a+b,-b]`. The 120 unit golden quaternions of the 600-cell form the finite noncommutative group `G=2I`. Multiplication, conjugation, inversion, `-1` and σ are **different** typed operations. An element of `G` is a quaternion on the *original* carrier; `σ(q)` is in the shadow carrier `σ(G)`, which meets `G` in the shared 24-point core.

Let `A` and `B` each be the full boundary simplicial complex of a 600-cell, abstractly isomorphic to a 3-sphere. In the 216-vertex union `X=A∪_K B`, only the 24 common rational-coordinate vertices `K={k_0,...,k_23}` are identified. No additional cross-carrier edge is silently added. Two edge structures must be distinguished: **Model M**, where each half uses its intrinsic 600-cell nearest neighbors; and **Model S**, where the shadow edge complex is transported by σ from the original. They have different shadow edges. Results based only on the intersection being 24 points hold for either; statements that σ exchanges paths are stated only for Model S.

## N-02. The 23 generators are genuine interface loops (topology and integral certificate)

Choose paths `A_j:k_0→k_j` wholly within `A`, and `B_j:k_0→k_j` wholly within `B`, for `j=1,...,23`, and define based loops `ℓ_j=A_j(B_j)^{-1}`. Each half is simply connected. Collapsing the two simply connected vertex-spaces to two vertices with 24 parallel joining links preserves the fundamental-group calculation. A spanning tree contains one link; each of the remaining 23 links gives one independent free generator. Thus

`π_1(X,k_0) ≅ F_23 = ⟨ℓ_1,...,ℓ_23 | no relations⟩`.

For an independent **integral**, rather than merely mod-p, certificate, give an original oriented edge `u→v` the integer cochain `α_i(u→v)=[v=k_i]-[u=k_i]` and give all shadow edges zero. It is closed on original triangles by telescoping and closed on shadow triangles by zero. Its pairing with `ℓ_j` is `α_i(A_j)-α_i(B_j)=δ_ij`. Hence the 23 loops are independently detected over `Z`; the free-group argument shows there are no additional loop generators. The homology is `H_1(X;Z)=Z^23`. The prior exact witnesses include the 23 explicit routes and their identity 23×23 integral pairing matrix.

## N-03. Every 23-tuple is a complete **based** flat interface connection

For a finite group `G`, the free-group universal property gives a unique homomorphism

`ρ:F_23→G` with `ρ(ℓ_j)=h_j` for every chosen tuple `(h_1,...,h_23)∈G^23`.

There are exactly `|G|^23=120^23` such **based** representations. No relation among the interface generators constrains their labels. Conversely, the 23 labels recover the representation on every word by ordered multiplication: `ρ(ℓ_{i_1}^{e_1}...ℓ_{i_m}^{e_m})=h_{i_1}^{e_1}...h_{i_m}^{e_m}`, with no commutations inserted. This is a complete representation-reconstruction theorem, not a claim that 23 scalar values reconstruct the underlying 216 vertices or an unspecified physical field.

**Exact connection construction.** Put identity transports on every original directed edge. Choose a frame `g_B` on the shadow half with `g_B(k_0)=1`, `g_B(k_j)=h_j^{-1}`, and choose arbitrary values on shadow-only vertices. Define the shadow edge transport `U_B(u→v)=g_B(v)g_B(u)^{-1}`. A path wholly within either half has identity holonomy around every contractible closed loop because the products telescope. But the original path `A_j` has identity transport and the shadow return path `(B_j)^{-1}` transports by `g_B(k_0)g_B(k_j)^{-1}=h_j`. Thus the interface loop has holonomy `h_j`. Arbitrary choices of the 23 labels are all realized by connections flat on each entire half.

**No false pure-gauge inference.** There is no globally defined single frame on the *joined* complex that restricts to both different local frames when some `h_j≠1`; those are precisely the nontrivial gluing degrees. A connection given by one global `g(v)g(u)^{-1}` has identity holonomy on **every** closed path. Local flatness and global nontrivial interface holonomy are compatible because `K` is disconnected as an intersection.

**Finite test:** the second exact icosian program constructed the two 120-site graphs, checked their 720+720 edges, found all 23 interface loops, assigned 23 labels including noncommuting `i,j`, reconstructed every loop return, and checked all 1,200+1,200 triangular boundary loops have identity transport.

## N-04. The free-group Fibonacci–Nielsen theorem

On `F_23` define the endomorphism `T` by

`T(ℓ_1)=ℓ_2`, `T(ℓ_2)=ℓ_2ℓ_1`, and `T(ℓ_j)=ℓ_j` for `j≥3`.

It is an **automorphism**, because it has the explicit two-sided inverse

`T^{-1}(ℓ_1)=ℓ_1^{-1}ℓ_2`, `T^{-1}(ℓ_2)=ℓ_1`, and `T^{-1}(ℓ_j)=ℓ_j` for `j≥3`.

Indeed, applying `T` to `ℓ_1^{-1}ℓ_2` yields `ℓ_2^{-1}(ℓ_2ℓ_1)=ℓ_1`; applying it to `ℓ_1` yields `ℓ_2`. Applying the inverse to `ℓ_2ℓ_1` yields `ℓ_1(ℓ_1^{-1}ℓ_2)=ℓ_2`. No abelianization assumption was used. This is the Fibonacci **Nielsen transformation** of a free generating pair, extended to the remaining 21 generators by the identity.

Evaluating a based representation with `ρ(ℓ_1)=x`, `ρ(ℓ_2)=y` gives the exact coordinates

`(x,y) ↦ (y,yx)`, inverse `(u,v) ↦ (u^{-1}v,u)`.

The subgroup generated by the pair is invariant: `⟨y,yx⟩=⟨x,y⟩`, because `x=y^{-1}(yx)` and `y` is available. The subgroup generated by all 23 labels also stays unchanged. Thus this transformation preserves the native H12, H24, Q8 and full-2I sectors when they are present as generated subgroups; it does not make an arbitrary 24-cell **coset** into a subgroup.

**Critical interpretation:** `T` is a legal reordering/change of the free-group generating coordinates of a flat interface representation. A physical clock would require a separately specified operator that advances that representation. We have proved an operator available to the mathematics; we have **not** proved Hailo’s or the author's h30/1080 clock implements it.

## N-05. The formal Fibonacci String and its finite icosian evaluation

Define positive words `w_0=a`, `w_1=b`, `w_{n+2}=w_{n+1}w_n`. Their lengths satisfy `L_0=L_1=1`, `L_{n+2}=L_{n+1}+L_n`, so `L_n=F_{n+1}` by the Fibonacci initial conditions. This is an identity in the *free monoid* on `(a,b)`; every letter remains present because no inverse letters occur in these formal words. For a finite-group evaluation `a↦x,b↦y`, cancellations and group relations can identify many long words. No compression of arbitrary formal words is inferred from that finite evaluation.

For `x,y∈2I`, the 14,400 ordered pair states are permuted bijectively by `T`. Exhaustive exact enumeration yields 784 circuits, lengths `{1,3,4,6,8,12,14,16,20,24,42,48,50,60,150}`. The complete length multiplicities are recorded in `nielsen_results.json` and `nielsen_circuits_784.csv` and verified in two independent mathematical workflows. This is the **same existing Fibonacci-word census**, now proved to arise from a free-group automorphism acting on interface connection labels. It is not a separately invented clock census.

## N-06. Exact scalar trace top and commutator invariant, without assuming commutativity

Let `x,y∈2I`, let `tr(q)=q+\bar q=2Re(q)∈Z[φ]`, and define `A=tr(x)`, `B=tr(y)`, `C=tr(xy)`. For unit quaternion `y`, `y²−B y+1=0` by multiplying `y+y^{-1}=B` by `y`. Then

`tr(y²x)=tr((B y−1)x)=B tr(yx)−tr(x)=BC−A`, since the real quaternion trace is cyclic for products of two factors.

Therefore the Nielsen move induces the **division-free Golden-pair polynomial update**

`(A,B,C) ↦ (B,C,BC−A)`.

It is invertible on these triples: `(B,C,D)↦(BC−D,B,C)`. Set `J=A²+B²+C²−ABC`. Direct expansion gives `J(B,C,BC−A)=J(A,B,C)` using only commutative central Golden arithmetic.

For a derivation of what `J` measures, write `x=a+u`, `y=b+v` with imaginary vectors `u,v`. Unit norm gives `|u|²=1−a²`, `|v|²=1−b²`, and `C=2(ab−u·v)`. Quaternion multiplication gives `Re(xyx^{-1}y^{-1})=1−2(|u|²|v|²−(u·v)²)`. Substitute the three preceding expressions; after cancelling the fourth-order terms,

`2Re([x,y]) = A²+B²+C²−ABC−2 = J−2`.

Hence `J=2+tr([x,y])`. Equivalently, under Nielsen,

`[y,yx]=y[x,y]^{-1}y^{-1}`;

inversion and conjugation preserve real quaternion trace, proving `J` is invariant. Every one of the 14,400 ordered pairs passed both the Golden-pair polynomial identity and the commutator formula. **J is a scalar invariant, not a complete reconstruction of `(x,y)`.**

## N-07. A proof of the 296 gauge classes and the exact 261-trace boundary

A change of frame at the common basepoint acts simultaneously on every label: `(h_1,...,h_23)↦(g h_1 g^{-1},...,g h_23 g^{-1})`. Distinct tuples related in this way represent the same **unbased** flat connection. Therefore

`Hom(F_23,2I)/2I = (2I)^23 / (simultaneous conjugation)`.

For `r` generators, Burnside's counting lemma gives

`N_r = (1/120) Σ_{g∈2I}|C_{2I}(g)|^r`.

The nine **actual** icosian conjugacy classes have sizes `1,1,12,12,12,12,20,20,30`. Their corresponding centralizer sizes are `120,120,10,10,10,10,6,6,4`, as follows directly from orbit–stabilizer: centralizer size equals `120/class_size`. Grouping the 120 elements by centralizer yields the exact general formula

`N_r = [2·120^r+48·10^r+40·6^r+30·4^r]/120`.

At `r=1`, `N_1=9`, agreeing with the nine classes. At `r=2`, `N_2=296`. At `r=23`, the same expression counts all 23-generator unbased flat connection types. **This gauge quotient is distinct from the 120^23 based representations.** It follows entirely from group enumeration and Burnside, with no fitted or physical constants. The `r=2` result was also checked by independently enumerating all 296 simultaneous-conjugation orbits of actual quaternion pairs.

The trace top maps the 296 two-generator conjugacy orbits to only **261** trace triples. Exactly 226 triples label one conjugacy orbit and 35 triples label two different orbits. Thus **there is no inverse trace-only map** back to all flat two-generator connection types. An explicit pair of inequivalent same-trace quaternion configurations is recorded in `explicit_trace_ambiguity.json`, with full exact quaternion coefficients and orbit sizes. Its witnesses are checked under *every* one of the 120 simultaneous conjugations, not merely compared visually.

## N-08. Three different “shadow/inverse” operations: an exact order-of-operations test

**(i) Golden coefficient Galois** `σ(a+bφ)=a+b(1−φ)` is a ring automorphism and extends coordinatewise to quaternion multiplication: `σ(yx)=σ(y)σ(x)`. It takes elements of original `2I` into the shadow `σ(2I)` and commutes with the Nielsen word evaluation. It is **not** global negation and does not generally preserve the intrinsic nearest-neighbor edge graph.

**(ii) Quaternion inversion** is an anti-homomorphism `(yx)^{-1}=x^{-1}y^{-1}`; its effect on a word cannot be implemented by preserving multiplication order.

**(iii) In Model S only, geometric original/shadow interface exchange** swaps the chosen routes `A_j` and `B_j` and induces the free-group automorphism `S(ℓ_j)=ℓ_j^{-1}` on **each generator**. Importantly, `S(ℓ_iℓ_j)=ℓ_i^{-1}ℓ_j^{-1}`, whereas `(ℓ_iℓ_j)^{-1}=ℓ_j^{-1}ℓ_i^{-1}`. `S` is a homomorphism determined by free generator images, **not** group inversion of every evaluated word.

For a two-generator icosian representation, compare the two coordinate actions:

`S T(x,y)=(y^{-1},x^{-1}y^{-1})`,
`T S(x,y)=(y^{-1},y^{-1}x^{-1})`.

They agree iff `xy=yx`. Counting all 14,400 exact icosian pairs yields **1,080 commuting** and **13,320 noncommuting** cases. This is an explicit failure of naive exchange/Nielsen commutativity. In Model M the intrinsic shadow edges are not the image under σ of original edges, so a geometric swap is **not** automatically a simplicial automorphism of that model; do not apply the Model-S statement there without new incidence proof.

## N-09. All 23 central spinor lifts: an exact binary String module

The quotient map `2I→2I/{±1}≅A5` has two-element kernel `{1,−1}`. Since `F_23` has **no relations**, each choice of 23 `A5` holonomies lifts independently to exactly `2^23=8,388,608` **based** 2I representations. The set of lifts is a torsor under `Hom(F_23,{±1})≅(Z/2)^23`. This proof is constructive: choose either preimage of each generator, then extend the assignment to all free-group words; there are no relators on which a choice could fail.

Write relative lift signs for the first two generators as bits `(r,s)`. Under the Nielsen move, because `−1` is central, they evolve exactly by

`(r,s)↦(s,r+s mod 2)`.

The `(0,0)` pair is fixed, and `(1,0)→(0,1)→(1,1)→(1,0)` has period three. The other 21 bits are untouched. On the complete 23-bit sign-lift space this gives `2^21` fixed states and `2^21` **three-cycles** (each containing three sign states): `2^21+3·2^21=2^23`.

The pair's group commutator is unchanged if either input is multiplied by `−1`. For `i,j∈Q8⊂2I`, `[i,j]=−1`: this is a nontrivial spinor holonomy that acts trivially by adjoint conjugation. **These signs are relative to a chosen lift.** There is no canonical global multiplicative `2I→{±1}` “sign of the quaternion,” so this is not by itself a physical sign trit or charge grading.

## N-10. The *minimal universal* constant-coefficient String recurrences

Every finite permutation `T` on a set `X` induces an invertible **linear operator** `P` on the vector space of all scalar-valued functions on `X`: `(Pf)(x)=f(Tx)`. A cycle of length `L` gives a cyclic block with minimal polynomial `X^L−1`, because all `L` cyclic basis states occur before return. For disjoint cycles, the minimal polynomial is the least common multiple of these polynomials. This is a full proof, not a numerical eigenvalue fit.

The cyclotomic factorization `X^L−1=∏_{d|L}Φ_d(X)` gives an **integer-only polynomial generator**: the minimal polynomial is the product of exactly those `Φ_d` for which at least one cycle length is divisible by `d`. Integer polynomial multiplication and exact monic division construct the factors without evaluating a root or φ. The independent program verifies for **each** cycle length that the resulting coefficient polynomial reduces to zero modulo `X^L−1` and proves minimality by exhibiting a cycle requiring each factor.

For all 14,400 pair states: the least common return period is `8,400`, while the minimal universal polynomial `p_pair(E)` has **degree 252**. Its exact 252-stage integer coefficients and cyclotomic factor indices are in `universal_annihilators.json`.

For the 261 trace states: the least common return period is `420`, while the minimal universal polynomial `p_trace(E)` has **degree 54**. The trace permutation is a quotient of the full pair permutation, and `p_trace` divides `p_pair` exactly over the integers. Every scalar observable sampled along the associated finite-state trajectory obeys its respective universal recurrence.

**Reconstruction boundary:** minimal *universal temporal recurrence* degree is not spatial storage dimension, not the minimal recurrence for every particular String, and not an implementation cost. A 54-stage trace relation does not reconstruct 261 arbitrary initial scalar observables, much less 14,400 quaternion pairs. No association between the 8,400/420 return periods and the historically proposed 1,080-tick clock is established.

## N-11. An exact noncommutative defect/repair comparator

For any group-valued String `h_n`, define the **left ordered recurrence residual**

`d_n^L=h_{n+2}(h_{n+1}h_n)^{-1}`.

Then `h_{n+2}=d_n^L h_{n+1}h_n`, and the whole String is uniquely reconstructed from `h_0,h_1` and all ordered `d_n^L` by induction. The corresponding right residual is `d_n^R=(h_{n+1}h_n)^{-1}h_{n+2}` and satisfies `d_n^R=p_n^{-1}d_n^L p_n`, where `p_n=h_{n+1}h_n`. Unless the residual is central relative to `p_n`, the two residual registers are **not interchangeable**. An unrecorded residual cannot be reconstructed from just the clean recurrence and two anchors.

**Explicit Q8 failure of naive Fibonacci-exponent injection.** Let `h_0=i`, `h_1=j`, and at the first recurrence step insert a left residual `d_0=j`; use identity residuals thereafter. The clean sequence has `h_4^{clean}=j`, and the actual injected sequence also has `h_4^{inj}=j`, while multiplying the clean state by the naive `d_0^{F_3}=j²=−1` gives `−j`, not `j`. Every equality is exact in the quaternion multiplication table and checked by the source program. Thus a noncentral defect does **not** have a general scalar/Fibonacci-exponent Green function. Repair requires retaining the ordered injection grammar, not inferring independent additive contributions.

## N-12. What is and is not established

**Proved abstractly:** the rank-23 free group and its representation classification; Nielsen automorphism/inverse; subgroup preservation; the trace-top polynomial and Fricke identity; Burnside count of gauge classes; the central-lift torsor; the minimal-polynomial theorem for finite permutations; and ordered residual reconstruction. These are derived within named mathematical domains.

**Exhaustively verified for the native finite group:** all 120 quaternions, 14,400 pair moves, 784 word orbits, 296 gauge pair orbits, 261 scalar trace states and their 35 ambiguous fibers, 1,080/13,320 exchange cases; all 23 freely assigned loop transports with 2,400 flat triangle checks; complete 252- and 54-stage integer annihilators. The scripts directly implement separate constructions and include failing controls.

**Not established:** that the author's actual six orientations / four h30 arbiter loops / 1,080-tick clock furnish the Nielsen automorphism; that interface holonomies are physically induced rather than chosen connection labels; that an edge-density or curvature observable equals a trace top; that the finite-state recurrence reduces hardware storage; that any FPGA timing/power/LUT advantage is achieved. No original Golden Arithmetic, String Mathematics primary file, or deployed IAM RTL is overwritten by this chapter.

**Further exact proof targets:** identify real clock loop words in the `ℓ_j` basis; calculate the induced endomorphisms on `F_23` and test whether they are automorphisms; map native edge transport to the 23 interface labels without inserting fitted gates; test the clock-map action on the 23-bit sign-lift module; and produce an injection-aware RTL oracle with identical arithmetic/scale assumptions before making a hardware claim.
