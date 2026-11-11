# Book I — Complete native String Mathematics: Prime, Base, Fibonacci, golden and ordered comparative calculus

**Research installment, 2026-11-11. Status:** source-faithful terminology; new statements proved below; independent exact computational witnesses in `verify_unified_string_holonomy.py`; no change to historical sources, carrier, four-clock design, physical field equations or RTL. This chapter is independently readable and is intended to be reproduced in full, rather than linked by summary, in each mathematical corpus location. The companion **String Holonomy** chapter states the geometric/transport construction separately.

## 1. Historical nomenclature and dependencies — recover the whole instrument

These definitions follow the preserved *String Mathematics Modules 1–6*, `String_Mathematics_Foundations_v4`, and the separate v5/v6 quaternion studies. **Prime** names a generating String, not a set of prime integers.

1. **Prime String:** choose a set `X`, seed `s` and generator `f:X→X`; set `P_0=s`, `P_(n+1)=f(P_n)`. The regular whole-integer Prime String has `s=0`, `f(x)=x+1`, yielding `P_n=n`. An arbitrary Prime String need not be polynomial, linear or injective.
2. **Base String:** choose a pointwise base operation `b_k`; set `B_n^(k|f)=b_k(P_n)`. The standard power base `b_k(x)=x^k` on the regular Prime String gives `B_n^k=n^k`. Fibonacci power bases and golden-valued bases are *additional explicitly typed cases*, not replacements for this definition.
3. **Direct Substring:** unary rule `D_g(S)_n=g(S_n)`; no neighboring index is required.
4. **Comparative Substring:** rule `C_h(S)_n=h(S_n,S_(n+1),...)`. Difference `b-a`, sum `a+b`, ratio `b/a` and product `ab` are different comparators; higher-arity comparison is permitted.
5. **Comparative Split:** retain direction/sign and magnitude in separate channels when the domain has a specified order or sign convention. Retaining only `|b-a|` loses the direction; retaining signed difference plus one initial anchor reconstructs the parent. The ordering of golden numbers is inherited from their real embedding when needed; signs are not a universal sign homomorphism on quaternion `2I`.
6. **String Tree:** iterated descendants under a *named* comparator; depth means number of comparator applications. **Root String**, **Terminator** and **Ghost Strings** are defined relative to the chosen comparator. They are **not synonyms for an arbitrary recurrence annihilator**.
7. **Representation:** a positional register in radix `r` is an integer-coefficient list `(d_0,...,d_m)` evaluated by `V_r(d)=Σd_j r^j`. Signed digits and deferred carrying are representation operations, not automatically a claim about actual hardware cost.

For ordinary forward comparison write `(ES)_n=S_(n+1)`, `Δ=E-I`, `Σ=E+I`, `D_r=E-r` for central scalar `r`. The Fibonacci three-input comparison is `C_F(E)=E²-E-I`. In quaternion-valued Strings coefficients must remain central for these polynomial factorizations; all products of quaternion-valued inputs retain their given order.

**Exact boundary of the vocabulary:** Module 5 calls a constant product-lineage result `1` a *multiplicative* termination; Module 1 calls the all-zero difference child of a constant Root a Terminator. Their respective identity elements differ. Do not silently interchange them.

## 2. Polynomial Root theorem and exact ancestry reconstruction

For the regular Prime String `P_n=n`, define `B_n^k=n^k`, `k≥0`. Then

`Δ^k B_n^k=k!`, `Δ^(k+1) B_n^k=0` and every deeper descendant vanishes. These are **Root**, **Terminator**, and **Ghost** respectively for the ordinary-difference comparator.

**Proof:** `(n+1)^m-n^m` has degree `m-1` and leading coefficient `m`, by expanding the binomial. Starting from leading coefficient 1 and repeating `k` times gives `k!`; the next difference of a constant is zero. For `k=0`, the Root is the constant base `1` and its first difference is zero. The proof extends to polynomial coefficients in any characteristic-zero field and to componentwise quaternion additive Strings.

**Complete finite-difference comparison:** binomial expansion of `(E-I)^j` gives

`Δ^jS_n = Σ_(r=0)^j (-1)^(j-r) binom(j,r) S_(n+r)`.

