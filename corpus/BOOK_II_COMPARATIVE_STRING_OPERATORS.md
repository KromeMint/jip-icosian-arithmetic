> [!IMPORTANT]
> **RESTORED FULL MATHEMATICS — REPLAY STATUS 2026-11-16.** The historical complete Book II below has been recovered verbatim except for this provenance header. Independent finite proofs for golden arithmetic, String recurrences, quaternion ordered differences, and the expanded exact String proof program passed on the clean branch. The full range of its abstract generality and physics bridges is **not** thereby certified. See [the rebuild ledger](../REBUILD_EVIDENCE_AND_STATUS.md) and the independent executable scripts. No historical PASS caption is accepted without a corresponding run.

---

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

---

# Part II — Complete proof obligations: Prime / Base / Fibonacci / Golden / Comparative Strings

**Publication note (2026-11-11):** These are mathematical derivations, not a declaration that every historical assertion is proved. They are an integral continuation of Part I above. The supplied `verify_string_proof_expansion.py` provides independent finite integer/golden/quaternion witnesses. The phrase **proved** applies to the exact hypotheses of each theorem. Distinctions involving measured silicon, physical field interpretation, or the historical 1080-tick clocks remain open.

## P-I.1. The Prime→Base→Substring dependency cannot be reversed without information

**Definition.** A Prime String is the data `(X,p_0,f)` with `p_{n+1}=f(p_n)`. A Base String is `(Y,b,p)` with `B_n=b(p_n)`. For an ordered comparator `h:Y^m→Z`, the comparison String is `C_h(B)_n=h(B_n,...,B_{n+m-1})`.

**Theorem.** Given the complete Prime data, base map and comparator, the child String is uniquely determined. The reverse inference is generally impossible even from the entire infinite child String.

**Proof.** Induction on `n` determines `p_n`; pointwise evaluation determines `B_n`; and evaluating `h` on each specified window determines `C_h(B)_n`. For the converse, take two different seeds for the rule `f(x)=x+1`, namely 0 and 7. Under a constant base map `b(x)=1`, both produce the same infinite Base String and all its comparisons, although the two Prime Strings differ. Even with the identity base, comparing by ordinary differences produces the same constant child `1` for both. Therefore a comparison alone need not retain the seed, base or initial anchor. ∎

For standard `p_n=n`, power base `B_n=n^k`, and `Δ=E-I`, Pascal's identity yields

`Δ^j B_n=Σ_{r=0}^j (-1)^{j-r} C(j,r)(n+r)^k`.

Expanding the highest-degree terms shows `Δ^k B_n=k!`, `Δ^{k+1}B_n=0`; by the shift identity `Δ C(n,j)=C(n,j-1)`, the exact inverse is

`B_n=Σ_{j=0}^k C(n,j)(Δ^jB)_0`.

**Minimality (with hypotheses).** On the vector space of polynomials of degree at most `k` over a characteristic-zero field, dimension is `k+1`. The linear map to the `k+1` left-edge differences is triangular with diagonal 1 in the Newton basis, so is invertible. No *linear* encoding into fewer than `k+1` field components can be injective on that entire vector space. This does not assert a minimum bit count for arbitrary non-linear encodings or finite subsets.

## P-I.2. Golden numbers are exact two-lane coordinates, not arbitrary scale-free fractions

Start with `φ²=φ+1` and `R=Z[φ]`. Every `x=a+bφ` is unique because the quadratic polynomial has no rational root. Expanding `(a+bφ)(c+dφ)` and replacing `φ²` gives

`[a,b][c,d]=[ac+bd,ad+bc+bd]`.

Therefore multiplying by `φ=[0,1]` gives `T[a,b]=[b,a+b]`. The inverse of `T` is `[a,b]→[b-a,a]`, since applying the forward rule to this pair returns `[a,b]`. The matrix `[[0,1],[1,1]]` has determinant `−1`, so the transformation is bijective on `Z²` with no field inversion.

Set `ψ=1−φ`. The ring automorphism `σ(a+bφ)=(a+b)−bφ` follows by applying `σ` to the defining identity. Then

`N_G(a+bφ)=(a+bφ)(a+bψ)=a²+ab−b²`.

Since `N_G(xy)=N_G(x)N_G(y)`, a unit of `R` has norm ±1. Conversely when the norm is ±1, `x⁻¹=±σ(x)∈R`. Thus **being nonzero is not enough for an inverse to remain in the native integer-pair ring**. For example, `[2,0]⁻¹=[1/2,0]∉R`. A dyadic scale ledger can represent this example, but not a general rational denominator without extending the declared coefficient type.

## P-I.3. Fibonacci powers, seeded coordinate channels and the exact ratio gap

Define `F_0=0,F_1=1,F_{n+2}=F_{n+1}+F_n`. Both `[F_{n-1},F_n]` and `φ^n` equal `[1,0]` at `n=0` if `F_{−1}=1`, and obey the same `T` update; by induction

`φ^n=F_{n-1}+F_nφ` for all integers `n≥0` with backwards-extended Fibonacci indices.

