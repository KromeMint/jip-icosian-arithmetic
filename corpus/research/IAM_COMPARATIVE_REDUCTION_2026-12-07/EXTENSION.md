# IAM comparative reduction II: principalization, Newton faces, and weighted semistability

**Prime Framework / Icosahedral Architecture Manifold research — Aaron Stewart (KromeMint), with AI-assisted derivation and verification (Jip).**  
**Research addendum, 2026-12-07.** Companion to [IAM comparative reduction I](README.md). The statements below are proved in their stated scope. They are classical toric or Newton methods expressed via exact comparative registers; historical priority for these standard methods is not claimed. The weighted theorem uses a named classical lattice theorem, not an unproved assumption about the native carrier.

## 1. IAM-R7: finite monomial principalization

Let $N$ be a lattice, $M=\operatorname{Hom}(N,\mathbb Z)$, $\sigma\subset N_{\mathbb R}$ a strongly convex rational polyhedral cone and $X_\sigma=\operatorname{Spec}k[\sigma^\vee\cap M]$ over any field $k$. Take a nonzero finitely generated monomial ideal

$$I=(\chi^{m_1},\ldots,\chi^{m_s}),\qquad m_i\in\sigma^\vee\cap M.$$

**Theorem.** A finite proper toric birational modification $Y\to X_\sigma$ exists for which $Y$ is smooth, $I\mathcal O_Y$ is invertible, and its associated effective divisor has simple normal crossings support. The same construction works simultaneously for any finite collection of such ideals.

**Proof.** For a valuation direction $v\in\sigma$, form the finite comparison register

$$C_{ij}(v)=\langle m_i-m_j,v\rangle.$$

Subdivide $\sigma$ by the signs of all $C_{ij}$, using intersections of closed halfspaces and their faces. This is a finite rational fan with support $\sigma$. On each cone $\gamma$ a single index $i(\gamma)$ minimizes $\langle m_i,v\rangle$ throughout the cone: select a minimizer at a relative interior point, and use the fixed weak order of all pairs. Consequently

$$m_j-m_{i(\gamma)}\in \gamma^\vee\cap M \quad\text{for every }j.$$

The pullback ideal on $X_\gamma$ is exactly

$$I\mathcal O_{X_\gamma}=\chi^{m_{i(\gamma)}}\big(1,\chi^{m_2-m_{i(\gamma)}},\ldots\big)=(\chi^{m_{i(\gamma)}}),$$

where the displayed parenthesized list means all residual generators, including the chosen generator $1$. On an overlap cone the two chosen generators differ by a character that is a unit, since their difference pairs to zero with that cone. Thus the local descriptions patch without choosing incompatible coordinate transformations. Refine the comparison fan by the determinant descent of IAM-R6. The refinement preserves the inequalities, and the fan morphism is proper and birational because the support is unchanged and the torus map is the identity. On any smooth toric chart the generator is a unit times a product of nonnegative powers of coordinate variables. Its support is a union of coordinate hyperplanes, hence has simple normal crossings. If the input consists of several ideals, use the union of their comparison hyperplanes before the single regular refinement. All steps are lattice operations independent of $k$. QED.

This gives a genuine finite algorithm for monomial ideals, rather than a claim that every ideal is already monomial. Nonmonomial principalization is a separate problem.

## 2. IAM-R8: embedded resolution for Newton-nondegenerate hypersurfaces

Let $k$ be any field, $d\ge1$, and

$$f(x)=\sum_{m\in S}c_m x^m\in k[x_1,\ldots,x_d]\setminus\{0\},\quad S\subset\mathbb Z_{\ge0}^d,\quad c_m\in k^*.$$

For $w\in\mathbb R_{\ge0}^d$ put

$$h(w)=\min_{m\in S}\langle m,w\rangle,\qquad S_w=\{m\in S:\langle m,w\rangle=h(w)\},\qquad f_w=\sum_{m\in S_w}c_m x^m.$$

