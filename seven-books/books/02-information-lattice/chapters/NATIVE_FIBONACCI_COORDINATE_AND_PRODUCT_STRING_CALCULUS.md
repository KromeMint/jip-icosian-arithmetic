# Native Fibonacci coordinate arithmetic and product-string calculus

**Mathematical research installment • 2026-11-10 • Proof and exact test status.** This is a new derivation from the user's seed form, the historical Golden Arithmetic coefficient algebra, and the Prime/Base/Comparative String framework. The identities are exact; finite program checks are corroboration, not replacements for proof. This manuscript does not define the author's physical clock system or claim every mathematical function becomes multiplier-free.

## 1. Start from the supplied two-seed coordinate

Let \(F_0=0,F_1=1,F_{n+2}=F_{n+1}+F_n\), and let \(\varphi^2=\varphi+1\). For coefficients \(a,b\) in \(\mathbb Z[\varphi]\) (or any module where the indicated scalar actions are defined), set

\[
S_n(a,b)=bF_{n-2}+aF_{n-1}\varphi,\qquad n\ge2.
\]

Represent a golden value \(u+v\varphi\) by the ordered integer pair \([u,v]\). If the seeds are integers,

\[
\operatorname{pair}(S_n(a,b))=[bF_{n-2},\ aF_{n-1}].\tag{1}
\]

**Proof of Fibonacci recurrence.** The coefficient of 1 in \(S_{n+2}-S_{n+1}-S_n\) is \(b(F_n-F_{n-1}-F_{n-2})=0\); the coefficient of \(\varphi\) is \(a(F_{n+1}-F_n-F_{n-1})=0\). Hence \(S_{n+2}=S_{n+1}+S_n\), for any seeds in the stated additive coefficient domain. The first two specified values are \(S_2=a\varphi\) and \(S_3=b+a\varphi\).

For **integer (or rational) scalar seeds**, define the **coefficientwise seed normalizer** \(D_{a,b}^{-1}[u,v]=[u/b,v/a]\) for both seeds nonzero and in a field where these divisions exist. If the seeds are general golden numbers, the two terms should instead be kept in separate labeled seed channels; they need not coincide with the canonical two scalar coefficients of a golden number. It is well defined on the particular String above even over integer coefficients, by exact divisibility. Consequently

\[
D_{a,b}^{-1}\operatorname{pair}(S_n)=[F_{n-2},F_{n-1}]
=\operatorname{pair}(\varphi^{n-1}).\tag{2}
\]

The last identity follows inductively: \(\varphi^1=[0,1]\), and multiplying \([u,v]\) by \(\varphi\) changes it to \([v,u+v]\). Thus \(\varphi^{n-1}=[F_{n-2},F_{n-1}]\). **This is not ordinary scalar division by the ordered seed pair.** The normalization forgets the two seed values if they are not retained independently. It is undefined as an invertible coordinate transformation if either seed is zero, although the unnormalized String remains valid.

**Critical distinction.** Generally \(S_{n+1}(a,b)\ne\varphi S_n(a,b)\). Example: with \(a=2,b=3\), \(S_3=3+2\varphi\) and \(S_4=3+4\varphi\), while \(\varphi S_3=2+5\varphi\). Equality across the full raw String requires \(a=b\) (compare these two entries). The *normalized coefficients* walk by multiplying by \(\varphi\); the raw seeded String walks by the Fibonacci recurrence. These are separate mechanisms.

Over the rational coefficient field, write \(D_{a,b}=\operatorname{diag}(b,a)\) and \(T=\left(\begin{smallmatrix}0&1\\1&1\end{smallmatrix}\right)\). Then the raw coefficient navigation, *restricted to this two-seed family*, is \(T_{a,b}=D_{a,b}TD_{a,b}^{-1}=\left(\begin{smallmatrix}0&b/a\\a/b&1\end{smallmatrix}\right)\). Retaining normalized integer channels avoids executing these divisions. In every case two successive **whole** String values obey the integral reversible Fibonacci transform, independent of this coordinate chart.

## 2. General golden arithmetic as exact coordinate transformation

Every \(x=u+v\varphi\) with integers \(u,v\) is precisely \(S_3(v,u)\). Therefore the *single slice at index three* supplies all of \(\mathbb Z[\varphi]\), with no missing parity or divisibility class. The general native operations are

