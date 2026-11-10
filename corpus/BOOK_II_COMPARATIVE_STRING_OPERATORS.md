# Book II — Comparative String Operators and the Golden Recurrence

**IAM native mathematical reconstruction, 2026-11-10.** This chapter develops the documented difference, ratio, sum, product and tuned-comparison lineages and supplies an explicit algebraic bridge to golden arithmetic. The first part recovers the historical String Mathematics modules 2–6; the operator factorization in §VI is a fresh mathematical synthesis of their constructions, not a claim that earlier sources printed the same theorem in that form.

## I. General comparative operator

For a string `s:N₀→R` in a commutative ring, write `E s(n)=s(n+1)` for the shift operator. The difference and sum comparators are

```
Δ=(E−1),              Δs(n)=s(n+1)−s(n);
Σ=(E+1),              Σs(n)=s(n+1)+s(n).
```

The **tuned difference** at a fixed scalar `r∈R` is `D_r=(E−r)`; thus `D_rs(n)=s(n+1)−rs(n)`. It is a total operation wherever addition and multiplication in `R` are defined, including at zero-valued samples. This matters because the ratio comparator `s(n+1)/s(n)` is only defined when `s(n)` is invertible.

For `r=1`, `D_r=Δ`; for `r=−1`, `D_r=Σ`. These are *exact operator identities*, not empirical correspondences.

## II. Geometric and polynomial-geometric strings

Let `R` be a characteristic-zero field and choose `r≠0`. For the geometric sequence `s(n)=c r^n`,

```
D_r s(n)=c r^{n+1}−r c r^n=0.
```

For a polynomial `p` of degree `k`, set `s(n)=p(n)r^n`. Then

```
D_r s(n)=r^{n+1}[p(n+1)−p(n)]=r^{n+1}Δp(n).
```

Repeating gives the **tuned root identity**

```
D_r^j [p(n)r^n] = r^{n+j} Δ^j p(n).
```

**Proof.** The case `j=0` is immediate. Applying `D_r` to `r^{n+j}Δ^jp(n)` gives `r^{n+j+1}[Δ^jp(n+1)−Δ^jp(n)]`, which is `r^{n+j+1}Δ^{j+1}p(n)`. Induction completes the formula.

Consequently, `D_r^{k+1}s=0`. If `p(n)=a_kn^k+…`, the last nonzero root is

```
D_r^k s(n)=k! a_k r^{n+k}.
```

This is the general string-lineage result obscured if the foundation only teaches the special case `r=1`, `p(n)=n^k`.

If `r=0`, the expression `p(n)0^n` needs an explicit convention at `n=0` and the exact root identity cannot simply be copied without care.

## III. The recurrence comparator extends to more than two samples

For a monic polynomial `P(t)=t^d+c_{d-1}t^{d-1}+…+c_0`, define its string comparator by

```
P(E)s(n)=s(n+d)+c_{d-1}s(n+d−1)+…+c_0s(n).
```

It is a direct generalization of the two-sample tuned difference. Its zero string means precisely that the parent satisfies a linear recurrence with the indicated coefficients.

For the Fibonacci rule `F_{n+2}=F_{n+1}+F_n`,

```
(E²−E−1)F=0.
```

This three-sample comparator annihilates Fibonacci in one application, even though ordinary differences and ratios do not reach a zero or constant string in that way. This is exactly the comparison principle illustrated in String Mathematics Module 3.

## IV. Why the golden ratio is native to this recurrence

The characteristic polynomial of the Fibonacci comparator factors in `K=Q(√5)`:

```
t²−t−1=(t−φ)(t−ψ),
φ=(1+√5)/2,
ψ=(1−√5)/2=1−φ=−1/φ.
```

Thus the **operator identity**

```
E²−E−1=(E−φ)(E−ψ)=D_φ D_ψ=D_ψ D_φ
```

holds on `K`-valued strings. The factors commute because they are polynomials in the same shift `E` with central coefficients.

For any sequence of the form `s(n)=Aφ^n+Bψ^n`, the product annihilates it. Conversely, every `K`-valued sequence satisfying the recurrence is uniquely of this form after choosing `s(0),s(1)`, because `φ≠ψ` makes the two-by-two initial-value system invertible.

For the standard Fibonacci seeds `F_0=0, F_1=1`, solving yields

```
F_n=(φ^n−ψ^n)/(φ−ψ)=(φ^n−ψ^n)/√5.
```