Assume that for every such $w$, including $w=0$, the hypersurface $f_w=0$ in the split torus $(\mathbb G_m)^d$ is smooth over $k$, or empty. This is a geometric, coefficient-sensitive Newton nondegeneracy condition; it is stronger than merely having a finite Newton polytope. Equivalently, over an algebraic closure there is no common torus zero of $f_w$ and all logarithmic derivatives $x_i\partial_i f_w$.

**Theorem.** There exists a proper birational toric modification of $\mathbb A_k^d$ such that the closure of the torus hypersurface is smooth and transverse to every boundary stratum (including the strata at intersections of exceptional divisors). The support of the total transform of $f=0$ is simple normal crossings. If $f$ has no coordinate factor, that closure is the strict transform of $V(f)$. The theorem imposes no restriction on the characteristic of $k$.

**Proof.** Construct the simultaneous comparison fan in the positive orthant for the exponents $S$, and take a regular refinement using IAM-R6. On a maximal cone with lattice basis $v_1,\ldots,v_d$, the dual coordinates $z_1,\ldots,z_d$ satisfy

$$x^m=\prod_{i=1}^d z_i^{\langle m,v_i\rangle}.$$

Choose one exponent $m_0$ minimizing all $\langle m,v_i\rangle$ simultaneously on this cone, available by IAM-R7. Put $a_i=\langle m_0,v_i\rangle$, and factor the pullback as

$$f=\prod_i z_i^{a_i}F(z),\qquad F(z)=\sum_{m\in S}c_m\prod_i z_i^{\langle m-m_0,v_i\rangle}.$$

Every exponent in $F$ is nonnegative. For a subset $I\subseteq\{1,\ldots,d\}$, the boundary stratum $O_I$ has $z_i=0$ for $i\in I$ and $z_j\ne0$ otherwise. Set $w_I=\sum_{i\in I}v_i$ (zero when $I$ is empty). Each summand of $F$ survives on $O_I$ precisely when all of its $I$ exponents are zero, equivalently when $\langle m-m_0,w_I\rangle=0$. Thus

$$F|_{O_I}=\sum_{m\in S_{w_I}}c_m\prod_{j\notin I}z_j^{\langle m-m_0,v_j\rangle}.$$

The unimodular change of torus coordinates identifies $x^{-m_0}f_{w_I}$ with the pullback of this Laurent polynomial under the split projection $(\mathbb G_m)^d\to(\mathbb G_m)^{d-|I|}$ deleting the $I$ coordinates. Multiplying by a unit does not change smoothness of a zero scheme. The assumed smoothness of the face zero scheme therefore implies that $F|_{O_I}=0$ is smooth, or empty: the projection is a product with a split torus and testing after this faithfully flat smooth cover detects smoothness. Equivalently, the full logarithmic gradient of the face polynomial has no contribution from the deleted coordinates at a zero, so one of its surviving-coordinate derivatives is nonzero. This latter argument also directly handles arbitrary characteristic and the case of an empty stratum hypersurface.

At any geometric point with $F=0$, take its stratum $O_I$. One derivative with respect to $z_j$, $j\notin I$, is nonzero. Hence the differentials of $F$ and $z_i$ for $i\in I$ are linearly independent. The Jacobian criterion gives smoothness and transversality to the coordinate hyperplanes through that point. In particular their union with $V(F)$ is simple normal crossings. Additionally $F$ is not identically zero on any prime coordinate hyperplane: the surviving exponents in the formula for the face polynomial are distinct, because the lattice basis is invertible and their deleted exponents are equal. Thus no prime coordinate divisor is contained in $V(F)$. Since $V(F)$ is smooth and all of its components have codimension one when nonempty, its torus part is dense in every component. It is the closure of $V(f)$ on the torus, with its reduced scheme structure. The boundary contains the support of the monomial factor, proving the total transform assertion. The charts patch by the torus identity and the uniqueness of the closure. QED.

**Negative control.** In characteristic $p$, $f=x^p-y^p+x^{p+1}$ has comparison face $x^p-y^p=(x-y)^p$ for $w=(1,1)$. At $x=y\ne0$ every logarithmic derivative of that face vanishes. Therefore its face geometry does not satisfy IAM-R8 even though the finite support admits a regular comparison fan. Treating different monomials as independent without carrying their coefficients and residual cancellations would give a false universal theorem.

