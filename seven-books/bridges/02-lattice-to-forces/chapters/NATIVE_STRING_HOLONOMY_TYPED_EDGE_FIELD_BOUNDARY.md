# Book III / Bridge II — Exact String and holonomy prerequisites for a typed native edge field

**2026-11-11.** **Mathematical interface only.** This standalone note explains which new exact String tools can be used by a future physical field derivation without attributing a physical law or value to them. The user's three-field model remains the authoritative source for the definitions and interpretation of its actual `curv_e`, `G_nat`, and `rho_hat_e` fields; none is silently imported from Standard Model analogies.

## 1. Which values live where?

A scalar **vertex** String has 120 entries per 600-cell. A signed **edge** String has 720 entries. A triangular **face** String has 1200 entries and an oriented tetrahedral String 600 entries. Their canonical integer boundary operators satisfy `∂1∂2=∂2∂3=0`. The full edge space decomposes into 119 vertex-gradient and 601 divergence-free circulation dimensions; this is a mathematical decomposition of a particular 600-cell chain complex, not a decomposition of physical charge or stress-energy.

There are also 25 native 24-cell incidence readouts per original carrier and 49 overlapping readouts in the 216 original/shadow support; the latter rank only 33 on 216 vertex inputs. It is invalid to reconstruct an arbitrary edge field from these aggregated vertex values unless another physical constraint is proved. This is why a per-vertex/class lookup cannot by itself answer a per-edge `rho_hat_e` question.

## 2. Mathematical edge evolution is not field dynamics

Define `L1=∂1^T∂1+∂2∂2^T` on the chosen 720-edge basis. The exact degree-28 integer annihilator `p28(L1)=0` gives a lawful **String evolution under the *chosen* update** `s_(n+1)=L1 s_n`. No assertion has been proved that the user's physical field evolves by this update; doing so would require identifying the field and the time/transport rule independently from the source corpus.

A 24-cell vertex indicator `b` obeys `Ab=3(1-b)`. The edge cut `∂1^T b` obeys `L1(∂1^T b)=15(∂1^T b)`. The 25 such vectors span a 16-dimensional eigen-15 sector. This is a complete mathematical subsystem-to-edge comparison. Only a **separately derived** field equation can decide whether this sector contributes to physical development or density.

## 3. The 24-core interface changes topology, not automatically physics

The exact abstract gluing of two simply connected 600-cell boundaries at 24 *isolated* common vertices, adding no other cross-carrier edges, has `π1=F23`, `H1=Z23`, `H3=Z²`. Twenty-three closed interface cycles have integer-dual cocycles. An explicitly chosen unit-quaternion connection can be flat on both 600-cell halves and nontrivial around an interface cycle, e.g. the commutator of holonomies `i,j` equals the central element `−1`.

This **proves mathematical possibility**, not inevitability. The number 23 is the rank of abstract topological loop classes, not a count of physical force carriers, gauge fields, independent particle types, silicon memory units or independently measured analog signs. The chosen edge transport must be compared with the actual IAM wiring, and scalar physical field extraction remains an additional hypothesis requiring a test.

## 4. Galois/shadow must carry an edge-model tag

The intrinsic nearest shadow edge graph uses dot `φ/2`; the algebraically σ-transferred original edge graph uses dot `ψ/2`. These are disjoint edge sets. Golden Galois preserves multiplication but **does not** identify the two native nearest-edge graphs. Any curvature definition based on `edge` must choose exactly one graph and specify how the other is compared. An untyped σ-step followed by a metric-neighbor curvature calculation is not a valid proof of an equality of fields.

## 5. Necessary proof gates before a physics promotion

1. Supply the actual physical field's **edge/vertex type**, state dependence, units and precise per-edge definition from the original field-equations corpus.
2. Supply the actual IAM clock/transport map rather than an `aqb` permutation with similar cycle length.
3. Show mathematically how that physical map acts on the selected chain, 24-cell and interface-loop spaces; test arbitrary injected source data, not only a uniform vacuum.
4. Prove gauge covariance and orientation/sign return in both 2I and its A5 quotient, with exact path order and model M versus model S chosen.
5. Test the claimed closed law against an **independent external target**, not a formula re-using the same source values; report counterexamples and failures.
6. Only then provide matched routed FPGA implementation measurements. A 0-DSP result or small symbolic coefficient set alone is not a physical or cost proof.

**Status:** chain ranks and algebra, 23 interface cycles, local transport identities and negative controls are **mathematically proved/verified** in the linked full mathematical chapters. Their identification with the user's specific `curv_e`, `rho_hat_e`, observed orbital acceleration, charge or force is **OPEN**. The historical field-equations text is not rewritten by this note.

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
