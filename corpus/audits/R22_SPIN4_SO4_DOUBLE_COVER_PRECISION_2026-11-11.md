# R22 group-versus-algebra precision: the intrinsic Spin(4) double cover

**2026-11-11 | source reconciliation, not a new physical postulate.**

**Source:** V7 PrimeFramework Proof Ladder, rung R22 (`KromeMint/prime-framework/_sidecars/The Seven Books/The Work/Old Data For Reference/CurrentNewTheoryV_7(Dynamo)/C-PrimeFramework_ProofLadder.docx.md`). It uses the schematic expression `su(2)_L × su(2)_R = SO(4)`. The intended 3+3-dimensional decomposition is correct, but the displayed equality mixes Lie algebra and Lie group notation and overlooks the very sign cover that IAM's native clocks preserve.

Let `Sp(1)={q in H: q conj(q)=1}` be the unit quaternions (isomorphic to `SU(2)`). Define

\[
\pi:Sp(1)\times Sp(1)\to SO(4),
\qquad \pi(a,b)(q)=a q b^{-1}.
\]

This is a group homomorphism, since `pi(a,b)pi(c,d)=pi(ac,bd)` (left and right factors commute as operators). Its kernel consists precisely of `(1,1)` and `(-1,-1)`: if `a q b^{-1}=q` for all `q`, taking `q=1` gives `a=b`; then `a` commutes with all quaternions so is real; unit real quaternions are `±1`.

The differential at the identity is injective from the six-dimensional Lie algebra `ImH ⊕ ImH` into `so(4)`, which is also six-dimensional. Thus the image has full Lie algebra; by connectedness of `SO(4)` it is surjective. Therefore

\[
\boxed{Spin(4)\cong SU(2)_L\times SU(2)_R,\quad
 SO(4)\cong\frac{SU(2)_L\times SU(2)_R}{\{(1,1),(-1,-1)\}}.}
\]

At the infinitesimal level the correct relationship is

\[
\boxed{so(4)\cong su(2)_L\oplus su(2)_R.}
\]

The project's `C=L_g5 R_g6` uses `R_b` rather than `R_{b^{-1}}`, which changes the right-factor group-parameter convention but **not** the quotient/kernel or the two commuting three-dimensional Lie-algebra summands.

### Internal compatibility check

There are **two related but distinct central quotients** here. The Spin(4)→SO(4) kernel is the diagonal pair `{(1,1),(-1,-1)}`, which acts as `+I` on quaternions. The adjoint/two-form action of **SO(4)** has its own kernel `{+I,-I}`. In particular, `(-1,+1)` in `Spin(4)` maps to `-I` in `SO(4)` (not to the identity), but becomes invisible when acting on bilinear two-forms. It is **this second quotient**, not the diagonal Spin(4) kernel, that explains why the sign-bearing quaternion clock has `C^15=-I` and order 30 while its bivector action has order 15.

**Disposition:** correct a shorthand identity in R22; retain its genuine mathematical `3+3` decomposition. This isn't an extra axiom or an unexplained physical degree of freedom. The author's original Proof Ladder is not overwritten.
