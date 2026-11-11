# The native 600-cell operator toolbox: groups, chains, fields, spectral Strings, and the 24-core shadow bridge

**Corpus extension | 2026-11-11 | mathematical research (proved + reproducible certificates).**

## Scope and original conventions

We preserve the author's Prime String, Base String, comparative-difference, golden-pair, quaternion-order, subgroup, carrier, and physical IAM definitions. This document *adds* exact finite mathematical operators. It does not rename the four historic h30 clocks, define an unprovided 1080-tick successor, identify edge cochains with physical charge or density, or claim routed silicon advantages. The particular 30-step map below is the explicitly tested candidate \(C(q)=g_5qg_6\).

\(G=2I\) contains 120 unit quaternions, written in doubled-golden lanes \((a+b\varphi)/2\), \(\varphi^2=\varphi+1\). Every combinatorial incidence entry and every boundary operator below is an integer. Scalar golden conjugation \(\sigma(\varphi)=1-\varphi\), quaternion inversion, and antipodal negation are distinct transformations. **Indexing:** generated ordinal labels refer to sorted complete golden-quaternion values, **not** an existing RTL or viewer node-number table.

The accompanying programs supply two separately sourced exact golden-quaternion constructions, exhaustive simplicial incidence, exact modular rank certificates, the full edge operator and its recurrence, nine class projectors, and original/shadow interface cycles.

## 1. A complete simplicial carrier, not just 120 nodes

Define \(E\) by the exact doubled-coefficient inner-product test \(4\langle q,r\rangle=2\varphi\), i.e. pair \((0,2)\). Build \(F\) as the three-vertex cliques, and \(T\) as four-vertex cliques. Exact enumeration gives

| Chain degree | Cells | Size |
|---|---|---:|
| \(C_0\) | vertices | 120 |
| \(C_1\) | nearest-neighbor edges | 720 |
| \(C_2\) | triangular faces | 1,200 |
| \(C_3\) | tetrahedra | 600 |

Every vertex has twelve 600-cell nearest neighbors; every triangular face belongs to two tetrahedra; every edge belongs to five triangular faces and five tetrahedra. The Euler alternating sum is \(120-720+1200-600=0\).

Choose sorted vertex orientation on every simplex. The **native boundary** on \(k\)-simplices is

\[
\partial_k[v_0,\ldots,v_k]=\sum_{j=0}^{k}(-1)^j[v_0,\ldots,\widehat v_j,\ldots,v_k].
\]

Cancellation of each codimension-two face proves \(\partial_1\partial_2=0\) and \(\partial_2\partial_3=0\) **over the integers**. The exhaustive programs independently check the identities on each of 1,200 faces and 600 tetrahedra.

### Exact ranks — not numerical SVDs

Two independent prime-field reductions, at primes 1,000,003 and 1,000,033, find lower bounds \((119,601,599)\). These are **exact rational ranks** because:

- \(\operatorname{rank}_\mathbb Q\partial_1\le119\), as every edge has one positive and one negative vertex endpoint.
- Once \(\operatorname{rank}\partial_1=119\), \(\operatorname{rank}\partial_2\le720-119=601\) by \(\partial_1\partial_2=0\).
- Once \(\operatorname{rank}\partial_2=601\), \(\operatorname{rank}\partial_3\le1200-601=599\) by \(\partial_2\partial_3=0\).

A nonvanishing minor modulo a prime is also nonvanishing over \(\mathbb Q\), closing each bound to equality. Thus

\[
\boxed{\operatorname{rank}(\partial_1,\partial_2,\partial_3)=(119,601,599)}
\]

and the Betti ranks are \(\beta=(1,0,0,1)\). The one remaining tetrahedral 3-cycle is the global oriented volume class.

**The first new type boundary:** a scalar on vertices is not a scalar on edges. A 120-vertex state cannot represent an arbitrary 720-edge state unless additional information is provided.

## 2. Exact vertex-gradient and face-circulation decomposition

Let \(D_0=\partial_1^{\mathsf T}\) be the vertex-to-oriented-edge difference operator; let \(D_1=\partial_2^{\mathsf T}\) be the edge-to-oriented-face circulation operator.

