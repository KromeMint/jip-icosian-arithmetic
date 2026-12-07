# IAM comparative reduction III: valuation rank descent and finite global covering

**Prime Framework / Icosahedral Architecture Manifold research — Robert Aaron Lee Stewart (KromeMint), with AI-assisted derivation and verification (Jip).**  
**Research addendum, 2026-12-07.** Companion to [part I](README.md) and [part II](EXTENSION.md).

This addendum addresses the remaining local-to-global obligations. It gives complete elementary proofs for exact finite valuation comparisons, rank reduction, divisorial uniformization, and finite covering by regular charts. It isolates the precise additional compatibility sufficient for global resolution and shows by counterexample why it cannot be omitted. It does **not** prove unrestricted rank-one uniformization, wild-defect termination, or unconditional global resolution. In particular no result labeled IAM-R10 below silently assumes that this final obligation is finished. The rank-reduction and finite-cover constructions are classical in nature, with attribution below; the formulation is in the comparative-register language of the native arithmetic.

## 1. IAM-R10a: actual-value comparative charts

Let $(A,\mathfrak m)$ be a Noetherian local domain, $K=\operatorname{Frac}(A)$, and let $V$ be a valuation ring of $K$ dominating $A$ (that is, $A\subset V$ and $\mathfrak m_V\cap A=\mathfrak m$). Write $v:K^*\to\Gamma$ for its valuation, in a totally ordered abelian group. A local comparative chart is the local ring

$$A\longrightarrow A[a_1/b,\ldots,a_s/b]_{\mathfrak m_V\cap A[a_1/b,\ldots,a_s/b]}$$

where $a_i,b\in A$, $b\ne0$, and $v(a_i)\ge v(b)$ for every nonzero $a_i$. This is precisely the chart of the blowup of $(b,a_1,\ldots,a_s)$ selected by $V$ and localized at its center. Indeed the degree-zero part of the localization of the Rees algebra at the homogeneous generator $bT$ is the displayed subring of $K$. Every such step is birational and has a proper global blowup as its realization.

**Theorem IAM-R10a.** Given finitely many elements of $V$, there is a single local comparative chart containing them. Given finitely many nonzero elements $f_i\in A$, one can in addition arrange that they become totally ordered by divisibility in the chart according to their actual valuations. The collection of all such chart rings is directed by further local comparative charts and its union is $V$.

**Proof.** Write the given finitely many elements of $V$ as $a_i/b$ with one common nonzero denominator in $A$. Each belongs to $V$, so $v(a_i)\ge v(b)$. The displayed chart contains all of them. Order the nonzero $f_i$ by actual value, $v(f_1)\le\cdots\le v(f_n)$. Every ratio $f_j/f_i$ for $j\ge i$ lies in $V$ and can be included in the original finite list. Hence $f_i$ divides $f_j$ on the chart; for equal values both ratios are units, since both are in the ring. For directedness, take the finite union of the generators of two charts. The resulting larger chart includes both local rings: every previously inverted element is a unit of $V$ and remains outside the center on the larger ring. Every $x\in V$ is covered by applying the construction to its singleton, and every chart lies in $V$. QED.

This differs crucially from the exponent-wise comparison of IAM-R7: it evaluates the actual elements $f_i$, so exact cancellation such as $v(x-y)>\min(v(x),v(y))$ is retained whenever $x-y$ is included. The theorem is a finite realization principle, not a proof that a finite set of comparisons always regularizes an arbitrary local domain. In particular, the equality of this directed union with the valuation ring does not establish that some finite stage is regular.

## 2. IAM-R10b: rank descent

Fix a class $\mathscr C$ of Noetherian local domains closed under localization at prime ideals, quotients by prime ideals, and finitely generated birational extensions localized at valuation centers. All local domains essentially of finite type over a fixed base ring form such a class (provided they are Noetherian). For $A\in\mathscr C$, by local uniformization of a valuation dominating $A$ we mean a regular local domain in $\mathscr C$, reached by a finite sequence of local comparative charts, dominated by the same valuation and with fraction field $K$ unchanged. By IAM-R10a, a finite sequence can also be realized in one chart of a blowup over $\operatorname{Spec}A$: combine the finitely many adjoined fractions in $K$; localizations invert only elements of value zero.