The result is a hypersurface case of established Newton-toric embedded resolution. For broader ideal formulations see [Local Gröbner fan and embedded resolutions of ideals on toric varieties](https://arxiv.org/abs/2202.10874). The complete elementary face calculation above does not require invoking that broader result.

## 3. IAM-R9: weighted monomial semistability after finite ramification

Let $R$ be a DVR, with uniformizer $\pi$, fraction field $K$ and arbitrary residue characteristic. Take integers $r\ge1$, $n\ge1$, $m_i\ge1$ with $\gcd(m_1,\ldots,m_r)=1$. Consider

$$X=\operatorname{Spec}R[x_1,\ldots,x_r]/(x_1^{m_1}\cdots x_r^{m_r}-\pi^n).$$

**Theorem.** There exists a finite extension of DVRs $R\subset R'$ and a proper modification $Y\to X_{R'}$ which is an isomorphism on generic fibers, with $Y$ regular and all special-fiber points admitting open charts of the form $\operatorname{Spec}R'[z_1,\ldots,z_r]/(z_1\cdots z_r-\pi')$. Thus the special fiber is reduced with simple normal crossings. No assumption on the characteristic of $R$ or its residue field is required. The extension may have an inseparable part in equal positive characteristic; a separability assertion is not made. The proof uses the classical Knudsen–Mumford–Waterman dilation theorem (KMW), which asserts that some integral dilation of any lattice polytope admits a unimodular triangulation; see [Haase–Paffenholz–Piechnik–Santos, Existence of unimodular triangulations — positive results](https://arxiv.org/abs/1405.1687).

**Proof, step 1: ramification and the height-one lattice.** For a positive integer $b$, consider

$$N_b=\{(a,h)\in\mathbb Z^r\times\mathbb Z:\sum_i m_i a_i=nbh\},\qquad \sigma_b=N_{b,\mathbb R}\cap\mathbb R_{\ge0}^{r+1}.$$

Let $L=\{a\in\mathbb Z^r:m\cdot a=0\}$. By the gcd hypothesis there is $u\in\mathbb Z^r$ with $m\cdot u=1$. Hence $(a,h)\mapsto(a-nbh u,h)$ identifies $N_b$ with $L\oplus\mathbb Z$ and expresses the height-one slice as a simplex in $L_{\mathbb R}$. Explicitly its vertices before translation are $(nb/m_i)e_i$. Choose $b$ divisible by all $m_i$, so these vertices are integral. KMW supplies an integer $q\ge1$ and a unimodular triangulation of the $q$-dilation of this translated simplex in $L$. For $e=bq$, the same triangulation translated by $ne u$ is a triangulation of the height-one slice of $\sigma_e$. Coning from the origin gives a fan subdivision. A maximal simplex with vertices $a^{(0)},\ldots,a^{(r-1)}$ gives rays $v_i=(a^{(i)},1)$. Their differences from $v_0$ form a basis of $L$ (unimodularity), and $v_0$ has height one. Thus the rays form a lattice basis of $N_e$. Every maximal cone is regular, and every ray has height one. This verifies both the regularity and the reducedness lattice conditions rather than conflating them.

Adjoin a root $\pi'$ of $T^e-\pi$ to obtain $R'=R[T]/(T^e-\pi)$, a DVR with uniformizer $\pi'$. For completeness, the polynomial is Eisenstein and irreducible; the quotient is a finite domain over $R$, local since its reduction modulo $\pi$ is $k[T]/(T^e)$, and its maximal ideal is generated by the class of $T$ because $\pi=T^e$. It is one-dimensional and regular, hence a DVR. This step also works when the polynomial is inseparable.

**Step 2: relate the lattice to the actual scheme.** Let $M_e=\operatorname{Hom}(N_e,\mathbb Z)$. Equivalently, $M_e$ is the quotient of $\mathbb Z^{r+1}$ by the subgroup generated by the primitive relation $(m_1,\ldots,m_r,-ne)$; primitivity follows from the gcd hypothesis. Write $P$ for the submonoid generated by the images $x_1,\ldots,x_r,t$ of the standard basis. Its monoid algebra over $\mathbb Z$ is

$$\mathbb Z[P]=\mathbb Z[x_1,\ldots,x_r,t]/(\prod_i x_i^{m_i}-t^{ne}).$$

Indeed two exponent vectors in the nonnegative orthant have equal class precisely when their difference is an integer multiple of the relation, and the difference of the corresponding monomials factors by the displayed binomial. The saturation of $P$ is $\overline P=\sigma_e^\vee\cap M_e$: it consists of lattice elements in the real cone generated by $P$, each having a positive integer multiple in $P$ by rationality. Gordan's lemma gives finite generators of $\overline P$. Each corresponding monomial is integral over $\mathbb Z[P]$ because some positive power belongs to $\mathbb Z[P]$. Consequently the saturation morphism $\operatorname{Spec}\mathbb Z[\overline P]\to\operatorname{Spec}\mathbb Z[P]$ is finite. This proof needs no assumption about finiteness of normalization over the DVR.

Now apply the fan subdivision of step 1 to the saturated toric scheme over $\mathbb Z$, using the character $t$ (height $h$) as the morphism to $\operatorname{Spec}\mathbb Z[t]$. The support is unchanged, so the subdivision map is proper. Base-change the composite proper morphism along $\mathbb Z[t]\to R'$, $t\mapsto\pi'$. Its target is exactly $X_{R'}$.

**Step 3: generic preservation and semistable charts.** After inverting $t$, the product relation makes every $x_i$ invertible. Therefore $P[t^{-1}]=M_e$ as monoids, and saturation does not modify this localization. All nonzero rays of the subdivided fan have positive height, so the locus $t\ne0$ on the subdivided toric scheme is precisely its torus, with ring $\mathbb Z[M_e]$. The composition is an isomorphism there and remains so on the generic fibers after base change. The gcd condition also ensures that this generic fiber is a split torus over $K'$: the primitive vector $(m_i)$ extends to a lattice basis, and a unimodular change of Laurent coordinates turns the equation into one invertible coordinate equaling $(\pi')^{ne}$. In particular it is smooth and integral.

For each maximal cone the dual basis of the height-one ray basis gives a polynomial chart $\mathbb Z[z_1,\ldots,z_r]$. Since $\langle t,v_i\rangle=1$ for every ray, the base character becomes $t=\prod_i z_i$. After base change this is precisely the standard chart

$$R'[z_1,\ldots,z_r]/(z_1\cdots z_r-\pi').$$