The identity `Δ binom(n,j)=binom(n,j-1)` proves the Newton reconstruction formula

`S_n = Σ_(j=0)^k binom(n,j) Δ^jS_0`

for every polynomial String of degree at most `k`. Hence the `k+1` **left-edge** entries determine the entire tree. Without a degree/recurrence promise a finite prefix does not determine a unique continuation: arbitrary changes after the observed prefix preserve it exactly.

A general monic recurrence `C(E)S=0` of degree `d` instead requires `d` consecutive initial output samples for generic forward reconstruction; a *particular generator plus its source seeds* may encode those values more compactly. Backward reconstruction over the ring requires an invertible constant coefficient `c_0`; over a field `c_0≠0` suffices.

## 3. Golden coefficient ring and the exact Fibonacci step

Let `φ²=φ+1`, `ψ=1-φ`, `R=Z[φ]`. Write `[a,b]=a+bφ` with integer lanes. Exact operations are

```
[a,b]+[c,d]=[a+c,b+d]
[a,b][c,d]=[ac+bd,ad+bc+bd]
φ[a,b]=[b,a+b]
φ^(-1)[a,b]=[b-a,a]
σ[a,b]=[a+b,-b]
N_R([a,b])=a²+ab-b².
```

The pair representation is unique because `φ` is irrational. Golden conjugation `σ` is a ring automorphism; golden norm is multiplicative. Inversion is `x^(-1)=σ(x)/N_R(x)` for `x≠0` in `Q(φ)`. It stays in `R` **exactly when** `N_R(x)=±1`; arbitrary division introduces rational denominators and is not an automatically free native lane operation. The signed/primitive binary address of a pair, its ring norm, its quaternion norm and a physical magnitude are separate types. For carrier vertices use exact doubled-golden quaternion coordinates; dyadic scales must be tracked and not silently truncated.

The register map `T[a,b]=[b,a+b]` has `det(T)=-1` and inverse `T^(-1)[a,b]=[b-a,a]`. Induction gives

`φ^n=F_(n-1)+F_n φ` for `n≥1` with `F_0=0,F_1=1`.

For the historical two-seed Fibonacci String

`S_n(a,b)=bF_(n-2)+aF_(n-1)φ` (`n≥2`),

we have `S_2=aφ`, `S_3=b+aφ`, and `S_(n+2)=S_(n+1)+S_n` for **all seeds in the declared additive coefficient domain**. With nonzero *integer* seeds the **componentwise seeded coordinates** `[bF_(n-2),aF_(n-1)]` normalize to `[F_(n-2),F_(n-1)]`, the coordinates of `φ^(n-1)`; this is **not scalar division by a two-component seed**. With general golden seeds the two terms remain **tagged seed channels**, because multiplying coefficients by arbitrary golden seeds mixes the canonical basis lanes. With zero seeds, unnormalized recurrence still makes sense but invertible seed normalization does not.

**Counterexample to a common conflation:** `a=2,b=3` gives `S_3=3+2φ`, `S_4=3+4φ`, whereas `φS_3=2+5φ`. Therefore a generic raw seeded Fibonacci String is not an exact φ-multiplication orbit. The normalized coordinate orbit and the raw String are two well-defined, *different* computations.

## 4. The tuned and higher comparative operators

The characteristic identity

`E²-E-I=(E-φ)(E-ψ)`

holds on `Q(φ)`-valued Strings and quaternion-valued Strings with the scalar roots acting centrally; both factors commute. For `r≠0` and polynomial `g(n)` of degree `d`, the tuned difference obeys

`(E-r)^h(g(n)r^n)=r^(n+h)Δ^h g(n)`.

The proof is one substitution `E[g(n)r^n]=r^(n+1)g(n+1)` followed by induction. Thus `(E-r)^(d+1)` annihilates `g(n)r^n`, while `(E-r)^d` is nonzero if the leading coefficient is nonzero. The **ordinary** difference is only the tuning `r=1`. The **sum** comparison is the tuning `r=-1`. A ratio comparator, logarithmic bridge or division is valid only on its specified domain; logarithms do not automatically extend through zero, negative real numbers or noncommutative quaternion multiplication.