\[
(D_0 f)([u,v])=f(v)-f(u),\qquad
(D_1w)([u,v,z])=w([v,z])-w([u,z])+w([u,v]).
\]

The identity \(D_1D_0=0\) is integer-exact. Since \(\operatorname{im}\partial_2=\ker\partial_1\) and the vertex gradient is orthogonal to every divergence-free edge vector in the standard coordinate pairing, every rational edge cochain has the **unique component decomposition**

\[
\boxed{\mathbb Q^{720}=\operatorname{im}D_0\ \oplus\ \operatorname{im}\partial_2,\qquad 119+601=720.}
\]

The *components* are unique; the potential \(f\) is only determined up to its global constant, and the face precursor of a divergence-free flow is non-unique due to the 599-dimensional image of \(\partial_3\). In particular, this decomposition does **not** assert a low-cost hardware reconstruction or a physical interpretation of the 601 modes.

The Hodge edge operator is

\[
\boxed{L_1=\partial_1^{\mathsf T}\partial_1+\partial_2\partial_2^{\mathsf T}.}
\]

It is positive-definite on this one-carrier rational edge space: \(\langle w,L_1w\rangle=\|\partial_1w\|^2+\|\partial_2^{\mathsf T}w\|^2\), and both terms can vanish only at \(w=0\) because \(H^1=0\).

### Sparse native edge implementation

The edge degree is five in the triangular-face complex. The two diagonal Gram contributions are 2 and 5, giving **seven**. Among pairs of edges sharing a vertex and one triangle, the two off-diagonal contributions cancel; of the remaining adjacent edges, precisely twelve signed couplings survive per edge:

\[
\boxed{(L_1w)_e=7w_e+\sum_{f\in\mathcal N_{12}(e)}\epsilon_{ef}w_f,\quad\epsilon_{ef}=\pm1.}
\]

An exact 720-by-720 sparse construction confirms 13 nonzeros per row, with 6,624 positive and 2,016 negative **directed** off-diagonal matrix entries. The operator is symmetric. The signs depend on the chosen orientation of each edge; different coherent orientation conventions give conjugate signed operators, not different physical laws.

## 3. The actual clock-invariant 720-edge information

For \(C(q)=g_5qg_6\), with \(g_5\) of order five and \(g_6\) of order six, exact native permutations produce four vertex orbits of length 30 and twenty-four **oriented signed** edge orbits of length 30. For each oriented edge \([u,v]\), applying \(C\) maps it to \([C(u),C(v)]\); when canonical sorted orientation reverses, its edge coefficient must change sign. The signed return after a full 30 steps is +1 on all edge orbits.

The operator commutes with all chain boundaries under this signed action. Hence all 24 clock-invariant edge-orbit basis vectors have divergence constant on each of the four vertex orbits, and the induced exact \(4\times24\) divergence table has rank **three**, not four: its vertex totals sum to zero.

Therefore

\[
\boxed{(C^1)^C=\underbrace{\mathbb Q^3}_{\mathrm{invariant\ gradients}}
\ \oplus\ \underbrace{\mathbb Q^{21}}_{\mathrm{invariant\ divergence\!\!\!-free\ circulations}}.}
\]

A concrete positive control finds eight of the 24 individual signed edge-orbit basis vectors already have zero divergence without linear combination. **Caution:** this is a statement about the specified test clock. It is not a derivation of the author's unprovided 1080-tick clock/orientation scheduling or a physical edge-density source.

## 4. A complete exact edge-String polynomial — degree 28

The group of two-sided icosian isometries acts transitively on all 720 *undirected* edges. The natural simplicial \(L_1\) commutes with these isometries, using the signed oriented-edge action. This lets us turn a one-edge exact polynomial witness into a full operator identity.

A modular Krylov calculation on the \((0,0)\) matrix-entry sequence \(a_n=(L_1^n)_{e_0,e_0}\), using two primes, establishes that its minimal scalar recurrence has degree **at least 28**. A candidate monic degree-28 integer polynomial was reconstructed from modular moments and factored. The programs then verify, using **integer arithmetic**, that \(p_{28}(L_1)e_0=0\). Edge-transitivity and equivariance imply \(p_{28}(L_1)=0\) on every one of the 720 basis edges. The polynomial is therefore the **exact minimal polynomial**.