\[
[u,v]+[r,s]=[u+r,v+s],
\]
\[
[u,v][r,s]=[ur+vs,us+vr+vs].\tag{3}
\]

To derive (3), expand \((u+v\varphi)(r+s\varphi)\) and reduce \(\varphi^2=\varphi+1\). It follows that golden multiplication is an **exact integer matrix action**:

\[
\operatorname{pair}(xy)=A(x)\operatorname{pair}(y),\qquad
A(u+v\varphi)=\begin{pmatrix}u&v\\v&u+v\end{pmatrix}=uI+vT.\tag{4}
\]

The map \(A\) is faithful: \(A(x)=0\) implies \(u=v=0\). Expanding \(A(x)A(y)\) and reducing \(T^2=T+I\) gives \(A(xy)\), so this is an injective ring map, not merely a mnemonic. Every polynomial \(p(T)\) collapses exactly to a two-term expression \(uI+vT\) because \(T^2=T+I\); the coefficient \([u,v]\) is exactly \(p(\varphi)\).

**Determinant / native norm:**

\[
\det A(u+v\varphi)=u^2+uv-v^2=N_G(u+v\varphi).\tag{5}
\]

A golden integer multiplies as an *invertible integer-coordinate operation* precisely when \(N_G=\pm1\). If \(|N_G|>1\), the integer matrix is not unimodular and has an inverse only over a larger coefficient field. The real-number magnitude and the integer matrix determinant are not to be conflated.

**Worked computation:** \(\varphi^4=2+3\varphi=[2,3]\). Multiplying \(4+\varphi=[4,1]\) by this unit gives an exact four-step coordinate walk:

\[
[4,1]\to[1,5]\to[5,6]\to[6,11]\to[11,17],
\]

so \((4+\varphi)\varphi^4=11+17\varphi\). Check from (3): \([2,3][4,1]=[11,17]\). Also \(N_G([2,3])=1\), \(N_G([4,1])=19\), and \(N_G([11,17])=19\). Thus this exact navigation has preserved the multiplicative norm as required for a unit step.

## 3. A genuine navigable binary tree and its boundary

The reversible single-line Fibonacci shift is a *spine*, not by itself a branching tree. To obtain a genuinely navigable binary address tree on **positive coprime coordinate pairs**, choose two integer operations

\[
L(u,v)=(u+v,v),\qquad R(u,v)=(u,u+v).\tag{6}
\]

Their inverse moves on the appropriate images are subtractive: if \(u>v\), the parent is \((u-v,v)\) and the last branch was L; if \(v>u\), the parent is \((u,v-u)\) and the last branch was R. Each move strictly reduces \(u+v\) and preserves \(\gcd(u,v)\). Every positive coprime pair therefore terminates uniquely at the root \((1,1)\). Conversely all forward L/R paths preserve positivity and coprimality. Hence they give a **unique finite branch word for each positive coprime ordered pair**.

The Fibonacci golden multiplication shift is \(T(u,v)=(v,u+v)=\mathrm{swap}(L(u,v))\). It is not the same as either individual tree branch, and it need not be a parent-child move at the current address. The actual Fibonacci coordinates \((F_n,F_{n+1})\) do lie at alternating branch words along the tree.

For any positive nonzero integer pair \((u,v)\), let \(c_{\mathrm{int}}=\gcd(u,v)\). Then \([u,v]=c_{\mathrm{int}}[u',v']\) with a unique primitive pair \((u',v')\), and the primitive pair has a unique tree address. This is an **integer-content / tree-address** decomposition; it is *not* an asserted universal physical magnitude or the same as the user's externally specified magnitude \(c\). Signed and zero coordinates require extensions of the tree convention, though all golden arithmetic formulas remain valid.

**Important exception:** multiplying two primitive positive golden pairs need not give another primitive pair. For instance

\[
[1,3]^2=[10,15]=5[2,3].\tag{7}
\]

Both factors have gcd one, but their product acquires integer content five. Thus a general arithmetic implementation must keep a magnitude/content register rather than assuming closure of a primitive-only tree.

## 4. Exact polynomial arithmetic in the two golden lanes

