Book II: full native comparator mathematics used to formulate a potential exact validity/residual test on directed icosian histories, without assuming physical storage semantics.

# Native error signatures of tuned and golden string comparisons

**Claims:** IAM-ES-001 through IAM-ES-005. **Mathematical edition:** 2026-11-10. This chapter reconstructs the historical signed-binomial damage wedge of String Mathematics and derives a second exact signature for the golden edge recurrence. It uses no probabilistic noise model, normalization, imported mass/energy laws or external field equation.

## 1. Exact tuned-difference wedge (IAM-ES-001)

Let `E` be the forward shift on a two-sided string over an additive abelian group with scalar action from `Z[φ]`. Let `D_r=E-r`, where `r` is central. At a single index `m`, inject `ε`, so

```
e_n = ε if n=m, otherwise 0.
```

By the binomial theorem for commuting operators,

```
D_r^j = Σ_{k=0}^j C(j,k) (-r)^{j-k} E^k.
```

Thus
```
(D_r^j e)_n =
    C(j,m−n) (-r)^{j-(m-n)} ε       for m−j ≤ n ≤ m,
    0                               otherwise.
```

This is an exact `j+1`-position algebraic wedge when `r` and `ε` are nonzero in a domain. The leftmost coefficient at `n=m−j` is `ε`; the rightmost at `n=m` is `(-r)^jε`. Under `r=1`, the historical signed Pascal wedge is recovered exactly. For `r=φ`, every nonzero coefficient stays in the native golden ring.

**Domain cautions:** for `r=0`, cancellation, zero divisors or a finite observation window, the visible wedge may be shortened. A unique original error cannot be inferred from a partial signature without additional information.

## 2. Two-sided golden recurrence and its local residual (IAM-ES-002)

For the icosian continuation string `x_n` obeying
```
x_{n+1} = φx_n − x_{n-1},
```
define the local comparative residual

```
C_φ x_n = x_{n+1} − φx_n + x_{n-1}.
```

A clean sequence has `C_φ x_n=0` identically. Perturb one quaternion value `x_m↦x_m+ε` and leave the others unchanged. Linearity yields

```
(C_φ e)_{m−1} = ε,
(C_φ e)_m     = −φ ε,
(C_φ e)_{m+1} = ε,
(C_φ e)_n     = 0  otherwise.
```

**Proof:** at `n=m−1`, the injected term appears only as the forward value; at `n=m`, only as the central value with coefficient `−φ`; at `n=m+1`, only as the backward value. No other three-value window includes `m`.

This exact three-position signature is a mathematical corollary of the native edge recurrence and holds for real, golden, quaternion-component or general additive value strings when `φ` is central.

## 3. Ancestor/self/child form (IAM-ES-003)

The same zero residual can be written
```
x_{n−1}+x_n+x_{n+1}=φ²x_n
```
since `φ²−1=φ`. An injected error creates the **same** residual as in §2 when the left side is reduced by `φ²x_n`. Hence the ancestor/self/child sum is an equivalent arithmetic consistency witness, not an independent observation.

## 4. Exact locality, not universal error correction (IAM-ES-004)

Single-position perturbations are localized by the residual's three-index pattern. Multiple errors add linearly and may overlap:

```
C_φ(e+f)=C_φ e+C_φ f.
```

It is false that every nonzero error must be detected if only `C_φ` is inspected on an unrestricted bi-infinite string. A whole perturbation sequence satisfying the same homogeneous recurrence has `C_φ e=0` and is invisible to this residual. For a finite history with fixed, independently known anchors, the boundary conditions can remove that ambiguity; the exact assumptions must be specified.

This separates **local algebraic fault signatures** from an unjustified claim of detecting all possible corruption.

## 5. A useful bridge question (IAM-ES-005)

The arithmetic has now produced two different but compatible objects:

- `T`: an exact reversible continuation of valid directed 600-cell edges;
- `C_φ`: a three-value comparator whose kernel consists of continuation histories and whose image contains exact local perturbation signatures.

An independently verifiable registration model could define a valid history through `T` and a consistency measurement through `C_φ`. That remains a **definition of a candidate registered state and observable**, not a proof of a physical clock, force or information-processing architecture.

The next task is to test whether the residual's support and sign pattern behave coherently under orientation reversal `R`, five-step antipode and quaternion conjugation. These maps are not presumed interchangeable.
