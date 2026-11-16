# Native correlated Fibonacci tops on the original, inverse, and Galois-shadow icosian carriers

**Working theorem and verified finite witnesses — 2026-11-10.**

**Status.** Exact algebraic theorems are proved below. The 120-element carrier implementation and selected finite identities were checked in two independent exact-integer programs. These definitions give *candidate mathematical fields/tops* and do not assert a physical field equation, native clock identification, or a universally complete mathematical language. Original source documents remain unaltered. New construction combines the user's two-seed Fibonacci-coordinate idea, the historical golden pair arithmetic, and the existing icosian quaternion representation.

## Definitions and representation boundaries

Let \(\varphi^2=\varphi+1\), \(R=\mathbb Z[\varphi]\), and \(K=\mathbb Q(\varphi)\). Elements of \(R\) are unique integer pairs \([u,v]=u+v\varphi\), with

\[
[u,v][s,t]=[us+vt,ut+vs+vt].
\]

The central Galois involution \(\sigma\) has \(\sigma(\varphi)=1-\varphi\), acting in integer coordinates by \(G[u,v]=[u+v,-v]\), where \(G=\left(\begin{smallmatrix}1&1\\0&-1\end{smallmatrix}\right)\). Quaternion coefficients lie in \(R[1/2]\) for the exact 120-element 600-cell carrier \(V=2I\), with four-component quaternion coordinates and a retained dyadic scale. Quaternion conjugation \(q\mapsto\bar q\), group inversion \(q\mapsto q^{-1}\), coefficient Galois \(\sigma\), and antipode \(q\mapsto-q\) are distinct maps.

Let \(F_0=0,F_1=1,F_{n+2}=F_{n+1}+F_n\). For integers \(a,b\), the author's original golden String is

\[
S_n=bF_{n-2}+aF_{n-1}\varphi\quad(n\ge2).
\]

Its tagged Fibonacci channels are \(x_n=(bF_{n-2},aF_{n-1})^{\mathsf T}\). If the seed scalars themselves are golden-valued, the *tagged channels* lie in \(R^2\); their scalar evaluation is no longer unique unless one retains the tags. For example, \((u,v)=(\varphi,-1)\) evaluates to zero despite not being the zero tagged pair. Therefore no reconstruction from the scalar sum alone is promised for arbitrary golden-valued seed channels.

## Theorem TOP-1: native Fibonacci seed top

Write \(T=\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)\), \(D_{a,b}=\operatorname{diag}(b,a)\), and \(f_n=(F_{n-2},F_{n-1})^{\mathsf T}\). Then

\[
f_{n+1}=Tf_n,\quad x_n=D_{a,b}f_n,\quad x_{n+1}=D_{a,b}Tf_n.
\]

This **division-free placement and evolution** works for zero seeds. If \(a,b\ne0\) in a coefficient field, define

\[
T_{a,b}=D_{a,b}TD_{a,b}^{-1}=
\begin{pmatrix}0&b/a\\a/b&1\end{pmatrix}.
\]

As a similarity transformation of \(T\), it satisfies \(T_{a,b}^2-T_{a,b}-I=0\), \(\operatorname{tr}T_{a,b}=1\), \(\det T_{a,b}=-1\). **Boundary:** the latter formula may leave the integral golden ring or be undefined for zero seeds; the division-free tagged form does not.

## Theorem TOP-2: every golden scalar is a native two-lane operator

For \(x=u+v\varphi\), define

\[
\mathcal M(x)=\begin{pmatrix}u&v\\v&u+v\end{pmatrix}.
\]

Acting on the coefficient vector of \(y=s+t\varphi\), this yields exactly the coefficient vector of \(xy\), by the first displayed multiplication rule. Hence

\[
\mathcal M(x+y)=\mathcal M(x)+\mathcal M(y),\quad
\mathcal M(xy)=\mathcal M(x)\mathcal M(y),\quad
\mathcal M(1)=I.
\]

