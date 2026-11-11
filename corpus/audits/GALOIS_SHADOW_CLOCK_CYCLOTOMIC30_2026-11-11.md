# Galois-paired native clock spectra: exact factorization of the 30th cyclotomic polynomial

**2026-11-11 — independent native mathematics audit.** The word *shadow* means coefficientwise field conjugation; no physical shadow-clock circuit is asserted to have been synthesized.

## Provenance

The literal RTL clock is in `KromeMint/prime-framework/Compute Model/Architecture/Emulation/rtl/golden_tick.sv`. Its left/right generators are the dyadic golden quaternions

\[
g_5=\tfrac12(-\varphi,-1,1-\varphi,0),\quad
g_6=\tfrac12(1,-\varphi,0,1-\varphi).
\]
The clock is the real 4×4 linear map `C(q)=g5 q g6`.

Exact verification: `verification/clock_galois_cyclotomic30_exact.py` and its independent symbolic matrix reconstruction. Companion proof: `corpus/audits/CLOCK_INVARIANT_TWO_PLANES_AND_GOLDEN_QUARTIC_2026-11-11.md`. All exact calculations occur over `Q(phi)`, with algebraic square roots required only to resolve individual real invariant planes.

## The original clock's characteristic polynomial

The native matrix's characteristic polynomial is

\[
\boxed{f(x)=\det(xI-C)=x^4+\varphi(x^3+x^2+x)+1.}
\]

It has four primitive 30th roots `zeta30^7, zeta30^-7, zeta30^13, zeta30^-13`, corresponding to real invariant-plane angles `84°` and `156°`. These assignments can be proved by the native quaternion scalar/vector decomposition and exact cosine-trace identities.

## Golden field conjugation and its complementary clock

Apply the unique nontrivial field automorphism `sigma: phi -> 1-phi` to **every** coefficient of the 4×4 clock matrix, giving `C^sigma`. Because matrix multiplication has rational integral structure constants, `(C^n)^sigma=(C^sigma)^n`. Therefore `(C^sigma)^15=-I`, `(C^sigma)^30=I`; the antipodal half-period and full period persist exactly.

The characteristic polynomial transforms coefficientwise:

\[
\boxed{f^\sigma(x)=x^4+(1-\varphi)(x^3+x^2+x)+1.}
\]

Its primitive 30th roots are `zeta30^±1` and `zeta30^±11`, giving two-plane angles `12°` and `132°`.

Set `T=x^3+x^2+x`. The entire factorization has a one-line golden proof:

\[
\begin{aligned}
f(x)f^\sigma(x)
&=(x^4+1+\varphi T)(x^4+1+(1-\varphi)T)\\
&=(x^4+1)^2+(x^4+1)T+\varphi(1-\varphi)T^2\\
&=(x^4+1)^2+(x^4+1)T-T^2\\
&=\boxed{x^8+x^7-x^5-x^4-x^3+x+1}\\
&=\Phi_{30}(x).
\end{aligned}
\]

Here `phi+(1-phi)=1` and `phi(1-phi)=-1` follow solely from `phi²=phi+1`.

## Irreducibility and a representation-theoretic distinction

The primitive 30th cyclotomic field `Q(zeta30)` has degree `phi_Euler(30)=8` over the rationals, and contains `Q(sqrt5)=Q(phi)`. Hence its degree over `Q(phi)` is four. The polynomial `f` has a primitive 30th root and degree four, so it is **irreducible over `Q(phi)`**. The Galois-conjugate `f^sigma` is likewise irreducible.

This has an important consequence: although the 4D clock admits two invariant real planes, the clock's native 4D module is **irreducible over the golden field `Q(phi)`**. The two real planes cannot each be represented as an independent invariant 2D `Q(phi)`-subspace.

The plane projectors in the companion proof use the exact derived radical `sqrt(3(3-phi))`. Its field norm under `sigma` is

\[
N_{\mathbb Q(\varphi)/\mathbb Q}(3(3-\varphi))
=3(3-\varphi)\cdot3(2+\varphi)=45.
\]

Since 45 is not a square in `Q`, the radical is not in `Q(phi)`. This explains algebraically **why the real plane splitting needs an exact extension even though the full clock's native coefficients remain golden**. Nothing here requires changing the implemented arithmetic.

## Meaning for the carrier/shadow program

The Galois shadow was previously shown to transform native 600-cell nearest edges into another intrinsic adjacency class. This result is an independent *spectral* operation: golden conjugation exchanges the original and complementary primitive-thirtieth-root clock spectra.

Do not confuse either result with an assumption that `sigma` is the antipodal involution or that a shadow edge is an original adjacency edge. The maps are separate; their exact relationships follow from the golden field structure.

No borrowed physical scale, coupling, normalization, measurement law or fitted eigenvalue was used.

**Status:** an exact algebraic identity, verified from the specified clock coefficients. No claim that the shadow clock has been independently implemented or measured in silicon.