For Fibonacci, `ΔF_n=F_(n-1)` when indexing is continued to `F_(-1)=1`, so no finite ordinary-difference depth terminates a nonzero Fibonacci String. But `(E²-E-I)F=0` terminates it *in one application under the three-input recurrence comparator*. This is exactly Module 3's distinction between different String Trees, not a contradiction.

### 4.1 The exact Fibonacci-to-φ ratio lineage (historical Module 2)

For `n≥1`, the ratio String is defined because `F_n≠0`. Its relation to the golden root is **exact**, not a numerical limit claim:

`F_(n+1) - φ F_n = ψ^n = (-1)^n φ^(-n)`.

**Proof:** substitute `F_n=(φ^n-ψ^n)/(φ-ψ)` and use `φ+ψ=1` to cancel the φ mode. Divide by the nonzero `F_n` to obtain the historical Module 2 gap

`F_(n+1)/F_n - φ = (-1)^n / (φ^n F_n)`.

Because this difference is nonzero for every finite `n≥1`, the Fibonacci ratio lineage approaches φ but does **not** reach a constant ratio at any finite tick. Eliminating φ from the comparison using `φ²-φ-1=0` gives a purely integer Cassini residual:

`(F_(n+1)/F_n)² - F_(n+1)/F_n - 1 = (-1)^n/F_n²`.

**Proof:** multiply by `F_n²` and rewrite the numerator as `F_(n+1)F_(n-1)-F_n²=(-1)^n`. This is the exact integer bridge between the ratio String, the golden polynomial, and determinant sign of the Fibonacci companion. Neither result requires floating-point approximation. The independent audit checks all 44 indices `n=1..44`.

### 4.2 The temporal predecessor/current/child comparison

For an additive Fibonacci String `s_(n+1)=s_n+s_(n-1)` over any abelian additive group,

`T_n=s_(n-1)+s_n+s_(n+1)=2s_(n+1)`.

This is a three-sample comparative substring, not a claim that the three **signs** of the samples form an intrinsic trit. If directions or magnitudes are discarded, reconstructibility changes. For quaternion-valued Fibonacci **additive** Strings the sum remains valid componentwise; for ordered **multiplicative** Fibonacci words, substituting quaternion multiplication for the plus signs is generally invalid. The covariant counterpart must transport all three samples into one fiber and is proved in the String Holonomy chapter.

## 5. Integer-only k-factor symmetric-power calculus

Let `x_n^(1),...,x_n^(k)` be independently seeded Fibonacci-recursive Strings with values in any **associative ring** (including ordered quaternion values). Define the ordered pointwise product `z_n=x_n^(1) ... x_n^(k)`. Its guaranteed monic integer annihilator `C_k(E)` has degree `k+1`, **or less if nonzero modes cancel**.

**Proof without evaluating φ:** for `m≥0`, the Fibonacci addition formula gives each factor

`x_(n+m)^(i)=F_(m-1) x_n^(i)+F_m x_(n+1)^(i)` (take `F_(-1)=1`).

Expand the ordered product by distributivity. For each `j`, collect the ordered words choosing exactly `j` successor factors; denote their sum by `W_j(n)`. Then

`z_(n+m)=Σ_(j=0)^k F_(m-1)^(k-j) F_m^j W_j(n)`.

All coefficients are central ordinary integers, so no quaternion factors were interchanged. The `k+1` scalar monomials in consecutive Fibonacci coefficients form a module invariant under the **integer** companion update `(u,v)→(v,u+v)`. This action is its degree-`k` symmetric-power integer matrix `S_k`. By the characteristic polynomial theorem, `C_k(X)=det(XI-S_k)` annihilates each scalar coefficient sequence, hence annihilates their fixed ordered ring-valued sum `z`.

**Literal-free generator using Lucas integers.** Define `L_0=2,L_1=1,L_(m+2)=L_(m+1)+L_m`. Pairing conjugate modes of `S_k` gives

`Q_(k,j)(X)=X²-(-1)^j L_(k-2j) X+(-1)^k`, `0≤j<k/2`.

Then

```
C_k(X)= product_j Q_(k,j)(X)                         if k odd,
C_k(X)= [X-(-1)^(k/2)] product_j Q_(k,j)(X)        if k even.
```