**Theorem IAM-R10b (conditional rank reduction).** Suppose every rank-one valuation centered on any member of $\mathscr C$ admits local uniformization within $\mathscr C$. Then every finite-rank valuation centered on a member of $\mathscr C$ admits local uniformization within $\mathscr C$.

**Proof.** We induct on the rank $r$ of the valuation. Rank zero means the valuation ring is $K$ and the dominated local domain has zero maximal ideal, hence is a field. Rank one is the stated hypothesis. For $r>1$, choose the largest proper convex subgroup $H$ of the value group $\Gamma$. The quotient $\Gamma/H$ is rank one, and the coarsened valuation $v_1$ has valuation ring $V_1\supset V$. The composition of valuations writes $V$ as the inverse image of a valuation ring $\overline V$ of rank $r-1$ under the residue map $V_1\to\kappa(v_1)$; more explicitly an element with strictly positive $v_1$-value is in $\mathfrak m_V$, and an element of zero $v_1$-value belongs to $V$ exactly when its residue belongs to $\overline V$. This follows directly from the ordered quotient: within $H$, $v$ gives the residual valuation, which is independent of the chosen lift because equal nonzero residues differ by a multiplicative unit congruent to $1$ modulo $\mathfrak m_{V_1}$.

Put $\mathfrak p=\mathfrak m_{V_1}\cap A$. Then $V_1$ dominates $A_{\mathfrak p}$ and the residual valuation restricts to $\operatorname{Frac}(A/\mathfrak p)$, dominating $A/\mathfrak p$. The residual restriction has rank at most $r-1$ (convex-subgroup chains of an ordered subgroup extend by convex hull to the ambient ordered group). We perform three finite operations.

### Step 1. Make the coarsened localization regular

By the rank-one hypothesis there is a finite birational chart of $A_{\mathfrak p}$ regular at the $v_1$-center. As above, we may express it as $(A_{\mathfrak p}[a_i/b])_{\mathfrak m_{V_1}\cap A_{\mathfrak p}[a_i/b]}$, where $a_i,b\in A$ after clearing denominators and $v_1(a_i)\ge v_1(b)$. Among $b,a_1,\ldots,a_s$ (omitting zero elements) choose $d$ having least **full** value $v$. In particular $v_1(d)=v_1(b)$: the minimum in the quotient group is achieved at $b$, and minimization of the full value refines that quotient order.

Adjoin $a_i/d,b/d$ to $A$ and localize at the full valuation center. Call the result $A'$ and put $\mathfrak p'=\mathfrak m_{V_1}\cap A'$. Every adjoined ratio is in $V$. Localizing instead at $\mathfrak p'$ inverts $A\setminus\mathfrak p$ and gives exactly the original coarsened chart. To see equality, the two charts over $A_{\mathfrak p}$ contain $d/b$ and $b/d$, respectively, of $v_1$-value zero. Inverting those elements at the coarsened centers identifies the chart rings via $a_i/b=(a_i/d)/(b/d)$ and its converse. Localizing first at the full valuation does not affect the coarsened localization, since all elements inverted there have value zero also for $v_1$. Consequently $A'_{\mathfrak p'}$ is regular.

Rename $A'$ and $\mathfrak p'$ as $A$ and $\mathfrak p$.

### Step 2. Make the quotient regular without losing step 1

By induction the restriction of the residual valuation to $L=\operatorname{Frac}(A/\mathfrak p)$ has a regular local comparative chart over $A/\mathfrak p$. If its rank is zero, the quotient is already a field. Otherwise write the chart as the localized ring generated by finitely many fractions $\bar a_i/\bar b$, with nonzero numerator and denominator chosen in $A/\mathfrak p$ and residual valuation of every ratio nonnegative. Lift the nonzero elements to $a_i,b\in A\setminus\mathfrak p$. They all have coarsened value zero. Thus the full values of $a_i/b$ are nonnegative, exactly by the residual comparison. The local comparative chart $A''=(A[a_i/b])_{\mathfrak m_V\cap A[a_i/b]}$ is allowed.