Define evaluation at \(\varphi\) for any finite integer polynomial \(f(X)=\sum_{j=0}^{m}c_jX^j\). Every value of \(\varphi^j\) is an integer Fibonacci pair. Hence \(f(\varphi)=[U,V]\) exactly, with no irrational approximation. One convenient evaluation uses Horner's rule with \(T\): start \(v=[0,0]\), then repeatedly \(v\gets T(v)+[c_j,0]\) with coefficients from highest degree down.

Example:

\[
\varphi^7-2\varphi^4+3\varphi-5=-1+10\varphi.
\]

This evaluation is **not injective as a polynomial map**: the nonzero polynomial \(X^2-X-1\) evaluates to zero. Precisely, two integer polynomials have the same golden evaluation if their difference is divisible by \(X^2-X-1\) in \(\mathbb Z[X]\) (the monic polynomial division algorithm gives an exact integer remainder \(u+vX\), which must vanish by irrationality of \(\varphi\)). This explains both the two-lane reduction and its information boundary.

## 5. The product-string theorem (native comparative calculus)

Let \(x_n,y_n\) be *any two* Strings with values in an associative ring (golden-number ring, or ordered golden quaternions) satisfying

\[
x_{n+2}=x_{n+1}+x_n,\qquad y_{n+2}=y_{n+1}+y_n.
\]

Define the ordered pointwise product \(z_n=x_ny_n\). Set \(x=x_n\), \(X=x_{n+1}\), \(y=y_n\), \(Y=y_{n+1}\). Then

\[
\begin{aligned}
z_n&=xy,\\
z_{n+1}&=XY,\\
z_{n+2}&=(x+X)(y+Y)=xy+xY+Xy+XY,\\
z_{n+3}&=(x+2X)(y+2Y)=xy+2xY+2Xy+4XY.
\end{aligned}
\]

Subtract \(2z_{n+2}+2z_{n+1}-z_n\) from the last expression and every ordered term cancels. Therefore

\[
\boxed{z_{n+3}-2z_{n+2}-2z_{n+1}+z_n=0.}\tag{8}
\]

**This proof does not commute the factors**, so it extends even to pointwise products of two noncommutative quaternion-valued Fibonacci Strings. A pointwise product of Fibonacci Strings **generally does not** satisfy the original two-stage Fibonacci recurrence. Its derived three-stage relationship is the correct native higher comparative String.

**Worked seed example from the author's equation:** \(x_n=S_n(2,3)\), \(y_n=S_n(4,1)\). Then

| n | x_n | y_n | z_n |
|---|---|---|---|
| 2 | 2φ | 4φ | 8+8φ |
| 3 | 3+2φ | 1+4φ | 11+22φ |
| 4 | 3+4φ | 1+8φ | 35+60φ |
| 5 | 6+6φ | 2+12φ | 84+156φ |

One initial trio of exact product values generates the remainder:

\[
z_5=2z_4+2z_3-z_2=84+156\varphi.
\]

Thus a processor can evolve the product String using *constant-coefficient additions/subtractions after computing three initial product states*. This does not eliminate the cost of obtaining the original String seeds, general multiplications outside the structured class, or register storage, and it does not by itself prove a particular FPGA resource saving.

## 6. General k-factor product theorem

Let \(x_n^{(1)},\dots,x_n^{(k)}\) be k independently seeded Fibonacci-recurrence Strings, with coefficients in an associative algebra whose scalar golden field lies in the center. Define the ordered product

\[
z_n=x_n^{(1)}x_n^{(2)}\cdots x_n^{(k)}.
\]

Put \(\psi=1-\varphi\), so \(\varphi+\psi=1\), \(\varphi\psi=-1\), and both roots solve \(t^2-t-1=0\). For any Fibonacci String over the golden fraction field, solve its two initial equations uniquely to obtain the *exact* decomposition

\[
x_n^{(j)}=U_j\varphi^n+V_j\psi^n.
\]

Existence and uniqueness: the two-by-two coefficient determinant is \(\psi-\varphi\ne0\), which is invertible in \(\mathbb Q(\varphi)\); both sequences solve the same recurrence and agree at the first two positions. This is an algebraic proof device; the implemented recurrence below does not require division by \(\psi-\varphi\).