**Proof of the pairing:** the two paired modes are `φ^(k-j)ψ^j` and `φ^jψ^(k-j)`. Their sum is `(-1)^j L_(k-2j)` and their product is `(-1)^k`, since `φψ=-1`. For even `k` the unpaired middle mode is `(-1)^(k/2)`. This establishes the same integer polynomial as the symmetric-power matrix construction while permitting an actual **integer-only** polynomial generator.

| Product factors `k` | `C_k(X)` (highest coefficient first) |
|---:|---|
| 1 | `X²-X-1` |
| 2 | `X³-2X²-2X+1` |
| 3 | `X⁴-3X³-6X²+3X+1` |
| 4 | `X⁵-5X⁴-15X³+15X²+5X-1` |
| 5 | `X⁶-8X⁵-40X⁴+60X³+40X²-8X-1` |
| 6 | `X⁷-13X⁶-104X⁵+260X⁴+260X³-104X²-13X+1` |

These are *guaranteed* annihilators. For example, `φ^n ψ^n=(-1)^n` satisfies `E+1`, although the generic two-factor product has cubic annihilator `C_2`; consequently `k+1` is not necessarily the minimal order. Conversely, each mode of `F_n^k` has a nonzero coefficient in its Binet expansion, so all `k+1` distinct characteristic modes occur: `F_n^k` has minimal order `k+1` in characteristic zero. This conclusion uses distinctness of `φ^(k-j)ψ^j` (their ratio step is `ψ/φ=-φ^(-2)`, not a root of unity) and Vandermonde independence.

## 6. The seed/tick coordinate plane and all polynomial diagonals

Define `A(s,t)=sF_t`. Along a fixed seed row `s`, `C_1(E_t)A=0`; in the seed direction `Δ_s²A=0`. On the diagonal `s=t`, however, `D_t=tF_t` obeys

`(E²-E-1)²D=0`;

its exact fourth-order recurrence is `D_(t+4)-2D_(t+3)-D_(t+2)+2D_(t+1)+D_t=0`. It needs four **generic output anchors**, not just the two a fixed-seed Fibonacci row requires, unless its defining `tF_t` formula is retained.

More generally, for nonzero polynomial `g(t)` of degree `d` and `k≥1`, let `z_t=g(t)F_t^k`. Then

`C_k(E)^(d+1) z=0`.

**Proof of minimality:** the `k+1` modes of `F_t^k` are nonzero and distinct; multiplication by `g(t)` gives `g(t)r_j^t`, where the operator `E-r_j` lowers the degree of the polynomial amplitude by exactly one, while `E-s` for `s≠r_j` preserves its leading degree. Every annihilator therefore needs `(E-r_j)^(d+1)` for each `j`. The exact minimal order is `(k+1)(d+1)`. Notice that `(g(t)F_t)^k=g(t)^k F_t^k` generally has different order `(k+1)(kd+1)`.

The difference operator commutes with every constant-coefficient `C(E)`, so `C(E)Δ^h z=0`; **minimal** order may drop when an eigenmode at 1 is removed. At `k=4`, `C_4(E)` has an `(E-1)` factor and the ordinary first difference removes that constant mode. This is a *reduced recurrence*, not a terminating ordinary-difference tree.

## 7. Ordered quaternion Strings, Cassini and commutator comparisons

Use Hamilton order `ij=k`, `ji=-k`, with quaternion coefficients in the central golden ring. For independent Fibonacci-recursive quaternion Strings `x_n,y_n`, their ordered product satisfies

`z_(n+3)-2z_(n+2)-2z_(n+1)+z_n=0`, `z_n=x_n y_n`.

To see why without commutation, write `x=x_n,X=x_(n+1),y=y_n,Y=y_(n+1)`. Then `z_(n+2)=(x+X)(y+Y)=xy+xY+Xy+XY` and `z_(n+3)=(x+2X)(y+2Y)=xy+2xY+2Xy+4XY`. Substituting cancels every *ordered* monomial separately. Thus the pointwise commutator `[x_n,y_n]=x_ny_n-y_nx_n` also has the cubic as a conservative annihilator.

There is an important **exact specialization**: let `X_n=A F_(n-1)+B F_n` for fixed quaternions `A,B`. Then

`[X_n,X_(n+1)]=[A,B](F_(n-1)F_(n+1)-F_n²)=(-1)^n[A,B]`.

