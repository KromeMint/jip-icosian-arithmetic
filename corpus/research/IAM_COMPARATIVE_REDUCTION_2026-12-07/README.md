# IAM comparative reduction: explicit resolutions and semistable models in positive and mixed characteristic

**Prime Framework / Icosahedral Architecture Manifold research — Aaron Stewart (KromeMint), with AI-assisted derivation and verification (Jip).**  
**Research preprint, 2026-12-07.** The mathematical results below are independently derived from the stated identities and standard algebraic-geometric foundations; no proof from the newly announced anonymous formalization is assumed. This paper does not claim priority for the classical Fricke cubic, toric resolution, Hasse derivatives, or the unrestricted conjecture. It claims the explicit, checkable native derivations as stated. Repository licensing and historical files are unchanged.

## Abstract

Starting with the ordered word comparator on the 120 unit icosians, we derive its invariant integral trace cubic and classify all its geometric singularities. We construct explicit point blowups resolving each fiber in every characteristic. A single line-ideal blowup, followed by an invertible comparative coordinate change, transforms a family of these trace cubics into a split four-factor product. One-factor descent then gives simultaneous good reduction over complete discrete valuation rings with smooth generic fiber, including residue characteristic two, after a finite base extension. The construction extends to split products of smooth hypersurface factors. A separate cumulative String subdivision gives a semistable modification of every unweighted monomial family in arbitrary dimension over any discrete valuation ring. Integral determinant descent gives a resolution for rational toric fans. Higher coefficient-retaining comparison and a valuation-defect example identify what must still be proved to extend these constructions to arbitrary singularities.

**Scope.** The theorems in this preprint have explicit hypotheses; the general positive/mixed-characteristic resolution and semistable reduction problem for arbitrary schemes is NOT proved here. The 600-cell is a finite state space, not by itself a universal parametrization of schemes or valuations. All results concerning an algebraic extension of the trace registers are marked as such.

## 1. Native source, notation and carrier boundary