It is regular and flat over $R'$: at a special-fiber point with several vanishing variables the defining equation has nonzero linear term $-\pi'$ in the maximal ideal modulo its square; with just one vanishing variable that variable can be eliminated after inverting the others. Flatness follows because $\pi'$ is a nonzerodivisor in the quotient: modulo $\pi'$ the product polynomial is nonzero in the domain $k[z_1,\ldots,z_r]$, so any identity $\pi' g=(\prod_i z_i-\pi')h$ forces $h$ divisible by $\pi'$ and then $g$ belongs to the defining ideal. The special fiber is the union of the reduced coordinate hyperplanes. The same height-one primitive ray corresponds to the same prime divisor wherever charts meet, by the toric gluing rule; hence their global union is simple normal crossings, not just a local crossing condition. This proves the theorem. QED.

**Examples and boundaries.** For $(m_1,m_2)=(2,3)$ and $n=1$, take $b=6$. The height-one segment has endpoints $(3,0)$ and $(0,2)$; their difference $(-3,2)$ is primitive in $L$, so already $q=1$ suffices. For $(2,3,5)$ and $n=1$, one can take $b=30$; a lattice triangulation of the resulting two-dimensional slice into primitive triangles requires no further dilation, because a lattice triangle with no other lattice points has normalized area one (Pick's theorem). The general higher-dimensional existence argument uses KMW; the explicit unweighted staircase triangulation from IAM-R5 remains independent of that theorem. If instead all $m_i$ share a factor divisible by the characteristic of $K$, the original generic fiber is not geometrically reduced; a generic-isomorphism to a semistable model after arbitrary base extension cannot be inferred by the argument here. The gcd condition avoids this issue without silently deleting generic components.

## 3a. IAM-R9b: arbitrary weights with a geometrically smooth generic fiber over a complete DVR

Now suppose $R$ is complete and let $D=\gcd(m_1,\ldots,m_r)$, without assuming $D=1$. If $D$ is invertible in $K$, the generic fiber is geometrically smooth and the conclusion of IAM-R9 still holds after a finite extension, allowing a disconnected special fiber and model.

**Proof.** First adjoin $\rho$ with $\rho^D=\pi$ by the Eisenstein construction, then a primitive $D$-th root of unity in a finite extension of the fraction field. The ring of integers of the resulting finite extension of a complete discretely valued field is a finite DVR extension; call its uniformizer $\eta$. There is a unit $u$ and integer $a>0$ with $\rho=u\eta^a$. Set $m'_i=m_i/D$. The binomial factors over this DVR as

$$\prod_{\zeta^D=1}(x_1^{m'_1}\cdots x_r^{m'_r}-\zeta u^n\eta^{an}).$$

All factors are distinct on the generic fiber because $D$ is invertible in the fraction field and $\eta$ is invertible there. The disjoint union of the factor schemes maps finitely to the base-changed original scheme (each factor defines a closed immersion), and this map is a generic isomorphism by the Chinese remainder theorem. For each factor choose integers $b_i$ with $\sum m'_i b_i=1$ and rescale $x_i=(\zeta u^n)^{b_i}y_i$; all these multipliers are units. This gives the primitive weighted chart $\prod y_i^{m'_i}=\eta^{an}$. Apply IAM-R9 to each of the finitely many factors over the same DVR, using one common further ramification degree: each factor has identical exponents and right-hand-side valuation, so the same lattice dilation works. The disjoint union of the resulting proper semistable models maps properly and generically isomorphically to the original base-changed scheme. QED.