This uses Cassini's determinant identity and never swaps `A` with `B`. If `[A,B]≠0`, the commutator String has minimal order one under `E+1`; if the bracket vanishes, the String is identically zero. An ordered product annihilator must never be advertised as the minimal commutator order without a separate proof.

## 8. Two different ways Fibonacci enters exponentiation — and a nonclosure theorem

**Linear golden powers:** `φ^n=[F_(n-1),F_n]` and `φ^(n+2)=φ^(n+1)+φ^n`, so `C_1(E)φ^n=0`. A fixed φ multiplication is the integer transform `T`, with a two-register recurrence.

**Fibonacci-indexed powers:** `Q_n=φ^(F_n)` obeys the **multiplicative** Fibonacci Word

`Q_(n+2)=Q_(n+1)Q_n`, `Q_0=1`, `Q_1=φ`.

It does **not** obey any nonzero finite constant-coefficient linear recurrence. **Proof:** `F_n` grows at least as `c λ^n` for some `λ>1` for sufficiently large `n`, by the positive Fibonacci recurrence. Hence `|Q_n|=φ^(F_n)` grows faster than `M^n` for every fixed `M>0`. But any finite linear recurrence with fixed complex coefficients has a finite-dimensional companion state matrix whose norm grows at most `C M^n` for some `C,M`; this follows inductively from a finite bound on its fixed matrix norm. Contradiction. Thus a **multiplicatively closed String need not be C-finite**.

By contrast, for a finite group `G=2I`, the noncommutative Fibonacci Word `(x,y)→(y,yx)` is a *reversible permutation* of `G²`. Every such orbit is periodic; in the prior complete enumeration, 14,400 ordered pair states split into 784 cycles. A particular periodic **sample-valued** String has some annihilator `E^L-I`, but this says nothing about it satisfying the original two-stage **additive** Fibonacci comparison. A word in an infinite ring and the finite-group word construction are related grammatically but not linearly equivalent.

## 9. The representation, product and reconstruction boundaries

1. **Any arbitrary Prime String:** e.g. `P_0=2, P_(n+1)=P_n²` grows doubly exponentially and lacks a nonzero constant-coefficient linear annihilator. A rule generator is *not* automatically a C-finite recurrence.
2. **Arbitrary inversion:** exact inverse `σ(x)/N(x)` may leave `Z[φ]`, and reciprocal Strings need not be C-finite. No generic inverse grammar is licensed without a nonzero/unit condition and a separate annihilator proof.
3. **Primitive positive golden addressing:** the `L(a,b)=(a+b,b)`, `R(a,b)=(a,a+b)` tree uniquely addresses *positive coprime coordinate pairs* from `(1,1)`; signed, zero and nonprimitive pairs require sign, content and other typed fields. It is not a bijection to all golden arithmetic states or a hardware address without a specified mapping.
4. **Encoding and carrying:** `V_r(d)=Σ d_i r^i` is additive even for signed unnormalized registers; therefore `V_r(Δd)=Δ V_r(d)` componentwise. The historical bounded signed-digit criterion `(r+1)/2 ≤ a ≤ r-1` is the result for the **specified local carry protocol**, not a universal impossibility theorem against all binary addition circuits. Fixed-width overflow requires a separate proof.
5. **Product costs:** fixed multiplication by `φ` is an add/relabel; an arbitrary product `[a,b][c,d]` contains variable integer products and is not cost-free. An addition-only *steady-state recurrence schedule* may pay initial direct products, wider registers and injection repair costs; only matched synthesis/route measurements can establish an IAM resource advantage.
6. **Index versus carrier:** `E` is a String index shift, `T` is coefficient-pair multiplication by `φ`, `C` is a selected 600-cell permutation, `σ` is golden Galois, and `q↦-q` is the quaternion antipode. They are **five different operators**, though an explicitly proved intertwiner can relate some of them.

## 10. What the String Holonomy companion proves and leaves open

The companion chapter derives a typed covariant comparator, a **clock-twisted Fibonacci recurrence** `E²-CE-C²`, exact gauge covariance, 23 independent original/shadow interface cycles, the free-group `F_23` interface and an explicit noncommutative spinor-only holonomy with commutator `-1`. It distinguishes the **metric-native shadow** from the **Galois-transported shadow edge graph**; only the latter admits an edge-by-edge σ symmetry. These are new mathematical constructions, not imported physics.