The historical mathematical input is [String Holonomy, SH-05](https://github.com/KromeMint/jip-icosian-arithmetic/blob/rebuild/clean-foundations-2026-11-16/seven-books/books/01-mathematics/chapters/STRING_HOLONOMY_FOUNDATIONS_AND_23_INTERFACE_CHANNELS.md), recovered on the clean branch (Git blob 82128939caf2ef02d58cab01764636458ce905f7), dated 2026-11-11 in its source. The companion [Golden Arithmetic and String Processes](https://github.com/KromeMint/jip-icosian-arithmetic/blob/rebuild/clean-foundations-2026-11-16/seven-books/books/01-mathematics/chapters/PART_A_GOLDEN_STRING_GENERAL_MATHEMATICS.md) defines the exact golden register and cumulative/difference comparisons. The present paper is a new research extension, not a modification of the original files.

Write $G=2I$, the 120 unit icosians, with ordinary Hamilton quaternion multiplication. Our integral scalar ring is $\mathbb Z[\phi]$, $\phi^2=\phi+1$. An integer pair $(a,b)$ denotes $a+b\phi$ and addition is componentwise. Multiplication is

$$
(a,b)(c,d)=(ac+bd,ad+bc+bd).
$$

The ordered word step $T(x,y)=(y,yx)$ has inverse $T^{-1}(u,v)=(u^{-1}v,u)$. Write $A=2\operatorname{Re}x$, $B=2\operatorname{Re}y$, $C=2\operatorname{Re}(xy)$. Since $y^2-By+1=0$ for a unit quaternion and the real part is cyclic for products,

$$
2\operatorname{Re}(y^2x)=B\,2\operatorname{Re}(yx)-2\operatorname{Re}x=BC-A.
$$

The induced comparator is

$$
\tau(A,B,C)=(B,C,BC-A),\qquad \tau^{-1}(U,V,W)=(UV-W,U,V).
$$

**Theorem IAM-R1 (integral conserved trace).** For every commutative coefficient ring,

$$
J(A,B,C)=A^2+B^2+C^2-ABC,\qquad J\circ\tau=J.
$$

Proof:

$$
J(B,C,BC-A)=B^2+C^2+(BC-A)^2-BC(BC-A)=J(A,B,C).
$$

No division occurs. Thus the polynomial action and invariant extend to all characteristics, although the actual quaternion representation has dyadic coefficients and cannot simply be reduced modulo 2. The extended trace family $X_\lambda=V(J-\lambda)$ includes points not arising from pairs of vertices of $G$. The invariant is the classical Fricke–Markoff trace polynomial, cf. [Goldman, Modular Group Action on Real SL(2)-characters of a One-Holed Torus](https://arxiv.org/abs/math/0305096). Its carrier derivation is independent of that identification.

The supplied verifier reconstructs all 120 vertices in exact doubled golden lanes, checks all 14,400 ordered pairs and the word step, and recovers 261 distinct trace triples. The following is the exact invariant census of these pairs (not a census of all points of the algebraic surface).

| Golden invariant $J$ | Number of ordered pairs |
|---|---:|
| 0 | 120 |
| 1 | 720 |
| $1+\phi$ | 720 |
| $2-\phi$ | 720 |
| 2 | 1,920 |
| $2+\phi$ | 2,400 |
| $3-\phi$ | 2,400 |
| 3 | 4,320 |
| 4 | 1,080 |
| Total | 14,400 |

## 2. Resolution of the entire native trace family over fields

**Theorem IAM-R2.** For an algebraically closed field $k$ of arbitrary characteristic and $\lambda\in k$, the affine surface

$$
X_\lambda=\operatorname{Spec} k[A,B,C]/(J-\lambda)
$$

admits a proper birational resolution through at most two successive stages of blowups of reduced finite sets of points. The same holds for its projective cubic closure.

First the affine polynomial is irreducible: it is monic quadratic in $C$. If it split over $k[A,B]$, the polynomial roots $g,h$ would satisfy $g+h=AB$, $gh=A^2+B^2-\lambda$. Their degrees in $B$ must both be one (degrees 0 and 2 would contradict the degree-one sum). Their leading coefficients in $B$ multiply to one in $k[A]$, so both are nonzero constants. But their sum would have coefficient $A$, a contradiction. Gauss's lemma handles a factorization over the fraction field. This establishes geometric integrality.

The geometric critical locus is given by

$$
2A=BC,\quad 2B=AC,\quad 2C=AB,\quad J=\lambda.
$$

**Odd characteristic (also characteristic zero):** if any coordinate is zero all are zero, giving $\lambda=0$. Otherwise $2A^2=2B^2=2C^2=ABC$; substitution yields $A^2=B^2=C^2=4$ and $ABC=8$. The four sign choices with positive sign product give $\lambda=4$. The Hessian is

$$
H=\begin{pmatrix}2&-C&-B\\-C&2&-A\\-B&-A&2\end{pmatrix}.
$$

Its determinant equals 8 at the origin and -32 at each of the four points. In every characteristic other than 2, the quadratic tangent cones are smooth projective conics. The blowup at each point resolves the double point: substituting the usual affine blowup coordinates divides out the exceptional factor of order two, and the strict transform on the exceptional divisor has equation the corresponding affine chart of the quadratic tangent conic. A nonzero derivative along that chart gives smoothness there; off the exceptional divisor the blowup is an isomorphism.

**Characteristic 2:** the derivative equations are $AB=AC=BC=0$. For $\lambda\ne0$, there are precisely three points, one on each axis, with nonzero coordinate $r$ satisfying $r^2=\lambda$. At $(r,0,0)$ the quadratic tangent form in translated coordinates is $x^2+y^2+z^2+ryz$. Its projective conic is smooth: the vanishing derivatives require $y=z=0$, then the equation requires $x=0$. Thus one blowup stage resolves them.

For $\lambda=0$ the equation is $(A+B+C)^2+ABC=0$. Blow up the origin and in the chart $A=x,B=xu,C=xv$ divide by $x^2$ to obtain

$$
1+u^2+v^2-xuv=0.
$$

The derivatives are $-uv,-xv,-xu$; the singular points in this chart have $x=0$ and $(u,v)=(0,1)$ or $(1,0)$. Across the three charts the singular directions are exactly $[1:1:0],[1:0:1],[0:1:1]$. At $(x,u,v)=(0,0,1)$ put $v=1+w$. The equation becomes

$$
u^2+w^2-xu-xuw=0.
$$

The quadratic tangent conic $u^2+w^2-xu=0$ is smooth even in characteristic 2: the derivatives force $u=x=0$, then the equation forces $w=0$. The two remaining points are identical under coordinate permutation. Blowing up all three completes the resolution. The blowups are proper and are isomorphisms off their centers, so the composite is proper birational. The origin is also the classical characteristic-two $D_4$ rational double point, with exact normal form $z^2+x^2y+xy^2+xyz=0$ after $x=A,y=B,z=A+B+C$; the preceding chart proof does not rely on its classification.

For the projective closure in $\mathbb P^3_k$ homogenize using coordinate $W$:

$$
W(A^2+B^2+C^2)-ABC-\lambda W^3=0.
$$

At infinity $W=0$ at least one coordinate among $A,B,C$ vanishes. If exactly two are nonzero, the derivative with respect to the missing coordinate is nonzero. If just one is nonzero, the derivative with respect to $W$ is nonzero. Thus no singularity occurs at infinity in any characteristic; the affine resolution extends by identity there. QED.

## 3. Simultaneous good reduction, including mixed residue characteristic two

**Theorem IAM-R3.** Let $R$ be a complete discrete valuation ring with fraction field $K$, uniformizer $\pi$, and residue field $k$. Assume $\operatorname{char}K\ne2$ and $\lambda\in R$ with $\lambda\ne0,4$ in $K$. Then after a finite extension $K'/K$ and passage to its valuation ring $R'$, the affine family $X_\lambda/R'$ admits a proper birational modification smooth over $R'$, inducing an isomorphism of generic fibers. The same conclusion holds for the projective closure, giving a smooth proper model. In particular this includes mixed characteristic $(0,2)$, where the two critical levels coalesce modulo the maximal ideal. We do not assert an analogous smooth-generic hypothesis for the trace family in equal characteristic 2, where every geometric level is singular.

**Step 1: a finite base extension.** Choose $s^2=\lambda$ and $\theta^2-s\theta+1=0$. They are integral over $R$, and $\theta^{-1}=s-\theta$ is integral, so $\theta$ is a unit. Set $d=\theta-\theta^{-1}$. We work over $R'$. Define a reversible triangular reparametrization:

$$
x=A-s,\qquad u=B-\theta C,\qquad c=C.
$$

Directly expanding $J-\lambda$ gives

$$
f=u(u+dc-xc)+x(x+2s-\theta c^2).
$$

No division by 2 is used. The ideal $(x,u)$ cuts out an integral horizontal line in the generic smooth surface. A prime divisor on a regular surface is locally Cartier, so its ideal is invertible on the generic fiber. The blowup is therefore a generic isomorphism.

**Step 2: exact blowup charts.** In the chart $u=xv$, substitution and cancellation of $x$ gives

$$
F_X=x(v^2-cv+1)+dcv+2s-\theta c^2=0.
$$

In the chart $x=ut$, substitution and cancellation of $u$ gives

$$
F_U=u(1+t^2-tc)+dc+2st-\theta tc^2=0.
$$

These are the actual blowup charts, not extra components of unreduced substitutions: in the first chart, $x$ is a nonzerodivisor in the polynomial quotient by $F_X$, because the constant term in $x$ is nonzero and $x$ is a prime element in the ambient polynomial ring over the DVR. The analogous statement holds for $u$ in the second chart. Thus saturation by $x$ or $u$ introduces no further equations. The charts are flat over the DVR (no uniformizer torsion, since the defining polynomials have unit coefficients). On the first chart at $v=0$, $\partial F_X/\partial x=1$; on the second at $t=0$, $\partial F_U/\partial u=1$. Hence the relative nonsmooth locus is contained in the common open chart where $v$ is a unit and $t=v^{-1}$.

**Step 3: the four-factor comparison.** On that open, set

$$
P=v^2-cv+1,\qquad
Q=\theta v^2(x-d)+2\theta^2(v^2+1)-\theta^2P.
$$

The identity, before passing to the quotient, is

$$
PQ-(v^2-1)(v^2-\theta^2)=\theta v^2 F_X.
$$

For completeness the inverse coordinate formulas are

$$
c=(v^2+1-P)/v,\qquad
x=Q/(\theta v^2)+d-2\theta(v^2+1)/v^2+\theta P/v^2.
$$

All denominators here are units by construction. Therefore this chart is isomorphic to the localization at $v$ of

$$
PQ=(v-1)(v+1)(v-\theta)(v+\theta).
$$

The roots are distinct in $K'$ because $\operatorname{char}K\ne2$ and $\theta^2\ne1$ (otherwise $s=\pm2$ and $\lambda=4$). They may collide arbitrarily in the residue field.

**Step 4: invoke IAM-R4 below with four linear factors.** It gives a smooth modification, proper over the open chart, unchanged on its relative smooth locus; the rest of the first blowup is smooth. These maps glue: let $U$ be the common open chart and $V$ the smooth locus of the first model. They cover the model, and the modification on $U\cap V$ is the identity. Properness is local on the target, so gluing gives a proper morphism. The generic isomorphism is preserved and smoothness over $R'$ is local on the source. For the projective closure, the same identity gluing applies outside the original affine chart because the projective boundary is relatively smooth by the derivative calculation of IAM-R2. The composed proper modification of the projective model is proper over $R'$ as well. QED.

## 4. General comparative product descent

**Theorem IAM-R4.** Let $R$ be a DVR, let $g_j\in R[W_1,\ldots,W_D]$ be nonzero polynomials, and suppose each $V(g_j)$ is smooth over $R$ (empty zero loci are permitted). Assume the hypersurface $Y_m=V(UV-\prod_{j=1}^m g_j)$ has smooth generic fiber. Then $Y_m$ has a proper birational smooth model over $R$, isomorphic over its relative smooth locus, obtained by at most $m-1$ factor-peeling blowup stages. In particular, for $g_j=W-a_j$ with $a_j\in R$ and distinct generic roots, the hypotheses hold. A monic generically square-free univariate $F(W)$ splits into such factors after a finite extension of the fraction field of a complete DVR.

Proof: write $UV=g_1 F_{m-1}$ and blow up $(U,g_1)$. In the forward chart $g_1=Uq$, one obtains $V=qF_{m-1}$, hence the chart is simply $g_1(W)=Uq$. It is smooth because relative singularity would require $U=q=0$ and all $\partial g_1/\partial W_i=0$ at $g_1=0$, contradicting the smoothness hypothesis. In the reverse chart $U=g_1U_1$ the equation becomes $U_1V=F_{m-1}$. These are genuine blowup charts by cancellation in the ambient domains (alternatively, view them as the corresponding subrings adjoining $g_1/U$ and $U/g_1$); their relative flatness follows from their defining equations, with coefficient 1 on the $Uq$ or $U_1V$ term. The two charts overlap where $U_1$ is a unit. Subsequent factor ideals are therefore units on that overlap, so the previously resolved chart remains untouched.

At a relative smooth point the ideal $(U,g_1)$ is invertible. Indeed if either generator is a unit it is the unit ideal; if $V$ is a unit the equation expresses $U$ as a multiple of $g_1$; if neither $U$ nor $V$ is a unit and $g_1=0$ in the residue field, relative smoothness requires a nonzero derivative of $G=\prod_jg_j$. Then all other factors are units locally and the equation expresses $g_1$ as a multiple of $U$. This proves the claimed identity on the smooth locus. In the inverse chart the same argument applies to the shorter product.

The number of factors is the integer invariant $m\to m-1$. At $m=1$ the model $U_{m-1}V=g_m$ is smooth by the same derivative argument. The blowups glue over the already smooth charts and each is proper and birational. This proves termination, generic preservation, and smoothness. QED.

In the univariate case one may write the first chart in fully independent coordinates as $W=a_1+Uq$, $V=qF_{m-1}(a_1+Uq)$; the last chart is $W=a_m+U_{m-1}V$. No characteristic restriction is used. The multivariate version gives a broader class of split hypersurface degenerations in arbitrary relative dimension; it does not assert that every polynomial admits such a smooth-factorization.

## 5. Cumulative String semistable reduction for arbitrary unweighted monomial dimension

**Theorem IAM-R5.** For every DVR $R$ and integers $r,n\ge1$,

$$
X=\operatorname{Spec}R[x_1,\ldots,x_r]/(x_1\cdots x_r-\pi^n)
$$

has a proper birational modification, an isomorphism over the generic fiber, which is regular and strictly semistable (local maximal charts have equation $z_1\cdots z_r=\pi$).

**Step 1: integral valuation cone.** Consider the lattice

$$
N=\{(a_1,\ldots,a_r,h)\in\mathbb Z^{r+1}:\sum a_i=nh\}
$$

and its nonnegative real cone. The height-one section is the integral simplex $a_i\ge0$, $\sum a_i=n$. Its dual monoid is generated by the coordinate classes $e_i$ and height class $e_0$ with $\sum e_i=ne_0$. To verify saturation directly, write a character as $[u_1,\ldots,u_r,v]$ in $M=\mathbb Z^{r+1}/\mathbb Z(1,\ldots,1,-n)$. Nonnegativity on the extremal rays is $nu_i+v\ge0$ for all $i$. Subtract $m=\min u_i$ from every $u_i$ and add $nm$ to $v$; all coefficients become nonnegative integers. Thus the semigroup is already the integral dual cone monoid. Its toric ring over $\mathbb Z$ is $\mathbb Z[x_1,\ldots,x_r,t]/(\prod x_i-t^n)$; base change $t\mapsto\pi$ gives the stated model.

**Step 2: cumulative registers.** Let $S_j=\sum_{i=1}^j a_i$ for $j=1,\ldots,r-1$. Recover $a_j=S_j-S_{j-1}$, with $S_0=0$ and $a_r=nh-S_{r-1}$. This is an integral lattice isomorphism $(a,h)\leftrightarrow(S_1,\ldots,S_{r-1},h)$. At height one the simplex becomes

$$
0\le S_1\le S_2\le\cdots\le S_{r-1}\le n.
$$

**Step 3: comparative subdivision.** Subdivide the unit cubes by the hyperplanes $S_i-S_j=m$ for integral $m$, together with the integer coordinate hyperplanes. On a cube based at $b\in\mathbb Z^{r-1}$ the arrangement sorts fractional parts, giving the staircase simplices

$$
b,\ b+e_{i_1},\ b+e_{i_1}+e_{i_2},\ \ldots,\ b+\sum_{j=1}^{r-1}e_{i_j}.
$$

Their successive differences are a permuted coordinate basis. Hence each is unimodular. The integer-ordering boundaries $S_i=S_{i+1}$ and $S_1=0,S_{r-1}=n$ are faces of this arrangement; the induced subdivision of the cumulative simplex is face-compatible. Normalized volume (or the staircase count) gives exactly $n^{r-1}$ maximal simplices.

**Step 4: lift to the model.** Coning over each simplex makes a unimodular fan subdivision in $N$; the differences of its lifted vertices form a basis of the height-zero sublattice and the initial vertex has height one. We use the standard toric correspondence: a fan refinement of the same support gives a proper birational morphism of toric models (see, e.g., [Adiprasito–Liu–Temkin, *Semistable reduction in characteristic 0*, §4.1.1](https://arxiv.org/abs/1810.03131), for the subdivision-to-modification correspondence; we do not invoke their characteristic-zero theorem). On every unimodular maximal cone the toric ring is polynomial in the dual basis coordinates $z_i$, and the height character $t$ has pairing 1 with every ray. Hence $t=\prod z_i$ on that chart. Base changing $t\mapsto\pi$ gives

$$
R[z_1,\ldots,z_r]/(z_1\cdots z_r-\pi).
$$

The original generic fiber is the torus locus after inverting $t$ (all $x_i$ are units), where the refinement is an isomorphism. Properness survives base change. At points of the special fiber the defining equation has nonzero class in the cotangent space of the ambient regular local polynomial ring: if at least two $z_i$ vanish then the product lies in the square of the maximal ideal but $\pi$ does not; if just one vanishes, its linear class and that of $\pi$ are independent. The quotient is regular, and the special fiber is the reduced union of coordinate hyperplanes meeting with normal crossings. QED.

This is an integral construction in any residue characteristic; it is not a proof of the preceding monomialization of an arbitrary singularity.

## 6. Arbitrary toric fan resolution by determinant descent

**Theorem IAM-R6.** Every finite rational strongly convex fan of full-dimensional maximal cones in a lattice has a unimodular refinement of its support. Consequently, a normal toric variety described by such a fan has a proper birational regular toric resolution over a field of any characteristic.

Proof: first make the fan simplicial by barycentric subdivision: choose one interior lattice ray for each nonzero cone (the ray through the sum of its primitive rays), inductively cone from it over the triangulated boundary, and use the same construction on shared faces. The resulting fan is finite and simplicial. For a full-dimensional simplicial cone generated by primitive rays $v_1,\ldots,v_d$, let $\mu=|\det(v_1,\ldots,v_d)|$. If $\mu>1$, the half-open fundamental parallelepiped contains a nonzero lattice point $w=\sum_i\alpha_i v_i$ with $0\le\alpha_i<1$: the parallelepiped represents the finite quotient of the lattice by the ray span of index $\mu$. Replace it by the primitive lattice point on its ray, dividing its coefficients by a positive integer if needed. Let $F$ be the smallest face containing that ray. A star subdivision at $w$ replaces each cone containing $F$ by cones in which one generator of $F$ is replaced by $w$. In each such maximal cone the determinant is the old determinant multiplied by that generator's coefficient $\alpha_i\in(0,1)$, since all other summands vanish by repeated columns. The coefficients on the shared face are the same in every cone containing it. Thus the positive integral multiplicity strictly decreases on every replaced maximal cone, and no unaffected cone changes.

Choose a cone with maximum multiplicity at each stage. Ordered lexicographically, the pair (maximum multiplicity, number of maximal cones having that multiplicity) strictly decreases in $\mathbb N^2$. Therefore the process terminates at multiplicity 1. All maximal cones and their faces are then unimodular. The standard toric fan correspondence lifts this to a proper birational modification; polynomial charts with possibly inverted variables are regular over any field. QED.

For relative semistable reduction the height-one condition is additionally required. An arbitrary unimodular refinement alone does not enforce height one; IAM-R5 explicitly achieves that stronger requirement for its stated family. Weighted monomial models and more general toroidal morphisms require further lattice/base-change arguments.

## 7. Characteristic-independent coefficient-retaining comparative calculus

Ordinary differences of $x^p$ in characteristic $p$ give $\Delta(x^p)=1$ and $\Delta^2(x^p)=0$, so premature termination does not certify geometric regularity. Define instead the formal translation coefficients

$$
\mathcal D_j f(x)=[h^j]f(x+h),\qquad \mathcal D_j x^m=\binom mj x^{m-j}.
$$

The binomial identity proves $\mathcal D_i\mathcal D_j=\binom{i+j}{i}\mathcal D_{i+j}$. In characteristic $p$ the freshman's-dream identity gives

$$
\mathcal D_j(f^p)=
\begin{cases}(\mathcal D_{j/p}f)^p,&p\mid j,\\0,&p\nmid j.\end{cases}
$$

In particular $\mathcal D_p(x^p)=1$. Formal coefficient retention is exact and independent of division by factorials; it is equivalent to Hasse derivative calculus. It is not recoverable from finitely many residue-field point evaluations without further information.

A native golden scalar transformation has matrix $\Phi=\begin{pmatrix}0&1\\1&1\end{pmatrix}$, determinant -1 and inverse over the integers. Its characteristic polynomial is $t^2-t-1$, which has repeated root 3 in characteristic 5. Thus invertibility does not imply spectral separability. Likewise the 30-tick clock has annihilating polynomial $t^{30}-1$, which becomes $(t^{15}-1)^2$, $(t^{10}-1)^3$, $(t^6-1)^5$ in characteristics 2, 3 and 5 respectively. These are obstructions to those spectral decompositions, not a classification of all algebraic singularities.

## 8. Unrestricted problem: exact boundary and outstanding obligations

The preceding theorems establish a complete resolution and simultaneous-reduction construction for the trace family with the stated generic smoothness, split products, unweighted monomial models, and toric fans. They do not establish that an arbitrary reduced scheme or arbitrary degeneration admits compatible monomial charts using a finite sequence of allowed modifications. Neither finite state enumeration nor invariant preservation implies that universal bridge.

A concrete obstruction to a naive scalar termination argument: over $K_0=\bigcup_{n\ge0}k((t^{1/p^n}))$ of characteristic $p$, take the Hahn series $z=\sum_{j\ge1}t^{-1/p^j}$, which satisfies $z^p-z=t^{-1}$. The finite approximants $z_n$ satisfy

$$
z_n^p-z_n-t^{-1}=-t^{-1/p^n}.
$$

Their residual valuations approach zero strictly without attaining it. The root is not in $K_0$, since each element there has exponents in some fixed $p^{-N}\mathbb Z$. In the containing Hahn field the value group remains $\mathbb Z[1/p]$ and the residue field remains $k$; the degree-$p$ Artin–Schreier extension is immediate. This illustrates defect and shows why improving residual valuation alone is not a well-founded termination argument. It does not refute resolution.

Remaining work for an unrestricted native proof requires (i) a notion of local uniformization covering arbitrary valuations, including positive corank and wild defect, rather than only toric monomial valuations; (ii) a proved well-founded progress measure or finite termination theorem valid on those valuations; and (iii) a compatibility/patching proof for local modifications over the base. Mixed-characteristic transfer must also be justified with proper and generic-preserving modifications, not just by reducing coefficients modulo $p$. None is supplied by the trace or toric theorems alone.

For historical accuracy: a [December 6, 2026 release by Bhargav Bhatt and János Kollár](https://www.math.ias.edu/~bhatt/resolutions/) reports compilation of a substantial anonymous Lean formalization of results about resolution and semistable reduction; its authors caution about the AI-written explanatory PDFs. This manuscript does not depend on that formalization, does not independently certify it, and does not assert any borrowing or provenance relationship with it. No claim of unrestricted resolution is made here.

## 9. Reproducibility

The proof is algebraic; computational checks are separate finite witnesses. Run:

```sh
python3 -m pip install sympy==1.14.0
python3 -B verify.py
```

See [verification-output.txt](verification-output.txt), including all finite census sizes and negative controls. The verifier uses exact integers, golden pairs and symbolic algebra, no floating point or random sampling. It reconstructs the original carrier independently, checks exact trace and blowup identities and inverses, verifies critical loci in finite prime fields, and checks staircase unit determinants. These are corroborating tests, not a machine-formalized proof of the global algebraic-geometric theorems.

**Conclusion.** The IAM comparator gives a concrete integral mathematical route from its native ordered-word invariant to resolved trace surfaces and simultaneous good reduction, including mixed residue characteristic 2. The product and lattice theorems extend this route in independent directions. The unrestricted resolution problem remains outside the proven scope of this preprint.