Every new ratio already belongs to $A_{\mathfrak p}$ because $b\notin\mathfrak p$. Hence $A''_{\mathfrak p''}=A_{\mathfrak p}$, where $\mathfrak p''=\mathfrak m_{V_1}\cap A''$. Its quotient is exactly the regular chart from induction: the image of $A[a_i/b]$ in $\kappa(v_1)$ is $(A/\mathfrak p)[\bar a_i/\bar b]$, the kernel is the coarsened center, and the full-center localization becomes the residual-center localization. Thus both the localization and quotient are regular.

Again rename the result $A$, with coarsened center $\mathfrak p$.

### Step 3. Reconcile the two regular systems of generators by one finite comparison

Let $h=\dim A_{\mathfrak p}$. Since $A_{\mathfrak p}$ is regular, choose $y_1,\ldots,y_h\in\mathfrak p$ whose images generate $\mathfrak p A_{\mathfrak p}$ (a regular system of parameters can be cleared of denominators outside $\mathfrak p$). The ideal $\mathfrak p$ is finitely generated in $A$. Clear the finitely many denominators in its expressions in terms of the $y_i$ over $A_{\mathfrak p}$ to obtain one $s\in A\setminus\mathfrak p$ satisfying

$$s\mathfrak p\subset (y_1,\ldots,y_h)A.$$

The $h=0$ case is included: then $\mathfrak p=0$ in the domain. The elements $y_i/s$ have strictly positive $v_1$-value when nonzero and therefore strictly positive full value. Form

$$B_0=A[y_1/s,\ldots,y_h/s],\qquad B=(B_0)_{\mathfrak m_V\cap B_0},\qquad \mathfrak q=\mathfrak m_{V_1}\cap B.$$

We claim $\mathfrak q=(y_1/s,\ldots,y_h/s)B$. In $B_0$ the ideal $J=(y_i/s)$ contains $\mathfrak p$ by the cleared-denominator inclusion. The quotient $B_0/J$ is generated by the image of $A$, so $A/\mathfrak p\twoheadrightarrow B_0/J$. The residue map to $\kappa(v_1)$ kills $J$ and induces the original injection of $A/\mathfrak p$ into $\kappa(v_1)$; consequently that surjection is an isomorphism and $J=\mathfrak m_{V_1}\cap B_0$. Localize at the full center. It follows that $B/\mathfrak q=A/\mathfrak p$ and $\mathfrak q$ is generated by the stated $h$ elements. Also $B_{\mathfrak q}=A_{\mathfrak p}$, since the new ratios had denominators outside $\mathfrak p$.

Let $d=\dim(B/\mathfrak q)$. Its maximal ideal has $d$ generators because this quotient is regular. Their lifts, together with the $h$ generators of $\mathfrak q$, generate the maximal ideal of $B$. Thus

$$\operatorname{embdim} B\le h+d.$$

Chains of primes below and above $\mathfrak q$ concatenate to give $\dim B\ge \dim B_{\mathfrak q}+\dim(B/\mathfrak q)=h+d$. Finally the general Noetherian local inequality $\dim B\le\operatorname{embdim}B$ implies equality throughout. This is precisely regularity of $B$. All three operations are finite, retain the fraction field, and are dominated by $V$. Induction proves the theorem. QED.