**Proved:** the stated identities and domain qualifications by the derivations above. **Finite verified:** the attached exact scripts check the first 50 golden powers, 16 Fibonacci-indexed power relations, Lucas `C_k` for `k=1..9`, polynomial weights up to degree 3, 11 standard Prime powers, 28 ordered quaternion Cassini placements, 44 exact ratio/Cassini identities, 45 temporal-triple identities, and 41 clock-twisted vector positions. **Open:** production compiler minimality oracle, native four-clock/1080 correspondence, exact injection schedule, finite RTL width and actual routed resource results. **Refuted:** universal linear recurrence for all Prime Strings; equivalence of raw seeded Fibonacci navigation and φ multiplication; identification of Galois with quaternion antipode or the clock's 15-step fold; automatic add-only variable multiplication.

### Source reconciliation

Historical source tree: `corpus/historical_transcriptions/string_mathematics/` and its exact `course_sources/module-1` through `module-6`; previous corpus chapters `BOOK_I_STRING_MATHEMATICS.md`, `BOOK_II_COMPARATIVE_STRING_OPERATORS.md`, `NATIVE_FIBONACCI_COORDINATE_AND_PRODUCT_STRING_CALCULUS.md`, `NATIVE_COMPARATIVE_OPERATOR_CALCULUS` review handoff, `NATIVE_FIBONACCI_TRACE_FIBER_HOLONOMY.md`, and `NATIVE_600_CELL_COMPLETE_OPERATOR_TOOLBOX.md`. **The historical files are neither rewritten nor silently corrected; new derivations and disputed assertions receive separate status/provenance records.**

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

---

# String Mathematics, Part III — Fibonacci Products, Finite Group Word Strings and Noncommutative Reconstruction

**Proof supplement, 2026-11-11.** This is a complete standalone chapter for Book I, Book II and Bridge I. It preserves historical Prime/String nomenclature. The accompanying String Holonomy Part III supplies a complete free-group/600-cell proof; mathematical observations below are not presented as hardware implementations or physical equations.

## S-III.1. The original Prime and Base String are general, not merely powers

A Prime String is a seed and successor rule `(p_0,f)` satisfying `p_{n+1}=f(p_n)`. A Base String is generated by a chosen operation `b`, `B_n=b(p_n)`. For the standard whole-integer Prime String `p_0=0, f(p)=p+1`, the power Base `b_k(p)=p^k` gives `B_n=n^k`. Under the ordinary difference comparator `Δ=E−I`, repeated binomial expansion proves `Δ^k(n^k)=k!`, `Δ^{k+1}(n^k)=0`. Their historical names are Root, Terminator and Ghost, respectively. An arbitrary Prime String can fail to have an ordinary-difference Root.

A Comparative Substring is the result of an explicitly named comparison of neighboring (or more than two) samples. In addition to `Δ`, use `D_r=E−r`, `P(E)` for a multi-sample recurrence, and the group-valued ordered residual of §S-III.5. The statements “terminates”, “periodic”, “has recurrence order d”, and “reconstructible” refer to different properties and must not be collapsed.

## S-III.2. The integer Fibonacci String and golden coefficients

Let `F_0=0,F_1=1,F_{n+2}=F_{n+1}+F_n`, and define `φ²=φ+1`, `ψ=1−φ`. The native pair multiplication by `φ` is the integer lane transformation `(a,b)↦(b,a+b)`. Induction with `φ^0=1`, `φ^1=φ` gives the **exact** coefficient theorem

`φ^n=F_{n-1}+F_nφ` for `n≥1` (and at `n=0` with the standard `F_{-1}=1` convention).

The recurrence factors as `E²−E−1=(E−φ)(E−ψ)` over the Golden field because `φ+ψ=1`, `φψ=−1`; these are central coefficients. This is a polynomial-operator factorization, not a noncommutative quaternion factorization with arbitrary quaternion roots.