The representation is faithful because \(\mathcal M(x)(1,0)^{\mathsf T}=(u,v)^{\mathsf T}\). Its determinant is the golden product norm:

\[
\det\mathcal M(x)=u^2+uv-v^2=x\sigma(x).
\]

Furthermore \(G^2=I\), and using \(\sigma(xy)=\sigma(x)\sigma(y)\) gives

\[
\boxed{\mathcal M(\sigma x)=G\mathcal M(x)G}.\tag{1}
\]

Thus the original and golden-shadow scalar tops are related by an **exact integral change of coefficient frame**, not by a numerical fit. A zero determinant occurs only for \(x=0\) in the field; an inverse exists in \(K\) for any nonzero \(x\), but exists inside \(R\) only for units with norm \(\pm1\).

## Theorem TOP-3: ordered golden quaternions have an exact 8-by-8 integer representation

For \(q=w+x\mathbf i+y\mathbf j+z\mathbf k\), its left-multiplication operator on a quaternion column is the **4-by-4 golden-block top**

\[
L(q)=\begin{pmatrix}
w&-x&-y&-z\\
x&w&-z&y\\
y&z&w&-x\\
z&-y&x&w
\end{pmatrix}.
\]

Replace every golden coefficient \(r\) in a block with its two-by-two \(\mathcal M(r)\). This yields a faithful **8-by-8 integer matrix** for \(q\in\mathbb H(R)\), and a dyadic integer matrix with a tracked power-of-two scale for actual icosian carrier elements. Quaternion associativity proves, without swapping multiplication order,

\[
L(pq)=L(p)L(q).
\]

The four independent coefficient copies of \(G\) form \(G_8=I_4\otimes G\), giving \(L(\sigma q)=G_8L(q)G_8\). Let \(C_8=\operatorname{diag}(I_2,-I_2,-I_2,-I_2)\), which represents quaternion conjugation. Because conjugation **reverses product order**, the correct formula is

\[
\boxed{C_8 L(q) C_8=R(\bar q)},\tag{2}
\]

where \(R(\bar q)\) is the right-multiplication matrix; it is generally **not** another left-multiplication matrix. The independent integer-matrix implementation directly verified (1), (2), inversion, and 1,320 ordered carrier products with the exact /2 scale.

This is a **representational completeness result for finite algebraic operations over these coefficient structures**, not proof that variable multiplication is free on an FPGA or that transcendental/limit operations reduce to a fixed eight-by-eight matrix.

## Theorem TOP-4: a correlated two-axis Fibonacci quaternion field

Choose the fixed quaternion imaginary axes \(\mathbf i,\mathbf j\), and take \(a,b\in R\) as *central* golden seed scalars. Define the exact source top

\[
X_n=bF_{n-2}\mathbf i+aF_{n-1}\mathbf j.
\]

It follows directly from the Fibonacci recurrence that \(X_{n+2}=X_{n+1}+X_n\). For each unit icosian \(q\in V\), define two related layers:

\[
\boxed{\mathsf{Spin}_n(q)=qX_n,\qquad \mathsf{Field}_n(q)=qX_nq^{-1}}.\tag{3}
\]

These are **defined quaternion String fields** on the carrier; they are not asserted physical observables or the author's canonical native h30 clock transitions.

They have exact covariance under the two other carrier views:

\[
\sigma(\mathsf{Field}_n(q))
 =\mathsf{Field}^{\,\sigma(a),\sigma(b)}_n(\sigma q),
\]

where \(\sigma\) acts componentwise and leaves \(\mathbf i,\mathbf j\) symbols fixed. On the inverse view,

\[
\mathsf{Field}_n(q^{-1})
 =q^{-2}\mathsf{Field}_n(q)q^{2}.
\]

The second equality follows by substituting \(\mathsf{Field}_n(q)=qX_nq^{-1}\) into its right side. It is a **change of quaternion frame**, not generally a scalar reciprocal of the field value.

An essential double-cover distinction survives:

\[
\mathsf{Spin}_n(-q)=-\mathsf{Spin}_n(q),\quad
\mathsf{Field}_n(-q)=\mathsf{Field}_n(q).
\]

The spinor layer detects the antipodal sign; the conjugation-based orientation layer does not. A design claiming the h30 fifteen-tick double cover cannot use only the second layer and expect to retain the sign.

## Theorem TOP-5: the third axis is generated by Cassini's exact determinant

The determinant of two successive canonical Fibonacci coordinates is

\[
\det(f_n,f_{n+1})=F_{n-2}F_n-F_{n-1}^2=(-1)^{n-1}.
\]

**Native proof.** The base determinant \(\det((0,1),(1,1))=-1\) at \(n=2\). Replacing both columns by their images under \(T\) multiplies the determinant by \(\det T=-1\). Induction gives the displayed formula for every \(n\ge2\), without an imported closed-form Fibonacci formula.

Using \(\mathbf i\mathbf j=\mathbf k\) and \(\mathbf j\mathbf i=-\mathbf k\), expand the ordered commutator exactly:

\[
\begin{aligned}
[X_n,X_{n+1}]&=X_nX_{n+1}-X_{n+1}X_n\\
&=2ab(F_{n-2}F_n-F_{n-1}^2)\mathbf k\\
&=\boxed{2ab(-1)^{n-1}\mathbf k}.
\end{aligned}\tag{4}
\]

Conjugation by any unit \(q\) preserves multiplication and the commutator; therefore

\[
[\mathsf{Field}_n(q),\mathsf{Field}_{n+1}(q)]
 =2ab(-1)^{n-1}q\mathbf kq^{-1}.
\]

Define the **three-axis native top** as the three pure-imaginary quaternion columns

\[
\mathcal B_n(q)=
\left(\mathsf{Field}_n(q),\ \mathsf{Field}_{n+1}(q),\
\frac12[\mathsf{Field}_n(q),\mathsf{Field}_{n+1}(q)]\right).
\]

The third column equals \(ab(-1)^{n-1}q\mathbf kq^{-1}\). It is constructed, not selected independently. For pure imaginary quaternion vectors, the half-commutator equals their vector cross product. The oriented triple determinant is therefore the squared magnitude of that third column. Since unit conjugation preserves the quaternion norm,

\[
\boxed{\det\mathcal B_n(q)=(ab)^2}.\tag{5}
\]

It is exact, constant in n, and independent of the carrier orientation q. The determinant is nonzero precisely when both seeds are nonzero. For golden-valued seeds, the result lies exactly in \(R\), and the Galois-shadow determinant is its Galois image.

**Worked example.** For \(a=2,b=3\): \(X_2=2\mathbf j\), \(X_3=3\mathbf i+2\mathbf j\), \(X_4=3\mathbf i+4\mathbf j\), with successive brackets \(-12\mathbf k,+12\mathbf k\), and triple determinant \(36\) both times. No floating-point or empirical scale enters.

The quaternion tests checked (4) and (5) for **9,000** exact all-carrier cases each, including nontrivial golden seeds and zero-seed negative controls.

## Theorem TOP-6: exact covariant Fibonacci transport across changing carrier seats

Take **any** carrier-seat sequence \(q_n\in V\), without assuming it is one of the native four h30 clocks. Let \(U_{m\leftarrow n}=q_mq_n^{-1}\). Then

\[
\boxed{
\mathsf{Field}_{n+2}(q_{n+2})=
U_{n+2\leftarrow n+1}\mathsf{Field}_{n+1}(q_{n+1})U_{n+2\leftarrow n+1}^{-1}
+U_{n+2\leftarrow n}\mathsf{Field}_n(q_n)U_{n+2\leftarrow n}^{-1}
}.\tag{6}
\]