Multiply the k factors **in their given order**. Since \(\varphi\) and \(\psi\) are central, each term with j choices of the \(\psi\) mode has a common scalar factor \((\varphi^{k-j}\psi^{j})^n\). Grouping terms with equal j gives exactly k+1 possible scalar modes. Consequently the ordered product satisfies the degree-(k+1) recurrence operator

\[
\boxed{P_k(E)z=0,\quad P_k(X)=\prod_{j=0}^{k}(X-\varphi^{k-j}\psi^j).}\tag{9}
\]

**All coefficients of \(P_k\) are integers.** Each root belongs to \(\mathbb Z[\varphi]\), so every polynomial coefficient belongs to that ring. Golden Galois conjugation exchanges the j-th root with the (k−j)-th root, fixing every polynomial coefficient. If \(\sigma(a+b\varphi)=a+b\varphi\), then \([a+b,-b]=[a,b]\), forcing \(b=0\); hence each coefficient is an ordinary integer. No external normalization is used.

Examples, fully expanded:

\[
\begin{aligned}
P_1(E)&=E^2-E-1,\\
P_2(E)&=E^3-2E^2-2E+1,\\
P_3(E)&=E^4-3E^3-6E^2+3E+1,\\
P_4(E)&=E^5-5E^4-15E^3+15E^2+5E-1.
\end{aligned}
\]

The order is **at most** k+1: special seeds may annihilate some scalar modes, reducing the minimal recurrence order. This theorem holds on the stated recurrence class; it does not assert arbitrary sequences have such a finite root. For k fixed, each next product value is generated using integer-coefficient linear combinations of the previous k+1 product values, once initialized.

## 7. Independent exact verification

Two executable standard-library programs accompany this chapter:

- `test_native_fib_coordinates.py`: 7,220 checks of arbitrary signed Fibonacci-seed recurrence, 6,480 seed-normalization checks, 83,521 exact golden product/norm/inverse-shift checks, 14,641 independent matrix-product checks, 1,507 distinct primitive positive tree addresses, an exact Horner evaluation and explicit counterexamples to the incorrectly assumed identifications.
- `test_product_lineages.py`: independently constructs \(P_k\) by multiplying golden-pair root factors for k=1,…,6 and verifies the resulting **integer coefficient recurrences** on 45 varied k-tuple seed sets each, for 4,185 checked placements; independently checks the two-factor theorem on 6,561 ordinary-integer seed quadruples and verifies the named user's two-seed golden-valued example.
- `test_quaternion_product_lineages.py`: independently generates genuinely noncommuting integer-quaternion Fibonacci Strings and evaluates pointwise **ordered** products of k=2,3,4 factors. The exact respective recurrence operators passed 900, 800, and 700 separate placements (2,400 total); an explicit `ij≠ji` control verifies that these are not disguised commutative scalars.

The integer-root coefficient lists from low to high degree are:

| Number of input Strings | Coefficients (constant first) |
|---:|---|
| 1 | −1, −1, 1 |
| 2 | 1, −2, −2, 1 |
| 3 | 1, 3, −6, −3, 1 |
| 4 | −1, 5, 15, −15, −5, 1 |
| 5 | −1, −8, 40, 60, −40, −8, 1 |
| 6 | 1, −13, −104, 260, 260, −104, −13, 1 |

All tests were run using exact Python integers, no floating point; the two actual stdout logs and SHA-256 fingerprints are included. Mathematical proofs of the identities are given above. **Counterexample check:** \(S_{n+1}=\varphi S_n\) fails for unequal seeds; positive primitive tree coordinates do not remain primitive under arbitrary golden multiplication; evaluation of a general polynomial at \(\varphi\) loses a multiple of \(X^2-X-1\). These are explicit limits, not repaired by redefining the original concepts.

## 8. Next native mathematics

The natural next layer is a comparative-operator grammar that closes under addition, pointwise multiplication, constant-coefficient golden scaling and inversion where defined. Track each operator's minimal recurrence polynomial, native initial-register count, full ancestry, and exact loss-of-information conditions. Then test quaternion-valued recurrence products, ordered noncommutative commutators, and the actual icosian carrier actions separately. Do not identify a chosen recurrence operator with the author's true h30 four-clock architecture without deriving that correspondence.