For a golden pair of initial components `a,b`, the **tagged** Fibonacci String `S_n=bF_{n-2}+aF_{n-1}φ` is an exact two-channel coordinate process where `a,b` remain part of the channel metadata. Dividing the final scalar `S_n` by the pair `(a,b)` is not componentwise normalization. If `a=0` or `b=0`, a coordinate-wise ratio is undefined even when the native tagged recurrence remains valid. No normalization is needed to advance `S_n`.

## S-III.3. A sharp separation: φ^n, φ^{F_n}, and finite icosian words

**(A) The additive Golden String.** `s_n=φ^n` satisfies `s_{n+2}=s_{n+1}+s_n` and a two-stage linear recurrence. Its coefficients are consecutive Fibonacci integers.

**(B) The Fibonacci-indexed Golden String.** `Q_n=φ^{F_n}` satisfies the exact **multiplicative** relation `Q_{n+2}=Q_{n+1}Q_n` because `F_{n+2}=F_{n+1}+F_n`. There is **no** constant-coefficient finite-order linear recurrence for `Q_n` over a fixed real/complex field.

**Proof of (B)'s no-go:** If a scalar sequence satisfies a fixed monic order-d linear recurrence with constant coefficients, the state vector of d consecutive samples is advanced by a fixed d×d companion matrix `M`. In any compatible norm, its magnitude is at most `||M||^n||v_0||`, hence it grows no faster than `C^n` for some finite `C`. But `F_{n+2}=F_{n+1}+F_n≥2F_n` for `n≥1`, so `F_n` grows at least as `2^{n/2}` on an infinite subsequence. Therefore `Q_n=φ^{F_n}` eventually exceeds `C^n` for every fixed `C>1`. Contradiction. This proof uses only Fibonacci inequalities and the fact `φ>1`, not a floating-point approximation or an imported physical law. A recurrence with variable coefficients or a nonlinear multiplicative comparator is **not** ruled out; indeed the displayed multiplicative relation is exactly such a comparator.

**(C) The evaluated finite-group word String.** Let `x,y∈2I` and `w_0=x,w_1=y,w_{n+2}=w_{n+1}w_n` in the **specified order**. The ordered pair of consecutive states advances by the bijection `T(x,y)=(y,yx)` on a finite set of 14,400 states. Thus each pair trajectory is periodic, and every scalar or golden-coefficient observation of that finite trajectory satisfies a finite constant-coefficient linear recurrence. That fact relies on **finite evaluation in 2I**, not on (B). The abstract free-monoid word length still grows as `F_{n+1}`. Neither (B) nor the formal words acquire a finite linear recurrence merely because the icosian quotient closes.

These three Strings all employ the Fibonacci name but have different value domains, comparative operators, and reconstruction requirements. Any compiler selecting their recurrence must retain the type.

## S-III.4. The exact universal recurrence for a finite dynamical String

Let `T:X→X` be a permutation of a finite set. For any scalar function `f:X→K`, define `u_n=f(T^n(x))`. If the orbit of `x` has length `L`, then `u_{n+L}=u_n` and `(E^L−1)u=0`. For **every** possible observable and every seed, the minimum common annihilator is the minimal polynomial of the permutation's action on all `K`-valued functions on `X`:

`m_T(E)=lcm_{L in observed cycle lengths}(E^L−1)`.

**Proof of minimality.** The indicator functions of the states in any one L-cycle form a cyclic linear submodule whose permutation matrix has minimal polynomial exactly `E^L−1` (successive powers of its action on one indicator produce `L` independent coordinate indicators). A polynomial killing every function must be divisible by `E^L−1` for every actual orbit length. Conversely their least common multiple kills every cycle, hence every function. ∎

The cyclotomic identity `E^L−1=∏_{d|L}Φ_d(E)` yields an integer-only construction of this least common multiple using integer polynomial multiplication and exact monic division. The second research verifier constructs those polynomials with **no roots, floating-point numbers, or external symbolic-algebra package**.

For the native `(2I)^2` Fibonacci–Nielsen transition: **784 cycles**, period lcm **8,400**, and minimum universal degree **252**. For its exact Golden scalar trace quotient: **25 cycles** on **261** states, period lcm **420**, and minimum universal degree **54**. The exact coefficient polynomials appear in `universal_annihilators.json`. The trace polynomial divides the full one because every trace observation is also an observation of the full pair.