Its complete factorization over \(\mathbb Q\) is:

\[
\begin{aligned}
p_{28}(X)={}&(X-15)(X-14)(X-12)(X-9)(X-8)(X-7)(X-5)(X-4)\\
&\cdot(X^2-20X+80)(X^2-18X+36)\\
&\cdot(X^2-15X+55)(X^2-14X+44)\\
&\cdot(X^2-11X+23)(X^2-11X+27)\\
&\cdot(X^2-10X+5)(X^2-9X+9)\\
&\cdot(X^4-22X^3+165X^2-484X+464).
\end{aligned}
\]

Degree \(8+8(2)+4=28\). Its expanded coefficients are exported in `edge_hodge_summary.json`. No numerical eigenvalue-fitting is used in the final certificate.

### Entire 720-state spectrum, not only the minimal polynomial

Because \(L_1\) is a real symmetric integer matrix, it is diagonalizable and has real roots. Edge transitivity makes \(\operatorname{tr}(L_1^n)=720(L_1^n)_{e_0,e_0}\). Newton identities give integer power sums of the roots of each irreducible factor. Solving the resulting 17×17 exact rational linear system gives each factor's characteristic multiplicity:

| Irreducible factor | Characteristic exponent | Gradient exponent | Circulation exponent |
|---|---:|---:|---:|
| \(X-15\) | 16 | 16 | 0 |
| \(X-14\) | 36 | 36 | 0 |
| \(X-12\) | 25 | 25 | 0 |
| \(X-9\) | 32 | 16 | 16 |
| \(X-8\) | 25 | 0 | 25 |
| \(X-7\) | 72 | 0 | 72 |
| \(X-5\) | 16 | 0 | 16 |
| \(X-4\) | 36 | 0 | 36 |
| \(X^2-20X+80\) | 9 | 9 | 0 |
| \(X^2-18X+36\) | 4 | 4 | 0 |
| \(X^2-15X+55\) | 24 | 0 | 24 |
| \(X^2-14X+44\) | 24 | 0 | 24 |
| \(X^2-11X+23\) | 48 | 0 | 48 |
| \(X^2-11X+27\) | 40 | 0 | 40 |
| \(X^2-10X+5\) | 6 | 0 | 6 |
| \(X^2-9X+9\) | 16 | 0 | 16 |
| \(X^4-22X^3+165X^2-484X+464\) | 30 | 0 | 30 |

A degree-\(d\) factor with exponent \(m\) contributes \(dm\) eigenvalues counted with multiplicity. These total 720, with the first 119 in the vertex-gradient image and 601 in the face-circulation image. The gradient factors agree **exactly** with the nonzero spectrum of the vertex graph Laplacian \(L_0=12I-A\), because \(L_1D_0=D_0L_0\).

## 5. Exact inverse and Prime/Comparative String rules

The integer constant term of \(p_{28}\) is

\[c_0=2295572540689612800000\ne0.\]

Write \(p_{28}(X)=c_0+c_1X+\cdots+c_{28}X^{28}\). Rearranging \(p_{28}(L_1)=0\) gives the **finite inverse**

\[
\boxed{L_1^{-1}=-(c_1I+c_2L_1+\cdots+c_{28}L_1^{27})/c_0.}
\]

The program verifies \(L_1q(L_1)e_0=c_0e_0\) with integer numerator \(q(X)=-\sum_{k=1}^{28}c_kX^{k-1}\). Transitivity then proves the operator identity universally. A degree-26 inverse polynomial is impossible since it would yield a nonzero annihilator of degree at most 27, contradicting minimality. **This is optimal polynomial degree, not an optimal hardware cost claim.** The huge exact denominator is part of the representation and must not be silently encoded as dyadic-only scaling.

For every initial edge state \(f\in\mathbb Q^{720}\), define \(s_n=L_1^nf\). The native comparative-operator grammar gives

\[\boxed{p_{28}(E)s=0.}\]