The *tagged seeded Fibonacci String* `S_n=bF_{n-2}+aF_{n-1}φ` has `S_2=aφ,S_3=b+aφ` and the same additive Fibonacci recurrence, since each scalar Fibonacci coefficient does. It is a φ-multiplication orbit only under the additional condition `S_3=φS_2` (equivalently `b=a` for scalar seeds in the stated convention); the two recurrences then give the full orbit by induction. Thus the two-seed expression, its componentwise seed normalization, and ordinary quotient by a golden scalar are separate operations. **Counterexample:** `a=2,b=3` gives `S_3=3+2φ`, `S_4=3+4φ`, while `φS_3=2+5φ`.

Write `ψ=1−φ=−φ⁻¹`. Since `F_n=(φ^n−ψ^n)/(φ−ψ)`, compute

`F_{n+1}−φF_n=[φ^{n+1}−ψ^{n+1}−φ(φ^n−ψ^n)]/(φ−ψ)=ψ^n`.

Hence for `n≥1`, `F_{n+1}/F_n−φ=ψ^n/F_n=(-1)^n/(φ^n F_n)`, which is nonzero at every finite index. In particular the ordinary ratio lineage does not terminate. Expanding the golden characteristic residual and applying Cassini gives

`(F_{n+1}/F_n)^2−F_{n+1}/F_n−1=(F_{n+1}F_{n-1}−F_n²)/F_n²=(-1)^n/F_n²`.

**Cassini proof without Binet:** the determinant of adjacent state columns `[(F_n,F_{n+1}),(F_{n+1},F_{n+2})]` is multiplied by `det T=−1` at every step. The initial determinant at `n=0` is `F_0F_2−F_1²=−1`; therefore `F_nF_{n+2}−F_{n+1}²=(-1)^{n+1}`, which is Cassini after reindexing. ∎

## P-I.4. Why the integer-only k-factor theorem also holds for ordered quaternion products

Let `A` be **any associative ring** with integer scalars central, not assumed commutative. Suppose independently seeded factors satisfy `x^{(i)}_{n+2}=x^{(i)}_{n+1}+x^{(i)}_n`, and set the **ordered pointwise product**

`z_n=x^{(1)}_n x^{(2)}_n ... x^{(k)}_n`.

**Step 1 (scalar advance).** For all `m≥1`,

`x^{(i)}_{n+m}=F_{m-1}x^{(i)}_n+F_m x^{(i)}_{n+1}`.

Base `m=1` is immediate; summing the two previous instances proves the induction step.

**Step 2 (order-preserving multilinear expansion).** For each `0≤j≤k`, let

`W_j(n)=Σ_{S⊆{1,...,k}, |S|=j} Π_{i=1}^k x^{(i)}_{n+1_{i∈S}}`.

The product `Π` is explicitly in the original factor order `i=1,...,k`, irrespective of the subset. Distributivity and the centrality of the Fibonacci integers, with no factor swaps, give

`z_{n+m}=Σ_{j=0}^k F_{m-1}^{k-j}F_m^j W_j(n)`.

**Step 3 (integer symmetric-power matrix).** Let `u_m=F_{m-1},v_m=F_m`; its step is `(u,v)→(v,u+v)`. The vector of all degree-`k` monomials `u^{k-j}v^j`, `j=0,...,k`, advances by an **integer (k+1)×(k+1) matrix** `S_k`. Indeed the `j`th new monomial is

`v^{k-j}(u+v)^j=Σ_{r=0}^j C(j,r)u^r v^{k-r}`.

Thus in the ascending `u^{k-l}v^l` basis, `(S_k)_{j,l}=C(j,k-l)` when `0≤k-l≤j`, and 0 otherwise (rows indexed by output monomials, columns by prior monomials). The formula is integer-only, with no golden roots or division.

**Step 4 (characteristic polynomial).** Every component of the degree-`k` monomial vector is annihilated by `C_k(E)=det(EI−S_k)` by Cayley–Hamilton. Each fixed ordered sum `z_{n+m}` in Step 2 is a constant ring-valued linear combination of those scalar monomial components; therefore `C_k(E)z=0`. This proves the general theorem over an associative noncommutative ring. ∎

**Independent closed form.** The two characteristic roots of `T` are `φ,ψ`. The `k+1` scalar symmetric-power modes are `φ^{k-j}ψ^j`, `j=0,...,k`. Pairing `j` with `k-j` gives an integer quadratic

`X²−(-1)^j L_{k-2j}X+(-1)^k`,

where `L_0=2,L_1=1,L_{n+2}=L_{n+1}+L_n`, and an even `k` adds the middle factor `X−(-1)^{k/2}`. This second route establishes that all coefficients of `C_k` are integers and independently matches the matrix determinant. The golden-root route is a proof device; actual recurrence compilation can use the integer matrix or Lucas factors.