**Minimal-order boundary:** 252 is the minimum **common** degree when arbitrary functions of all 14,400 states may be observed, not the minimum for every individual seed or function. Likewise 54 does **not** mean all 261 trace inputs are described by 54 independently stored scalar registers. Temporal recurrences and spatial information rank are separate.

## S-III.5. The ordered noncommutative comparative residual

Let `G` be any group, not necessarily commutative, and let `w_n∈G` be an arbitrary group-valued String. Define

`R_n^L=w_{n+2}(w_{n+1}w_n)^{-1}`.

Then `w_{n+2}=R_n^L w_{n+1}w_n` and induction proves **unique reconstruction** from `w_0,w_1` and the complete ordered left-residual sequence. If all residuals equal identity, the String is the ordinary Fibonacci group word. The corresponding right residual is

`R_n^R=(w_{n+1}w_n)^{-1}w_{n+2}`.

Setting `P_n=w_{n+1}w_n`, we have the exact relation `R_n^R=P_n^{-1}R_n^L P_n`. Thus the two residual channels are related by **conjugation**, not generally equality. A compiler must preserve the residual side and the ordered multiplication. Inverse is a valid group operation since each 2I element is a unit; an arbitrary nonunit golden coefficient need not be invertible in `Z[φ]`.

**Counterexample (checked in exact Q8):** use `w_0=i,w_1=j` and insert the left residual `R_0^L=j`, then take all later residuals identity. The clean step-four state is `j` and the injected step-four state is also `j`, while applying the naive Fibonacci-exponent correction `j^{F_3}=j²=−1` to the clean state gives `−j`. Consequently neither an ordinary additive Green sum nor a scalar correction `d^{F_n}` generally reconstructs a **noncentral** group-valued injection. That kind of shortcut is admissible only after proving sufficient commutativity/centrality hypotheses.

## S-III.6. Ordered commutator and Golden trace channels

For unit quaternions `x,y`, set `A=2Re x`, `B=2Re y`, `C=2Re(xy)`. Unit norm gives `y²−By+1=0`, whence under `(x,y)↦(y,yx)` we have `(A,B,C)↦(B,C,BC−A)`. The polynomial invariant is `J=A²+B²+C²−ABC=2+2Re(xyx^{-1}y^{-1})`. The derivation is performed in the accompanying full String Holonomy Part III and checked against all 14,400 native pairs. The exact trace values are **not complete** for quaternion pair reconstruction: 261 trace states represent 296 simultaneous-conjugation orbits, with 35 trace states containing two distinct orbits.

The trace String is therefore a **valid comparative observation** with an exact recurrence and invariant, but not a lossless encoding of the full quaternion state. That is a theorem-level limitation of this particular observation, not a call to force normalization or invent additional hidden scalar fields.

## S-III.7. Reconstruction / normalization / hardware boundaries

- Standard difference String `n^k`: its first `k+1` left-edge differences are the necessary and sufficient polynomial anchors, and a Root/Terminator/Ghost hierarchy exists for `Δ`.
- Linear Fibonacci String over an additive module: two seeds determine the future if the recurrence and clock transport are known; forcing requires its ordered residual history in a common reference frame.
- Evaluated quaternion Fibonacci word: two **group** seeds and the ordered multiplication rule determine the clean future; with defects, the left/right group residual channel must also be retained.
- Scalar trace top: a three-register polynomial recurrence determines future trace states from one initial triple, but cannot lift an arbitrary state back into a unique icosian pair.
- An exact polynomial annihilator on all scalar observables of a finite system is **not** automatically an optimized FPGA implementation, a fixed-width storage bound, or a universal inverse operator.
- Golden scalar inversion `x^{-1}=σ(x)/N_G(x)` lands in the integer Golden ring only if `N_G(x)=±1`; arbitrary finite denominator gains require an exact scale channel.
- No claim about the author's 1080-tick clock, the physical field map, or an RTL resource saving follows from the Fibonacci/Nielsen algebra by itself.

**Proof status:** the identities are abstractly derived as displayed; the finite 2I cases and proposed implementation oracles are independently verified by the included integer-only programs. General injection-aware FPGA performance, actual clock correspondence and physical measurement remain open and recorded separately.