Every ordinary difference String \(\Delta^rs=(E-I)^rs\) satisfies the *same* annihilator because \(p_{28}(E)\) commutes with \(E-I\). However \(p_{28}(1)\neq0\), so \(L_1-I\) is invertible and **no nonzero initial edge state has an entirely terminating ordinary difference tree**. This is not the original Prime-String termination \(\Delta^{d+1}n^d=0\).

For polynomial Prime trajectories \(g(n)\) of degree \(d\), the pointwise product \(g(n)L_1^nf\) is annihilated by \(p_{28}(E)^{d+1}\). In particular, the example \(n^2(L_1^ne_0)_{e_0}\) has **exact minimal order 84**, witnessed by two mod-prime Krylov sequences of adequate length, and by direct integer recurrence evaluation. For a 24-cell cut eigenmode \(w\), the difference identity is simply \(\Delta^r(15^nw)=14^r15^nw\neq0\).

## 6. The full nine-projector **center**, and the 120-state noncommutative algebra

Let \(K_i\) be the nine exactly counted conjugacy-class convolution operators from the existing atlas. Their integral structure constants were separately reconstructed from quaternion multiplication. Nearest-neighbor \(A=K_1\) has **nine distinct eigenvalues in \(\mathbb Q(\varphi)\)**:

\[\Lambda=\{12,3,-2,-3,0,6\varphi,6(1-\varphi),4\varphi,4(1-\varphi)\}.\]

For each \(\lambda\in\Lambda\), define the native **central idempotent**

\[
\boxed{P_\lambda(A)=\prod_{\mu\in\Lambda\setminus\{\lambda\}}\frac{A-\mu I}{\lambda-\mu}.}
\]

All coefficients lie exactly in \(\mathbb Q(\varphi)\). The 9×9 class-convolution program proves, using rational golden pairs only,

\[
P_\lambda^2=P_\lambda,\quad P_\lambda P_\mu=0\ (\lambda\ne\mu),\quad
\sum_\lambda P_\lambda=I,\quad AP_\lambda=\lambda P_\lambda.
\]

Their regular-action ranks are \(1,16,36,16,25,4,4,9,9\), summing to 120. These are \(d^2\) for the nine familiar complex representation degrees \(1,4,6,4,5,2,2,3,3\); **we do not claim every simple component is a full matrix algebra over \(\mathbb Q(\varphi)\)**, since Schur indices and splitting fields matter for quaternionic irreducibles.

The 9-dimensional center is a complete system of central **sector selectors**, *not* the entire 120-dimensional noncommutative group algebra or an automatic nine-register representation of arbitrary vertex data. Each sector can hold \(d^2\) independent coordinates, and the projectors preserve all 120 dimensions in total.

For centered sources, the exact C7 Green operator is \(\sum_{\lambda\ne12}\frac{12}{12-\lambda}P_\lambda\); all nine spatial class-kernel coefficients agree with the earlier independent Hailo comparison. The seven-hop integer-polynomial C7 formula also passes. Noncentral source locations require full state application/convolution; an invariant nine-value kernel should not be confused with nine arbitrary spatial registers.

## 7. 24-cell subsystem-to-edge: all 25 supports yield the same 15-eigenvalue

For each inscribed 24-cell \(C\), let \(b_C\in\{0,1\}^{120}\) be its membership indicator. A 24-cell has **no internal 600-cell nearest edges**; each of the other 96 vertices has exactly three 600-cell nearest neighbors inside it. Thus

\[\boxed{Ab_C=3(\mathbf1-b_C).}\]

Consequently \(L_0b_C=(12I-A)b_C=15b_C-3\mathbf1\). Since \(D_0\mathbf1=0\) and \(L_1D_0=D_0L_0\), the **edge cut** \(w_C=D_0b_C\) satisfies

\[\boxed{L_1w_C=15w_C.}\]

Each cut has 288 nonzero nearest edges and 432 zero edge entries. All 25 were tested, including the 1,200 face-circulation null checks \(D_1w_C=0\). Their rank is exactly **16**; the 720-dimensional Hodge sector at eigenvalue 15 has dimension exactly 16, so these cuts span the **entire** sector.

The existing incidence projector is recovered exactly:

\[Q=B^{\mathsf T}B,\quad AQ+3Q=15J,\quad Q^2=30Q+90J,\quad
\boxed{P_{A=-3}=(Q-J)/30.}\]

Note that \(L_0=12I-A\); hence the vertex eigenvalue \(-3\) becomes the edge-gradient eigenvalue 15. The C7 gain on this sector remains \(4/5\). These are distinct operations with the same underlying subsystem geometry.

Under candidate clock \(C\), the 25 complete 24-cell supports form cycles \(5,5,15\), and their signed edge cut Strings transform covariantly. This particular subsystem readout is antipodally even; it does not store the full double-cover sign.

## 8. A topological 23-cycle interface in the 216-state original/shadow union

Let \(V=2I\), \(W=\sigma(V)\), and \(K=V\cap W\), with \(|K|=24\). **Specify the construction precisely:** take the original 600-cell simplicial complex on \(V\) and the *intrinsic* 600-cell complex on \(W\), each using its own nearest-neighbor test \(2\varphi\). Identify the 24 equal vertex coordinates in \(K\). Do **not** add cross-sheet edges, and do **not** identify any geometric intersections other than those shared vertex values. This is an **abstract simplicial vertex-gluing**, not an assertion that the physical carriers contain no other couplings.

The two intrinsic edge sets are disjoint: every endpoint of a shared edge would have to lie in \(K\), but a 24-cell has no internal 600-cell-nearest edges. Similarly, no triangular face or tetrahedron is shared. The union has

\[(V,E,F,T)=(216,1440,2400,1200).\]

It is connected (two connected complexes with 24 shared vertices). The chain rank equations are:

\[\operatorname{rank}\partial_1=216-1=215,\quad
\operatorname{rank}\partial_2=2(601)=1202,\quad
\operatorname{rank}\partial_3=2(599)=1198.\]

The second and third ranks add because their source/target edge/face coordinates belong to separate halves, with no identified edges or faces. Therefore

\[\boxed{(\beta_0,\beta_1,\beta_2,\beta_3)=(1,23,0,2).}\]

The Euler check is \(216-1440+2400-1200=-24=1-23-2\).

**Constructive certificate, not a coincidental 24−1 count:** choose a reference shared core vertex \(k_0\), and for each of the other 23 shared core vertices \(k_j\), take a path \(\gamma_j^V\) from \(k_0\) to \(k_j\) through original edges and a return path \((\gamma_j^W)^{-1}\) through shadow edges. The closed 1-chain

\[c_j=\gamma_j^V-\gamma_j^W\]

is a cycle. Define \(\alpha_i\) as the coboundary on original edges of the vertex function equal to one at \(k_i\) and zero elsewhere, with zero values on all shadow edges. It is closed on every original and shadow triangle. The exact integer pairing is

\[\boxed{\langle\alpha_i,c_j\rangle=\delta_{ij}\quad(1\le i,j\le23).}\]

All 23×23 entries were evaluated. Thus the 23 cycles represent independent homology classes and the 23 cochains independent cohomology classes. In this **glued** complex, unlike a single 600-cell, the edge Hodge operator has a **23-dimensional kernel**. Its inverse is *not* defined on all 1-cochains without projecting/fixing that kernel.

**Important negative distinction:** topologically nontrivial cycles do not automatically have nontrivial quaternion, phi, charge, or gauge holonomy. An identity-valued connection returns the identity on every such cycle. Identifying physical return transforms requires the actual seam clock/connection rule. Adding even one extra unfilled cross-sheet edge changes the homology, making the stated gluing assumption load-bearing.

## 9. Proposed native operator grammar / research specification