**Proof.** The first transported term is \(q_{n+2}X_{n+1}q_{n+2}^{-1}\); the second is \(q_{n+2}X_nq_{n+2}^{-1}\). Their sum is \(q_{n+2}(X_{n+1}+X_n)q_{n+2}^{-1}=q_{n+2}X_{n+2}q_{n+2}^{-1}\). Every operation is native quaternion arithmetic with central golden coefficients. The identity survives the Galois shadow and, with its own correct transport ordering, the inverse-frame view.

This supplies a **precise mathematical interface** between a two-buffer comparative String process and a moving oriented carrier, without inventing an unproved physical clock mapping.

## Negative result TOP-N1: pure carrier-frame transport is flat

For a closed seat path \(q_0,q_1,\ldots,q_N=q_0\), define exact links \(U_k=q_{k+1}q_k^{-1}\). Their ordered product telescopes:

\[
U_{N-1}\cdots U_1U_0=q_Nq_0^{-1}=1.
\]

For an antipodal return \(q_N=-q_0\), the product is \(-1\), a central quaternion; its adjoint action on every quaternion field is still the identity. Therefore **placing the top on a quaternion frame and carrying it by this pure-frame connection alone does not generate a nonidentity closed-loop field holonomy**.

A noncommuting relative gate or other extra transport operation is required. For example, the *two specifically chosen internal* 2I elements \(\mathbf i\) and \(g=(1-\mathbf i-\mathbf j-\mathbf k)/2\) satisfy the exact commutator \([\mathbf i,g]_{\rm group}=\mathbf j\ne\pm1\). This proves that noncentral ordered connectors are available in the carrier; it **does not** identify those connectors as the author's native clocks or a physical charge gate.

## General-arithmetic reach and precise boundaries

By structural induction, every finite **algebraic expression** in golden coefficients, quaternion sums/products, integer constants, specified conjugations and finite String comparisons can be represented by finite compositions of the corresponding native tops. Nonzero division in the coefficient field is permitted if the register explicitly stores the required rational denominator; inversion of a nonzero quaternion likewise uses quaternion conjugation divided by its norm. This is an exact *finite algebraic circuit* closure result, not a theorem that all mathematics, all real numbers, arbitrarily specified functions or physical laws fit a fixed finite matrix.

The scalar two-lane top \(\mathcal M\), the eight-lane ordered-quaternion top \(L\), the tagged Fibonacci seed placement \(D\), the comparator shift \(E\), golden Galois \(G\), and explicit inversion/transport are candidate pieces of a **native top grammar**. Their algebraic identity permits exact implementations; it does **not** guarantee 0 DSP, reduced silicon, unconstrained exact square roots, physical curvature, or the validity of any particular clock/permutation selection.

## Reproducible verification and provenance

Two separately implemented exact-integer programs accompany this chapter:

1. 14,641 golden matrix products/norm/Galois-conjugacy checks; 2,420 seeded frames including zero seeds; 1,080 all-vertex shadow/inverse/antipode quaternion field checks; 1,080 moving-seat covariant Fibonacci checks; 240 closed/antipodal pure-frame return tests; 9,000 oriented commutator/shadow tests; 9,000 three-axis determinant tests; and 1,080 spinor-versus-adjoint antipode checks. All passed. The exact native 600-cell coordinates and dyadic denominator are retained.
2. A separate integer-pair quaternion implementation using **scalar–vector multiplication**, independent of the first program's direct component product, and a **constructed 8-by-8 matrix**, verifies every vertex's inverse/right-left/Galois identity and 1,320 exact ordered quaternion product-matrix identities. All passed.

Negative controls include zero-seed rank loss, seed-normalization division failing for zero seeds, antipodal sign lost by adjoint transport, and zero nontrivial pure-frame holonomy. The full source and stdout are supplied in the session proof package.

**Research consequence:** the Fibonacci top creates a native evolving source, its quaternion commutator creates a third axis with fixed exact frame determinant, and the resulting spinor and orientation fields lift to the original, inverse and shadow carriers via proved maps. What remains open is selecting nontrivial connectors from the **actual historical four-clock and gate structure** and deriving any physical meaning or compute advantage from the resulting higher-order transport.