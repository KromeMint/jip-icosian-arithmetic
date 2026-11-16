# Book II — Comparative String Operators (clean reconstruction, part I)

**Date:** 2026-11-16. **Status:** exact arithmetic and finite String witnesses reproduced. This chapter is new text rebuilt from definitions; later applications and completeness claims remain in the replay queue.

## I. Native values

Let φ satisfy φ²=φ+1, and let ψ=1-φ, so φ+ψ=1 and φψ=-1. The golden integer ring has ordered-pair values `[a,b]=a+bφ`, with

```
[a,b]+[c,d] = [a+c,b+d]
[a,b][c,d] = [ac+bd,ad+bc+bd].
Φ[a,b] = φ[a,b] = [b,a+b]
Φ^-1[a,b] = φ^-1[a,b] = [b-a,a].
σ[a,b] = [a+b,-b].
```

The field `Q(φ)` is required for division by general nonzero elements. Signed integer pairs are enough for the Fibonacci recurrence and all operators below when coefficients remain integral.

## II. Prime, Base, and differences

A **Prime String** is any registered recursively ordered list `p_0,p_1,...` with an explicit generation rule. The ordinary reference list is `p_n=n`; it is not the only admissible Prime String. A **Base String** `B_n=F(p_n)` uses a stated pointwise transformation `F`. For ordinary integer polynomial power bases `B_n=n^k`, the forward difference

```
(Δ B)_n = B_(n+1) - B_n
```

is iterated `k` times to the constant `k!`, once more to the zero terminator, and remains zero thereafter (ghosts). This follows from the binomial theorem: each difference lowers polynomial degree by one and multiplies the leading coefficient by its degree.

The anchor reconstruction for a polynomial `B` of degree at most `k` is

```
B_n = sum_(j=0)^k binom(n,j) (Δ^j B)_0,
```

where all constants and starting anchors must be defined. This is the finite Newton forward formula over the golden ring, not a presumption that arbitrary nonlinear processes have a finite terminator.

## III. Tuned comparative difference

Define `E` as forward shift and `D_r=E-r I`, so

```
(D_r s)_n=s_(n+1)-r s_n.
```

Scalar `r` must commute with the left-action's coefficient field for factorization. With the golden companions,

```
D_φ D_ψ=(E-φ I)(E-ψ I)
               =E²-(φ+ψ)E+φψ I
               =E²-E-I.
```

Consequently `D_φ D_ψ s=0` is exactly `s_(n+2)=s_(n+1)+s_n`, the Fibonacci recurrence with any chosen two initial seeds. This is a factorization of an integer recurrence through the native golden field; it is not a claim that all Fibonacci-like seeds are physically equivalent.

For `u_n=(n+1)φ^n`, direct substitution gives `D_φ u_n=φ^(n+1)` and `D_φ² u_n=0`. This example witnesses a double root in the shift operator without importing an analytic derivative.

## IV. Golden and Fibonacci power coefficient bridge

With `F_0=0, F_1=1`, induction on φ²=φ+1 gives

```
φ^n = F_n φ + F_(n-1)   (n>=1).
```

The map `[a,b] -> [b,a+b]` is therefore the two-lane Fibonacci shift. It is a native multiplication by φ requiring no general-purpose multiplier.

The conjugation σ exchanges φ and ψ and is distinct from quaternion conjugation. Its norm `N(x)=xσ(x)` is an integer and multiplicative.

## V. Ordered quaternion comparisons

Let sequences `p_n,q_n` take values in the associative quaternion algebra over `Q(φ)`. The pointwise ordered product `h_n=p_nq_n` obeys the **noncommutative** finite product difference:

```
Δ(pq)_n = (Δ p_n)q_n + p_(n+1)(Δ q_n).
```

Proof: expand the right-hand side as
`(p_(n+1)-p_n)q_n+p_(n+1)(q_(n+1)-q_n)`, cancel the middle terms, and obtain `p_(n+1)q_(n+1)-p_nq_n`. The relative order of factors cannot be exchanged.

Use the same Hamilton basis orientation as clean Book III, `ij=k`, `jk=i`, `ki=j`. A quaternion-value sequence may live in the full quaternion algebra and is not required to lie in the finite 120-point carrier set at each superposition or injection step.

## VI. Executable evidence, limits, and rebuild rule

- `verification/book1_golden_string_exact.py`: independent finite tests of φ/ψ arithmetic, norm and σ, finite difference roots, tuned recurrences, and noncommuting ordered quaternion product differences.
- `verification/verify_string_proof_expansion_2026-11-11.py`: additional exact checks of higher String identities, quaternion recurrences and finite 600-cell incidence products. The complete source was recovered unchanged from old-main Git blob `b5350fe55dffbf08beb91ce1c454dbc4c208b374`.
- Each verifier must be tied to an actual successful GitHub Actions workflow run. A passing finite test certifies its stated finite domain, **not** any untested extension to force laws, quantum probability or unrestricted strings.

**Still outstanding:** complete six-module original String course reconstruction, all comparative branch operators, global typed Nielsen/String holonomy, and physics coupling bridges. Those old results remain available in the preserved retirement snapshot and SHA-pinned replay inventory.