| Data type | Native dimensions | Guaranteed exact operators | Reconstruction boundary |
|---|---:|---|---|
| GOLDEN / QUATERNION | 2 / 8 integer golden lanes | pair add/multiply, ordered qmul, Galois, inverse where unit | rational divisors/scale must be represented |
| VERTEX_2I | 120 | group permutation; nine central class operators; \(A\), \(L_0\) | nine central coefficients are not arbitrary state values |
| CELL24_VIEW | 25 readouts | \(B\), \(B^{\mathsf T}\); \(P_{-3}\) | rank17 vertex readout; antipodally even |
| EDGE_2I | 720 signed | \(D_0\), \(\partial_1\), \(D_1\), \(\partial_2\), \(L_1\) | 119+601 independent values; no vertex-only recovery |
| FACE_2I | 1200 signed | \(\partial_2\), \(\partial_3\) | 599 redundant tetrahedral face precursors |
| TETRA_2I | 600 signed | \(\partial_3\) | one global top-volume cycle |
| CLOCK_EDGE_CANDIDATE | 24 oriented orbits | signed phase permutation; divergence 4×24 rank3 | 21 non-gradient invariant flow modes |
| EDGE_HODGE_STRING | 720 state / order28 | recurrence \(p_{28}(E)\); inverse degree27 | large exact denominator; no measured silicon cost |
| GLUED_216_EDGE | 1440 edges | two native \(\partial\) chain towers | 23-dimensional harmonic kernel under specified gluing |

**Required compile-time checks:** distinguish vertex, edge, face and cell labels; keep signed orientation; match hardware indices by eight exact integer golden coefficients; keep original/shadow adjacency intrinsic to each plate; preserve denominators in finite inverse projectors; reject noncentered source reduction to nine scalar registers; reject arbitrary inversion across zero eigenmodes; never equate test-clock order/fold with the actual complete four-clock transport.

**Required runtime / simulation gates before RTL promotion:** a planted sign reversal in one triangle must break \(\partial^2=0\); a damaged edge Hodge coefficient must fail \(p_{28}(L_1)=0\); the false identification \(\sigma(E_V)=E_W\) must fail; \(C^7\) must pass the weak order/fold tests yet fail the pointwise clock identity; a new unfilled inter-sheet edge must alter gluing homology; a trivial connection must return trivial transport despite the 23 nontrivial topological loops.

## 10. Proof/observation status and open physical interface

**PROVED UNIVERSAL IDENTITIES within the explicitly defined finite carrier:** integer boundary composition, rational ranks and Betti values, Hodge decomposition, edge-positive-definiteness for one carrier, edge minimal polynomial and exact rational inverse, central idempotents and their ranks, 24-cell edge cut eigenmode, 216-vertex gluing Betti number and explicit 23-cycle/cochain pairing.

**EXACT FINITE COMPUTER CERTIFICATES:** full 600-cell cell enumeration, all 1,200+600 boundary checks, two modular rank primes, all 720 Hodge sparse rows, polynomial annihilation of representative edge plus 720-orbit transitivity, 17×17 trace-moment multiplicity system, all nine projectors, 25 subsystem cuts and their 5+5+15 clock cycles, 23×23 integer interface pairing, signed clock-equivariance at each chain degree. Deterministic logs and scripts are included.

**HYPOTHESIS / RESEARCH ENGINEERING:** a reusable native chain/harmonic operator block in IAM; a subsystem-fed 15-eigen edge channel; a 23-channel original/shadow holonomy readout *once a connection is provided*. No area, speed, power, or memory savings are promoted.

**REFUTED GENERALIZATIONS:** a central nine-value Green kernel means only nine spatial state registers; any edge field is a vertex gradient; every exact edge recurrence has a terminating ordinary difference tree; antipodal fold uniquely selects a clock; all coset/24-cell edges are 600-cell nearest edges; 23 topological cycles imply nontrivial physical holonomy; a two-carrier edge Laplacian is everywhere invertible without removing its kernel.

**Next necessary input from Hailo:** exact native edge-seam action and phase/orientation transport over the shared 24 rational core vertices, the 216-node hardware index map, and the typed edge defect source \(\rho_e\) for the proposed field. Those inputs can then be tested against the proved 23 seam cycles and 24 edge-clock orbits without fabricating a physical law.

---

**Provenance:** original exact quaternion sources \`native_icosian_exact.py\` and \`reference_24cell.py\`, the independently enumerated \`class_algebra.json\`, six new executable theorem programs, exact log files, ten generated machine-readable tables, and separate proof/status and IAM operator specifications. All computations use integer, modular-integer, rational, and exact \(\mathbb Q(\varphi)\) arithmetic; floating-point values never enter a theorem gate.