If $\operatorname{char}K=p>0$ divides $D$, the geometric generic fiber is nonreduced: over an algebraic closure the defining Laurent binomial is a nontrivial $p$-th power. No model with smooth generic fiber can be generically isomorphic to it after any field extension. Thus the smooth-generic-fiber hypothesis is necessary for this version of semistability; a statement allowing generically finite alterations or taking reduced components is different.

## 4. What the finite comparator does not prove

For any field $k$ and any integer $N\ge2$, embed $k(x,y)$ in $k(z)((t))$ by $x=t$, $y=t+t^Nz$. This is injective: $t,z$ are algebraically independent and $z=(y-x)/x^N$ in their rational function field. Restrict the $t$-adic valuation $v$. Then

$$v(x)=v(y)=1,\qquad v(x-y)=N.$$

The comparison register on the two exponents of $x-y$ supplies $\min(v(x),v(y))=1$, with no information about $N$. The valuation obtained by taking that minimum is a monomial weight valuation, not necessarily the given valuation. A coefficient-sensitive blowup chart $y=xw$ repairs this particular example by retaining $1-w$, whose valuation is $N-1$; it does not prove a finite strategy for all cancellations. The example is a falsification of any proposed general termination measure using only the exponent weights. Combined with the immediate Artin–Schreier extension in part I, it leaves a precise outstanding obligation:

> Construct and prove finite, compatible local modifications for arbitrary centers and valuations (including defect), preserving the generic fiber where required, so that the inputs satisfy monomial or geometrically nondegenerate chart hypotheses. Then prove a global patching statement. The finite comparison fan, determinant descent and height-one construction treat their stated chart classes, not this universal bridge.

Thus IAM-R7–R9b close the monomial-ideal, Newton-nondegenerate hypersurface, and weighted monomial cases under their stated hypotheses left outside the first manuscript. They do not supply an unrestricted proof of resolution or semistable reduction. The claims can be read and checked independently of any newly released formalization.

## 5. Reproducibility

Run `python3 -B verify-extension.py` for exact finite examples of the comparison and face identities, weighted height-one triangulations, and characteristic-dependent negative control. See [verification-extension-output.txt](verification-extension-output.txt). The tests corroborate the proof, do not establish KMW, and do not certify arbitrary local uniformization.
