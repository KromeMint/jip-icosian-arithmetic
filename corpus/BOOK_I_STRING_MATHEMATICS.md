# Book I — String Mathematics: initial formal foundation

**Editorial status:** original exposition drafted from the previously discussed string framework; **NOT** yet the full unabridged transcription of the historical source corpus. This is a mathematically checkable starting point, pending source collation.

## I.1. Domain and string definition

Let `R` be a commutative ring, and let `f: N₀ → R` define an indexed string `S_f = (f(0),f(1),…)`. A finite observation window of length `m` is `S_f[m]=(f(0),…,f(m-1))`. For the most basic theorems, `R=Z`.

**Forward difference:**
```
(Δf)(n) = f(n+1) − f(n).
Δ⁰f = f,   Δᵏ⁺¹f = Δ(Δᵏf).
```
For finite windows, a difference shortens the window by one. Infinite strings do not need a terminal index.

**Base power string:** `B^d(n)=n^d` for integer `d≥0`. The `k`th substring is `ΔᵏB^d`. For `d≥1`, the `d`th substring is called the root string in the original terminology; `Δᵈ⁺¹B^d` is the zero terminator, and higher differences are ghost zero strings. The degree-zero case is constant from the start.

## I.2. Exact binomial representation

For all `k≥0` and `n≥0`,
```
Δᵏf(n) = Σ[j=0..k] (−1)^(k−j) C(k,j) f(n+j).
```
**Proof.** At `k=0` the sum equals `f(n)`. Assume it for `k`. Subtract the formula at `n` from that at `n+1`; shifting the first sum's index and applying Pascal's identity `C(k,j−1)+C(k,j)=C(k+1,j)` yields the formula for `k+1`. □

In particular, every finite-difference operator is an exact integer-linear combination of samples, without limits or approximation.

## I.3. Root/terminator theorem

For each integer `d≥0`,
```
Δᵈ(n^d) = d!    for all n≥0,
Δᵈ⁺¹(n^d) = 0   for all n≥0.
```
**Proof.** The binomial theorem gives `(n+1)^d−n^d = d n^(d−1) +` terms of degree at most `d−2`. Thus Δ lowers the degree of any nonconstant polynomial by exactly one, multiplying its leading coefficient by its old degree. Repeating `d` times gives constant `d(d−1)…1=d!`. The next difference of a constant is zero; subsequent differences remain zero. □

For example:
```
B³:   n³
ΔB³:  3n² + 3n + 1
Δ²B³: 6n + 6
Δ³B³: 6
Δ⁴B³: 0
```
These equations use zero-based indexing. If a historical string uses positions `1,2,…`, its displayed first-difference formulas shift. Both conventions must be preserved and converted explicitly during corpus collation.

## I.4. Newton reconstruction

Let `f` be a polynomial over a characteristic-zero field of degree at most `d`. Then
```
f(n) = Σ[k=0..d] C(n,k) Δᵏf(0)   (n∈N₀).
```
**Proof.** The falling-factorial basis `C(n,k)` obeys `Δ C(n,k)=C(n,k−1)` (with the `k=0` case giving 0). The right-hand polynomial has `k`th forward difference at zero equal to `Δᵏf(0)`. Its difference table matches that of `f` through degree `d`, hence both polynomials coincide. □

**Boundary:** finite data can be reconstructed uniquely only after a degree bound or another reconstruction hypothesis is supplied; otherwise infinitely many continuations fit a finite prefix.

## I.5. What does and does not extend immediately

The forward-difference and binomial identities extend componentwise to strings valued in any abelian group or module where the integer coefficients act. For quaternions, additive finite differences are unproblematic.

However, products of quaternion-valued strings live in a noncommutative algebra. Scalar polynomial identities and arbitrary reorderings of factors do **not** automatically transfer to quaternion products. Their ordering and multiplication convention are separate theorems to establish in later books.

## I.6. Open items for the unabridged edition
- Collate historically defined Prime String, Base String, Root String, Terminator and Ghost definitions against the original manuscript.
- Determine precise scope and definition of prime-related claims, including any finite versus infinite string distinctions.
- Preserve the full sequences, examples, formulas and proof attempts, including failed extensions to noninteger exponents.
- Reproduce source-specific string identities in native notation, with both indexing conventions tracked.
- Establish the bridge from discrete strings to golden algebra, quaternion strings, and then icosian geometry **without** assuming physical interpretation.