The proof is a comparative-chart presentation of the classical rank-reduction principle; see [Novacoski and Spivakovsky, Reduction of Local Uniformization to the rank one case](https://arxiv.org/abs/1204.4751). No claim of novelty for rank reduction itself is made. The theorem is about regular local rings, not embedded monomialization of a prescribed divisor. Its rank-one hypothesis is still unproved here in unrestricted positive or mixed characteristic, and the statement is **not** a proof of the general local uniformization theorem.

### Explicit comparative reconciliation witness

Over any field, take the local ring at the origin of $xz-y^2=0$ and the coarsened center $\mathfrak p=(x,y)$. The localization at $\mathfrak p$ is regular because $z$ is a unit and $x=y^2/z$, and $A/\mathfrak p$ is the regular local ring $k[z]_{(z)}$. Choose $s=z$ and $y_1=y$; then $z\mathfrak p\subset(y)$. In the comparative chart $w=y/z$, the exact relations are $y=zw$, $x=zw^2$. The chart localized at the origin in $(z,w)$ is $k[z,w]_{(z,w)}$, a regular local ring, with coarsened center $(w)$. For example the lexicographic monomial valuation with $v(w)=(1,0)$ and $v(z)=(0,1)$ has $v(y)=(1,1)$ and $v(x)=(2,1)$, so this chart is dominated by the full rank-two valuation. The algebraic identities are valid also in residue characteristic two; no derivative test or inversion of 2 is needed.

## 3. IAM-R10c: unconditional rank-one divisorial branch

**Theorem.** Let $A$ be a local domain essentially of finite type over any field $k$, with fraction field $K$ of transcendence degree $d\ge1$ over $k$. Let $v$ be a nontrivial rank-one discrete valuation of $K$ trivial on $k$, dominating $A$, with residue field $\kappa(v)$ of transcendence degree $d-1$ over $k$. Then a finite local comparative chart of $A$ is regular. In fact it can equal the valuation ring $V$ itself. This result makes no separability assumption.

**Proof.** Normalize the value group to $\mathbb Z$. Choose $\varpi\in K$ with $v(\varpi)=1$ and elements $t_1,\ldots,t_{d-1}$ of $V$ with algebraically independent residues over $k$. Each nonzero polynomial in the $t_i$ over $k$ has nonzero residue and thus value zero. In any polynomial in $\varpi$ with such coefficients, the nonzero terms have distinct integer values, so the unique least-value term cannot cancel. Therefore $t_1,\ldots,t_{d-1},\varpi$ are algebraically independent. By the transcendence degree hypothesis $K$ is a finite extension of $k(t_1,\ldots,t_{d-1},\varpi)$.

Let $D=k[t_1,\ldots,t_{d-1},\varpi]$ and $C$ its integral closure in $K$. Finiteness of normalization in a finite field extension of a finitely generated domain over a field makes $C$ a finite $D$-module and a normal Noetherian domain. The valuation ring $V$ is integrally closed, contains $D$, and hence contains $C$. Its center $P$ on $C$ lies over the prime $(\varpi)$ on $D$, as the nonzero constant terms have nonzero residue. By incomparability for integral extensions any chain of primes below $P$ contracts to a strictly increasing chain below $(\varpi)$ in $D$, so $\operatorname{ht}P\le1$; since $P$ contains $\varpi\ne0$, equality follows. The normal Noetherian local domain $C_P$ of dimension one is a DVR. It is contained in $V$ and dominated by $V$, and both have fraction field $K$. The inclusion must be equality: a nonzero element outside $C_P$ has inverse in its maximal ideal and therefore cannot belong to $V$.

Now $A[C]$ is a finitely generated $A$-subalgebra of $V$; finite generation uses the fact that $C$ is finite over the polynomial ring $D$. Localizing $A[C]$ at its valuation center gives exactly $V$, since it contains $C_P$ and is contained in $V$. IAM-R10a realizes this finite list of generators by one local comparative chart, and that chart at the center equals $V$. It is regular. QED.

This is the divisorial subcase of the Abhyankar valuations. Broader uniformization of Abhyankar valuations is known, e.g. [Knaf and Kuhlmann](https://arxiv.org/abs/math/0304159); the argument here proves the specified discrete divisorial case directly. It does not cover rank-one valuations with positive transcendence defect, for which the residue transcendence basis and the uniformizer no longer produce a full transcendence basis of $K$.

### Mixed-characteristic divisorial branch over an excellent DVR

**Theorem IAM-R10c′.** Let $R$ be an excellent DVR with uniformizer $\pi$, fraction field $F$, and residue field $k$. Let $A$ be a local domain essentially of finite type over $R$, containing $R$, with fraction field $K$ of transcendence degree $d$ over $F$. Suppose a rank-one discrete valuation $v$ of $K$ dominates $A$, satisfies $v(\pi)>0$, and has residue transcendence degree $d$ over $k$. Then a finite local comparative chart of $A$ equals the DVR $V$ of the valuation. There is no restriction on equal or mixed characteristic.

**Proof.** Choose $t_1,\ldots,t_d\in V$ with algebraically independent residues over $k$. For a nonzero polynomial $P$ in the $t_i$ with coefficients in $F$, factor out a power of $\pi$ so the remaining coefficients are in $R$ with at least one a unit. The remaining polynomial has nonzero residue by independence; thus its evaluation has value zero. It follows that $t_1,\ldots,t_d$ are algebraically independent over $F$. Hence $K$ is a finite field extension of $F(t_1,\ldots,t_d)$. Let $D=R[t_1,\ldots,t_d]$. The preceding residue test shows that the center of $V$ on $D$ is exactly $(\pi)$. The ring $D$ is excellent and therefore its normalization $C$ in the finite field extension $K$ is finite over $D$. As in IAM-R10c, $C\subset V$ and the center $P$ has height one by incomparability. The DVR $C_P$ is dominated by $V$ and has fraction field $K$, so it equals $V$. The finite $A$-algebra generators of $A[C]$ are a finite set in $V$. IAM-R10a realizes them in one chart whose localization at the center equals $V$. QED.

If the valuation is trivial on the uniformizer, it is trivial on the fraction field of the DVR. The field version then handles the divisorial case with residue transcendence degree $d-1$ over $F$; the comparison chart is taken over $A$ after allowing $\pi^{-1}$, which is a valuation unit. Thus the two natural divisorial branches, horizontal and vertical, are both covered. These are not all rank-one valuations over a DVR, and no embedded statement about a higher-dimensional special fiber is implied.

## 4. IAM-R10d: finite covering by individual regular models

Let $A$ be an excellent domain with fraction field $K$. Let $\mathrm{ZR}(A,K)$ be the space of all valuation rings of $K$ containing $A$. For a finite list $f_1,\ldots,f_s\in K$, write $U(f_1,\ldots,f_s)$ for the set of those valuation rings containing every $f_i$. Equip the space with the topology generated by these basic membership opens.

**Lemma (compactness).** This space is quasi-compact.

**Proof.** View every subset of $K$ as a point of the product $\{0,1\}^K$. The conditions specifying that it is a valuation ring containing $A$ are closed conditions in the product topology: membership of $A$ and of $0,1$; closure under addition, negatives and multiplication; and membership of $x$ or $x^{-1}$ for each $x\in K^*$. Each condition involves only finitely many coordinates and is clopen. Their intersection is therefore closed in a compact product of finite discrete spaces. Every membership open is open in this product subspace topology, so the coarser membership topology is quasi-compact as well. QED.

**Theorem IAM-R10d (finite regular covering, conditional only on local uniformization).** Assume every valuation ring $V\supset A$ admits a regular local comparative chart over the localization of $A$ at its center. Then there exist finitely many proper birational blowups $X_i\to\operatorname{Spec}A$ and regular open subsets $W_i\subset X_i$ such that every valuation ring of $K$ containing $A$ has its center in at least one $W_i$.

**Proof.** Fix $V$. The assumed local comparative chart can be written as the localization at the center of a finitely generated subalgebra $B=A[f_1,\ldots,f_s]\subset V$: denominators from the original localization of $A$ are units of $V$, and localization at the final center already inverts them. The local ring $B_{\mathfrak m_V\cap B}$ is regular. Because $A$ is excellent and $B$ is a finitely generated $A$-algebra, the regular locus of $\operatorname{Spec}B$ is open. Thus some $g\in B\setminus\mathfrak m_V$ has $\operatorname{Spec}B_g$ regular. By the common-denominator argument of IAM-R10a, $\operatorname{Spec}B$ is a chart of a proper blowup $X_V$ of $\operatorname{Spec}A$. Write $W_V=\operatorname{Spec}B_g\subset X_V$. The membership open $U(f_1,\ldots,f_s,g^{-1})$ consists of valuations containing $B_g$; all have center in $W_V$ on $X_V$ by the valuative criterion for separated proper morphisms. Conversely a valuation with center in this affine open contains its coordinate algebra. The opens so obtained cover $\mathrm{ZR}(A,K)$, and compactness gives a finite subcover. QED.

This proves finite local covering, not that the opens are isomorphic on overlap, nor that a single common refinement of the $X_i$ is regular. The classical compactness argument for spaces of valuations has exactly this distinction. One cannot use separatedness of each proper model to identify the local schemes on different models.

## 5. IAM-R10e: the exact compatibility sufficient for global resolution

Here is a precise sufficient condition under which the finite-cover argument produces a regular proper birational model, with a proof and a negative control.

**Theorem (conditional patching).** Let $\mathscr M$ be a family of proper birational integral models of $\operatorname{Spec}A$, with allowed morphisms over the base. Assume:

1. Every finite collection admits a model of the family mapping to every member by allowed morphisms (finite directedness).
2. For every model $X$ in the family choose a regular open subset $W_X\subset X$. For every allowed morphism $Y\to X$, the inverse image of $W_X$ is contained in $W_Y$ (persistence).
3. Every valuation $V$ containing $A$ is centered in $W_X$ on some model $X$ of the family.

Then a model $Y\in\mathscr M$ is everywhere regular. The same conclusion for good loci defined by an explicitly specified local property follows if that property is open, persistent under the allowed maps, and all points occur as centers.

**Proof.** The center preimages of the $W_X$ are open in $\mathrm{ZR}(A,K)$: cover each $W_X$ by affine opens of the finite-type model, whose coordinate rings are finitely generated $A$-subalgebras of $K$; membership in their generators is exactly the corresponding condition on the center. Compactness and assumption 3 give finitely many models whose good opens cover the valuation space. Take a common dominating $Y$ from assumption 1. The center on $Y$ maps to the center on each $X$ by uniqueness in the valuative criterion. By persistence, the center on $Y$ of every valuation containing $A$ belongs to $W_Y$.

Every point $y$ of the integral model $Y$ is the center of a valuation ring of $K$ dominating $\mathcal O_{Y,y}$. For completeness, choose a maximal local subring of $K$ dominating $\mathcal O_{Y,y}$, ordered by domination, via Zorn's lemma (a chain has a dominating union). If an element $x\in K^*$ and its inverse were both absent, maximality would force $1\in\mathfrak n B[x]$ for this maximal local ring $(B,\mathfrak n)$: otherwise a localization at a prime over $\mathfrak n B[x]$ dominates $B$ and contains $x$. Write $1=b_0+b_1x+\cdots+b_Nx^N$ with each $b_i\in\mathfrak n$ and $N>0$. Multiplying by $x^{-N}$ and dividing by the unit $1-b_0$ yields a monic equation for $x^{-1}$ over $B$. Therefore $B[x^{-1}]$ is integral over $B$, and by lying-over it has a prime over $\mathfrak n$. Localizing gives a strictly larger dominating local ring containing $x^{-1}$, a contradiction. Thus $B$ is a valuation ring. Since $Y$ maps to $\operatorname{Spec}A$, its local rings contain $A$, so these valuations all belong to $\mathrm{ZR}(A,K)$. It follows that every point $y$ lies in $W_Y$, hence $Y$ is regular. QED.

**Negative control (persistence is not automatic).** Consider the regular affine plane $\operatorname{Spec}k[x,y]$. Blow up the ideal $(x^2,y)$. The chart selected by denominator $y$ has ring

$$k[x,y,z]/(x^2-yz),\qquad z=x^2/y.$$

At the origin its maximal ideal has three independent generators modulo the square (the relation has degree two), while the ring has dimension two. Thus $\operatorname{embdim}=3>2=\dim$, in every characteristic, including characteristic two. A common refinement taken by arbitrary ideal blowups can therefore destroy regularity, even over an originally regular point. It is invalid to set $W_X=\operatorname{Reg}(X)$ and claim persistence for all proper birational blowups.

The comparison-fan regular refinements from IAM-R7–R9 do have compatible chart control within their specified toric class. For unrestricted models, simultaneous control equivalent to a genuine global descent argument still has to be established. It cannot be inferred from finite membership covers alone.

### An explicit rank-one discrete valuation with transcendence defect

To distinguish the remaining rank-one problem from the proved divisorial branch, let $k$ be any field and set $s(t)=\sum_{j=2}^{\infty}t^{j!}\in k[[t]]$. This power series is transcendental over $k(t)$. Indeed, suppose $P(t,s(t))=0$ for a nonzero $P\in k[t,Y]$, of degrees at most $a$ in $t$ and $b$ in $Y$. Write $s_N=\sum_{j=2}^N t^{j!}$. Then $P(t,s_N)$ is a polynomial of degree at most $a+bN!$, congruent to zero modulo $t^{(N+1)!}$. For all sufficiently large $N$ the degree bound is strictly less than $(N+1)!$, forcing $P(t,s_N)=0$. The infinitely many distinct $s_N\in k(t)$ cannot all be roots of the nonzero polynomial $P(t,Y)\in k(t)[Y]$. Contradiction. This argument is characteristic independent.

Embed $k(x,y)$ into $k((t))$ by $x\mapsto t$, $y\mapsto s(t)$. The $t$-adic valuation restricts to a discrete rank-one valuation with value group $\mathbb Z$ (since $v(x)=1$) and residue field $k$ (since the ambient Laurent field has residue $k$). The function field has transcendence degree two, but rational rank plus residue transcendence degree is only one. Thus this valuation has positive transcendence defect and is not covered by IAM-R10c. Moreover

$$v\left(y-\sum_{j=2}^N x^{j!}\right)=(N+1)!$$

is unbounded on a fixed regular local domain $k[x,y]_{(x,y)}$. This example does **not** obstruct resolution of that domain (it is already regular). It proves only that rank one and discreteness do not imply the divisorial hypothesis, and that strictly improving residual value alone cannot be interpreted as finite termination. Any candidate general invariant must explain why its specific alterations stop, rather than use valuation improvement as a surrogate.

## 6. Exact remaining mathematical gates

Unconditional results in this addendum: finite actual-value comparison charts, divisorial rank-one uniformization over fields and excellent DVRs, and quasi-compactness of the valuation space. The two conditional implications are proved: arbitrary finite-rank uniformization from the rank-one hypothesis; single global regular model from directed, persistent good charts. Finite regular chart covering follows from arbitrary local uniformization and excellence.

The active unresolved inputs are:

- **Gate U (rank-one):** For every relevant rank-one valuation, construct finitely many actual-value comparisons producing a regular local domain. This includes nondiscrete valuations and discrete transcendence-defective valuations. Positive characteristic immediate extensions and limit sequences cannot be discarded. Embedded uniformization needed for semistability must also control the special-fiber divisor, not just the underlying local ring.
- **Gate P (global descent):** Prove existence of a cofinal or otherwise sufficient compatible family with the persistence property, or give a different global descent proof achieving the same result without assuming regularity of arbitrary refinements.
- **Gate S (relative semistability):** In mixed characteristic, prove that such a global model can be produced with a controlled special-fiber boundary and that every required ramification/modification preserves the smooth generic fiber. The explicit weighted and split-product constructions in parts I–II apply once their local hypotheses are established; regularity alone does not supply those hypotheses.

For the failure of a proposed universal scalar-progress invariant, recall the Artin–Schreier defect sequence in part I. Even for a Noetherian local domain the value semigroup of nonzero elements contains no infinite strictly decreasing sequence: the ideals of elements of value at least each threshold would form a strictly increasing chain. But that does not force a process with *increasing* values to terminate. Nor does it establish a single decreasing invariant for transformed rings at different stages. This logical direction must not be reversed.

The newly announced anonymous formalization posted by [Bhatt and Kollár on December 6, 2026](https://www.math.ias.edu/~bhatt/resolutions/index.html) concerns these much broader questions. This addendum does not invoke that formalization as a black-box theorem, certify its claims, or claim historical priority for the classical results derived here. Neither the finite icosian carrier nor the native comparison calculus alone supplies Gate U, P or S. These exact gaps remain open **in this manuscript**, irrespective of the status of independent work elsewhere.

**Proof status:** IAM-R10a, IAM-R10c and IAM-R10c′, and the stated conditional implications IAM-R10b, IAM-R10d and IAM-R10e, are established by the preceding proofs. The unrestricted IAM-R10 claim remains incomplete and must not be advertised as proved.

## 7. Reproducibility

Run `python3 -B verify-uniformization.py` with SymPy installed. The [exact verification output](verification-uniformization-output.txt) checks finite examples of lexicographic minimum lifting, the reconciliation chart, the persistence counterexample, and the sparse-series cancellation sequence in eight prime characteristics. These bounded checks supplement the proofs and are not a formal verification of the general rank-reduction argument or a proof of Gates U, P or S.