**Derivation:** `A+B=0` and `Aφ+Bψ=1`; hence `A=1/(φ−ψ)`, `B=−A`.

This establishes a direct mathematical bridge between the Prime Framework string-recursion operators and golden arithmetic **without appealing to 600-cell node assignments or a physical field model**.

## V. The golden-pair arithmetic is a recurrence register

Write `x=a+bφ`, where `a,b∈Z`. Then

```
φ(a+bφ)=b+(a+b)φ.
```

In coefficient-pair form,

```
(a,b) → (b,a+b).
```

Thus one multiplication by `φ` applies the very same Fibonacci update to the coefficient pair.

Equivalently, its integer matrix is

```
M = [[0,1],[1,1]],
M²=M+I,
det M=−1.
```

The characteristic polynomial is `λ²−λ−1`, with eigenvalues `φ` and `ψ`. The Galois partner is not an optional numerical fudge factor: it is the second root/eigenmode of the same exact recurrence algebra.

This bridge is exact and does not require selecting a clock, orientation or physical register. It does not, by itself, determine a specific map from strings to particular 600-cell group elements; that later bridge remains to be derived.

## VI. Ratio, product and logarithmic comparison

For nonzero samples, the ratio comparator is `C_÷(a,b)=b/a`. The multiplicative analogue of the tuned difference can be written `C_r(a,b)=b/a^r` when powers and division are defined. On positive real inputs,

```
log(b/a)=log b−log a,
log(ab)=log a+log b,
log(b/a^r)=log b−r log a.
```

Hence a logarithm transforms ratio comparisons into differences, and product comparisons into sums. This is a conjugacy of operators on their **valid domains**, not an identity for zero, negative or noncommutative inputs without additional conventions. For a purely geometric `b=ra`, the tuned difference `b−ra=0` remains meaningful even at `a=0`, where the ratio is undefined.

The four elementary binary comparators are thus `b−a`, `a+b`, `b/a` and `ab`, linked by additive/multiplicative structure when the specified domains permit it.

## VII. Register encoding and the algebra of carrying

Choose radix `r≥2` and a finite (possibly signed) register `d=(d_0,…,d_m)`. Define its exact value

```
V_r(d)=Σ_{i=0}^m d_i r^i.
```

The evaluation map is additive:
`V_r(d+e)=V_r(d)+V_r(e)` for coefficient-wise addition; consequently it commutes with string differences `V_r(Δd)=ΔV_r(d)`. This is the exact algebraic content of the historical 'lineage commutes with encoding' result. Normalizing/borrowing digits changes the representation, not the evaluated number; whether bounded digits admit constant-depth conversion is an additional theorem with explicit digit and carry assumptions.

For symmetric finite signed digits `D={−a,…,+a}`, if `a≤r−1`, a finite register representing zero must have every digit zero: the highest nonzero digit has magnitude at least `r^p`, while the lower tail has magnitude at most `a(r^p−1)/(r−1)≤r^p−1`.

Module 6 supplies a specific bounded two-step local carry protocol. Under that protocol's choices `|c|≤1`, `|w|≤a−1`, the sufficient/required bounds are

```
(r+1)/2 ≤ a ≤ r−1,
```

and therefore `r≥3`; at `r=3`, `a=2`. This is a statement about the **specified local-carry protocol**, not a proof that no alternative binary hardware arithmetic can ever have bounded-depth additions.

## VIII. Quaternion boundary

The additive comparator `D_r` extends component-wise to quaternion-valued strings when `r` is central (e.g. a real or golden scalar). If `r` is a noncentral quaternion, the definitions `s(n+1)−rs(n)` and `s(n+1)−s(n)r` are generally different. Operator products also need order specified, so the commuting factorization in §IV cannot be copied to noncentral quaternion coefficients without additional proof.

## IX. Follow-on mathematical work

Recover all worked examples, negative tests and generalized comparator variants from the complete original Modules 1–6. Explicitly analyze difference/ratio partiality, factorized recurrence polynomials, variable coefficients, zero divisors, nonlinear/three-input comparators, and quaternion multiplication order. Then derive the exact step from this operator algebra to 2I and the 600-cell, without replacing proof by resemblance.

**Sources:** `KromeMint/Math/String Mathematics/Syllabus-Learning/module-1…module-6/*-source.md`; preserved original copies under `corpus/historical_transcriptions/string_mathematics/course_sources/`. All statements in §§IV–V are mathematical consequences explicitly derived here; their placement in this new book is original to this reconstruction.
