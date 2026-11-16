# Clock-String theorem: the thirty-tick carrier has a native order-four Golden recurrence

**2026-11-11 · exact algebraic audit; no field equations imported.**

**Primary source:** `KromeMint/prime-framework/Compute Model/Architecture/Emulation/rtl/golden_tick.sv`. **Proof chain:** `corpus/audits/CLOCK_INVARIANT_TWO_PLANES_AND_GOLDEN_QUARTIC_2026-11-11.md`, `corpus/audits/GALOIS_SHADOW_CLOCK_CYCLOTOMIC30_2026-11-11.md`. **Verification program:** `verification/clock_string_order4_exact.py`.

## Native recurrence

The literally implemented two-sided quaternion clock `C=L_g5 R_g6` has exact characteristic polynomial

\[
f(x)=x^4+\varphi(x^3+x^2+x)+1.
\]

Cayley–Hamilton gives the matrix identity `f(C)=0`. Hence for **every initial state** `v in (Q(phi))^4` and every integer `n>=0`, the registered temporal String `q_n=C^n v` obeys

\[
\boxed{q_{n+4}=-\varphi(q_{n+3}+q_{n+2}+q_{n+1})-q_n.}
\]

All coefficients belong to the native Golden field, and the recurrence is **not** a fitted model of the clock. It is an exact linear identity of the original specified clock action. Equivalently, for the temporal shift operator `E`, `f(E)q=0`.

## Why order four is genuinely minimal

Let `K=Q(phi)`. The exact irreducible factorization `f(x) sigma(f)(x)=Phi_30(x)` shows that `f` is an irreducible quartic over `K`: `Q(zeta30)` has degree eight over `Q`, contains `K`, and hence has degree four over `K`. Its root `zeta30^7` satisfies `f`, making `f` its minimal polynomial over `K`.

Because the 4D `K[C]`-module has irreducible minimal polynomial `f`, the cyclic span of **any nonzero** initial `v` is a nonzero invariant subspace and therefore equals the entire four-dimensional space. Thus

\[
\boxed{\{v,Cv,C^2v,C^3v\}\text{ is a }K\text{-basis for every }v\ne0.}
\]

The four-term recurrence is not only sufficient but minimal over `K` for every nonzero state. This statement is about the algebraic state evolution, not an assertion that a given RTL data path stores four complete past states.

## Golden shadow and integral order-eight closure

Golden conjugation `sigma(phi)=1-phi` transforms the clock to `C^sigma` and the temporal recurrence to

\[
\boxed{
q^\sigma_{n+4}=-(1-\varphi)
(q^\sigma_{n+3}+q^\sigma_{n+2}+q^\sigma_{n+1})-q^\sigma_n.
}
\]

Multiplying the two monic recurrence polynomials gives

\[
\boxed{
f(E)f^\sigma(E)=\Phi_{30}(E)=
E^8+E^7-E^5-E^4-E^3+E+1.
}
\]

Thus **both** the native and shadow clock Strings also satisfy the common integer-coefficient order-eight recurrence, even though each has a strictly shorter order-four recurrence with Golden coefficients.

The integer recurrence explicitly reads

\[
\boxed{
q_{n+8}+q_{n+7}-q_{n+5}-q_{n+4}-q_{n+3}+q_{n+1}+q_n=0.
}
\]

This provides a direct, exact translation between Golden String evolution and a scalar recurrence over the integers, not by introducing an external bridge but by taking the field norm of the native characteristic polynomial.

## What this does and does not establish

* **Proved:** an exact order-four temporal String law for the specified clock, minimality for nonzero Golden quaternion states, conjugate shadow law, and a shared order-eight integral annihilator.
* **Already known separately:** the clock has signed order 30, with 15-step antipodal inversion, and the original/shadow carriers have different nearest-neighbor edge relations.
* **Not inferred:** that these temporal Strings are the user's finite-difference Base Strings, that each register stores eight String layers, or that this recurrence is a physical evolution equation for arbitrary payloads. The map's domain and purpose remain the specified quaternion clock action.
* **Engineering constraint:** minimal recurrence degree is not a bound on FPGA memory width, scheduling overhead, or arithmetic cost.

**Witness:** exact symbolic check of `f(C)=0` and `f^sigma(C^sigma)=0`, example nonzero-state Krylov determinants, and consecutive temporal recurrence identities. The analytic irreducibility proof extends the minimality result to all nonzero Golden states without enumerating them.
