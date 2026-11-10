# Book I — String Mathematics: reconstructed mathematical foundations

**Edition:** IAM foundational reconstruction, 2026-11-10.  
**Status:** first recovered mathematical chapter, **not** a declaration that the historical books have been exhaustively consolidated. The general definitions below are reconstructed from String Mathematics v4 and its v5 extension, not merely from finite-difference calculus.

## I. Prime Strings: general recursive construction

Let `X` be a set, let `f:X→X` be a function, and choose a seed `s∈X`. The **Prime String** of the data `(s,f)` is the indexed sequence `P_n=f^n(s)`, for `n=0,1,2,…`; thus

```
P_0=s;  P_{n+1}=f(P_n).
```

The familiar natural-number Prime String is the instance `X=N₀`, `s=0`, `f(x)=x+1`, for which `P_n=n`.

**Uniqueness proof.** Given `s,f`, the zeroth value is prescribed. Suppose `P_n` is unique. Then `P_{n+1}=f(P_n)` is unique. Induction determines every value. The sequence need not be injective, monotonic, polynomial, or numerical in the general definition.

The historical use of the word *Prime* names this recursive foundational string; it should not silently be replaced by a statement solely about number-theoretic prime integers.

## II. Base Strings

Let `b_k:X→Y` be a chosen **base operation of order k**. The Base String is `B^{k|f}_n=b_k(P_n)`.

For numerical `X=Y`, the standard power base takes `b_k(x)=x^k`. When `P_n=n`, this becomes `B_n^{k|f}=n^k`. The power base is one instance; it is **not** the definition of every Base String.

## III. Substring lineages: direct and comparative constructions

A substring is generated from a parent string using an explicitly named rule. The lineage depth `j` counts generations of descendants, not necessarily forward differences.

### Direct substrings
Given a unary map `g:Y→Z` and a parent `S`:
```
D_g(S)_n = g(S_n).
```
Identity, negation, squaring and absolute value are examples when the codomain supports them. A direct child does not require a second sample.

### Comparative substrings
Given `h:Y×Y→Z`:
```
C_h(S)_n = h(S_n,S_{n+1}).
```
When defined, `h(a,b)=b−a` gives the ordinary forward-difference child; `a+b`, `ab`, and `b/a` give distinct lineages. The original framework also allows comparisons of more than two samples.

### Comparative split substrings
A comparison may return a structured pair rather than a single combined scalar: e.g. for real nonzero difference `d=b−a`, the pair `(sgn(d),|d|)`; the zero case requires a separately specified sign convention. This retains direction and magnitude independently. The reverse reconstruction `d=sgn(d)|d|` requires the associated conventions and cannot be silently applied to arbitrary split comparators.

**Scope:** none of the finite-difference root theorems below are claimed for arbitrary `g` or `h`.

## IV. Finite-difference lineage

Let `R` be a commutative ring, and `S:N₀→R`. Define `ΔS(n)=S(n+1)−S(n)`, `Δ⁰S=S`, `Δ^{j+1}S=Δ(Δ^j S)`.

For each `j≥0`:
```
ΔʲS(n) = Σ[r=0..j] (-1)^(j-r) C(j,r) S(n+r).
```

**Induction proof.** The case `j=0` is immediate. Assume the formula at `j`. Apply `Δ` by evaluating at `n+1` and subtracting the value at `n`. Relabel the first sum and combine adjacent coefficients via Pascal's rule `C(j,r-1)+C(j,r)=C(j+1,r)`. The alternating signs give the formula at `j+1`.

This proof also holds for strings in any abelian group, using repeated integer addition, including quaternion-valued strings under their additive structure.

## V. Root, terminator and ghost strings for a power base

Consider the **specific** standard sequence `P_n=n`, the power base `B_n=n^k`, and the difference comparator `Δ`.

For integer `k≥0`:
```
Δᵏ(nᵏ)=k!,
Δᵏ⁺¹(nᵏ)=0,
Δᵏ⁺ʳ(nᵏ)=0  (r≥1).
```

**Proof.** For any polynomial `p(n)=a_dn^d+…` with `d≥1`, `p(n+1)−p(n)` is of degree `d−1` and leading coefficient `da_d` by the binomial theorem. Repeating from `n^k` yields `k!` after `k` steps; the next step differences a constant to zero, and zero remains zero. For `k=0` the base is already constant `1=0!`.

In the historical nomenclature the constant `k`th-difference descendant is the **Root String**; the next zero descendant is its **Terminator**, and later zero descendants are **Ghost Strings**.

For `k=3`:
```
B³(n)    = n³
ΔB³(n)   = 3n²+3n+1
Δ²B³(n)  = 6n+6
Δ³B³(n)  = 6
Δ⁴B³(n)  = 0.
```

The formulas above start at index `n=0`. Reindexing to `n=1` changes displayed formulas, not the root/terminator theorem.

## VI. Reconstruction from difference data

Let `p` be a polynomial of degree at most `d` over a characteristic-zero field. Then for all nonnegative integers `n`:
```
p(n)=Σ[k=0..d] C(n,k) Δᵏp(0).
```

**Proof.** The binomial polynomial basis obeys `Δ C(n,k)=C(n,k−1)` for `k≥1` and zero for `k=0`. The right side has the same iterated difference values at zero as `p` through degree `d`. Their difference is a degree-at-most-`d` polynomial with vanishing Newton coefficients; it is zero.

**Boundary:** no finite prefix determines a unique infinite continuation absent a degree restriction or another hypothesis.

## VII. Quaternion-valued strings and ordered computation

A quaternion sequence `q_n=w_n+x_ni+y_nj+z_nk` supports all additive difference identities above, component by component.

But product lineage is ordered:

```
q_n q_{n+1} ≠ q_{n+1} q_n  (in general),
overline(pq)=overline(q) overline(p),
(pq)⁻¹=q⁻¹p⁻¹  (for p,q nonzero).
```

**Conjugation is not string reversal**. Reversing a string and conjugating its elements are different operations; for ordered products both may appear together because quaternion conjugation is an anti-automorphism. The norm `N(q)=q q̄` is multiplicative and positive for nonzero real quaternions.

The historical v5 source separately proposes four choices for what the quaternion scalar component represents: local value, reconstruction/boundary seed, root/structural invariant, or a derived quantity. These are distinct models and must remain explicit until a selection theorem or operational criterion exists.

The v6 source studies a specific order-six action `T(q)=g₆q` with `g₆=(1−i−j−k)/2`. From unit norm, `N(Tq)=N(q)`; because `g₆³=−1`, `T³(q)=−q`, `T⁶(q)=q`. These are consequences of the chosen generator. Whether the general three-order substring calculus selects this particular generator uniquely remains a distinct derivation to establish.

## VIII. Dependency spine and work remaining

1. Recover general recursion and comparator operators before specializing to differences.
2. Distinguish the finite-difference factorial theorem from proposed general string relations.
3. Reconstruct v5's full scalar-placement cases and v6's transformation experiments in full, with original tables and counterexamples.
4. Reconcile ratio lineage, tuned comparisons, number-without-base, sum/product and digit-set modules from the separate historical mathematics repository.
5. Derive the bridge from string operators to golden/icosian quaternion algebra; do not assume a mapping solely because they share a three-order or six-order pattern.
6. Proceed to the 600-cell and field equations only with explicitly identified mathematical dependencies.

**Historical source paths:** `Compute Model/String Mathematics/String_Mathematics_Foundations_v4.docx`, `String_Mathematics_Foundations_and_Quaternion_Transform_v5.docx`, `..._v6.docx`. Source-text transcriptions are preserved separately and are not replaced by this manuscript.