**Initial state bound.** The monic polynomial has degree `k+1`, so any `k+1` consecutive values of `z` determine its future. This is an upper bound on minimal recurrence order, not a claim that arbitrary seed choices achieve it. For `x_n=φ^n,y_n=ψ^n`, their product is exactly `(-1)^n`, needing only `E+1`. Conversely for `z_n=F_n^k`, every distinct scalar mode occurs with nonzero binomial coefficient in the Binet expansion and is linearly independent under shifts. Hence its minimal recurrence order is **exactly** `k+1` over characteristic-zero fields.

## P-I.5. Polynomial trajectories: why the order increases by a repeated factor

For a scalar mode `r≠0` and polynomial `g(n)` of degree `d`, compute

`(E-r)[g(n)r^n]=r^{n+1}(g(n+1)−g(n))=r^{n+1}Δg(n)`.

Inductively `(E-r)^{d+1}(g(n)r^n)=0` while `(E-r)^d(g(n)r^n)≠0`. For a distinct `s≠r`, `(E-s)[g(n)r^n]=r^n[(r-s)g(n)+rΔg(n)]`: the degree remains `d` and the leading coefficient is multiplied by `r-s`. Therefore annihilating a sum of distinct nonzero modes with nonzero degree-`d` amplitudes requires **each** factor `(E-r_j)^{d+1}`.

Take `g(n)F_n^k`, `g≠0`, `k≥1`. Its `k+1` modes are all distinct and have nonzero amplitudes. The exact minimal annihilator over the splitting field is `C_k(E)^{d+1}`, order `(k+1)(d+1)`. In particular the diagonal of `A(s,n)=sF_n`, namely `D_n=nF_n`, has `k=1,d=1`, so order **four** and

`D_{n+4}-2D_{n+3}-D_{n+2}+2D_{n+1}+D_n=0`.

The standard forward difference `Δ` commutes with `C_k(E)` but need not preserve minimal order: if a mode `r=1` occurs as a constant, `(E-1)` removes it. For example `F_n^4` has a nonzero constant mode and a five-stage generic recurrence; the first ordinary difference has minimal order four but continues nonzero. Thus a shortened *recurrence* is not a terminating ordinary-difference tree.

## P-I.6. Explicit ordered quaternion Cassini theorem and the sign convention

For fixed quaternions `A,B` over central `Z[φ]`, define `X_n=A F_{n-1}+B F_n`. Then

`[X_n,X_{n+1}]=[A,B](F_{n-1}F_{n+1}−F_n²)=(-1)^n[A,B]`.

**Expansion:** terms involving `[A,A]` and `[B,B]` vanish. The two cross terms are `AB F_{n-1}F_{n+1}` and `BA F_n²` minus their reversed counterparts, leaving `[A,B]` times Cassini's integer determinant. The product order `AB` versus `BA` is never dropped. The oscillating bracket has the one-stage annihilator `(E+1)`, provided `[A,B]≠0`. With `[A,B]=0`, it is identically zero. This distinction prevents using the generic cubic product annihilator as an unjustified *minimal* commutator recurrence.

## P-I.7. Complete return and nonclosure boundaries

`φ^{F_n}` satisfies the **multiplicative** Fibonacci rule `Q_{n+2}=Q_{n+1}Q_n` by adding exponents. It has no nonzero constant-coefficient linear recurrence over `C`: as `F_n` grows exponentially, `φ^{F_n}` grows faster than every exponential `M^n`, whereas a finite constant-matrix companion recurrence is bounded in norm by `C M^n` for some finite `C,M`. By contrast, a 2I-valued Fibonacci word is a permutation on a finite pair-state space, so it is periodic and obeys `E^L−1` for its **sample-valued** sequence; that does not make the word law additive.

In a prime-seed recursion `P_{n+1}=P_n²`, even the scalar values grow too rapidly for a nonzero constant-coefficient linear annihilator, illustrating why **not every Prime String is C-finite**. Nor can an arbitrary reciprocal of a C-finite String be presumed C-finite: e.g. `s_n=n+1` is C-finite, but `1/(n+1)` cannot obey a nonzero constant-coefficient linear recurrence over characteristic zero (its ordinary generating function contains a logarithm, whereas a C-finite sequence has a rational generating function). Reciprocals require a declared domain and a new proof.

**Representation warning:** Galois `σ`, pair multiplication `T`, quaternion inversion, antipode `q→−q`, and String index shift `E` are different maps. No one is an implementation of another without a proved intertwiner. Signed-digit normalization, exact dyadic scale, injected residual history, and bit-width overflow are independent issues.

## P-I.8. Typed compiler certificate to accompany every claim

A compiled String operator must record (i) Prime seed and rule, (ii) Base operation and declared ring or module, (iii) ordered comparator and arity, (iv) annihilator polynomial or nonlinear transition proof, (v) left/right product convention and centrality assumptions, (vi) enough initial anchors, (vii) any time-indexed transporter and residual records, (viii) sign, primitive coordinate content and dyadic scale when applicable, and (ix) whether recurrence order is an upper bound or proved minimal. A mathematical operator identity by itself provides **no routed LUT, FF, timing or power result**. All hardware claims require matched implementation, simulation, synthesis and routed measurement.
