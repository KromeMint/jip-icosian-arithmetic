# Native Fibonacci-indexed Golden Strings and ordered icosian word transport

**Book I / Book II / Bridge I — new exact mathematics, 2026-11-10.**  This is a standalone derivation beginning with the author's Fibonacci seed and golden-pair conventions, proceeding to a separate, explicitly defined **ordered** group-pair action. It is not a definition of the author's four h30 clocks, six orientations, 1080-tick architecture, or physical field equations. Finite group and cycle counts were exhaustively reproduced by two independently written native golden-quaternion implementations. Every algebraic identity below has a direct proof; the census counts have full finite test witnesses and explicit enumeration contracts.

## 1. Golden numbers and the Fibonacci coordinate

In R=Z[φ], with φ²=φ+1, represent a+bφ by the **ordered integer pair** [a,b]. Then

    [a,b] + [c,d] = [a+c,b+d],
    [a,b] · [c,d] = [ac+bd, ad+bc+bd],
    φ[a,b] = [b,a+b],
    σ[a,b] = [a+b,−b],
    N_G[a,b] = (a+bφ)(a+b(1−φ)) = a²+ab−b².

These identities follow respectively from coefficient addition, φ²=φ+1, and the Galois companion ψ=1−φ with φ+ψ=1 and φψ=−1. σ is **golden field conjugation**, not quaternion inversion or the global antipode.

Let Fibonacci integers start F₀=0,F₁=1,Fₙ₊₂=Fₙ₊₁+Fₙ. The original scalar identity (n≥1)

    φⁿ = Fₙ₋₁ + Fₙ φ                                         (G-01)

follows by induction: φ(Fₙ₋₁+Fₙφ)=Fₙ+(Fₙ₋₁+Fₙ)φ=Fₙ+Fₙ₊₁φ. For n=0, the separate identity is φ⁰=1.

The author's seeded expression Sₙ(a,b)=aFₙ₋₁φ+bFₙ₋₂ is a **different** object. Its componentwise seed-normalized coordinates are [Fₙ₋₂,Fₙ₋₁] when both seed channels are nonzero, but the unnormalized Sₙ does not automatically follow a raw φ-multiplication orbit. No ordinary scalar division by a pair of seeds is defined.

## 2. Fibonacci-indexed powers are a multiplicative comparative String

Define

    Qₙ = φ^(Fₙ) ∈ R×,      n≥0.                            (G-02)

Its first values are 1,φ,φ,φ²,φ³,φ⁵,φ⁸,φ¹³,... . Since integer exponents add under multiplication and Fₙ₊₂=Fₙ₊₁+Fₙ,

    Qₙ₊₂ = Qₙ₊₁ · Qₙ,                                      (G-03)

an **exact multiplicative Fibonacci String**. In native coefficient lanes, setting Qₙ=[aₙ,bₙ], this becomes

    aₙ₊₂ = aₙ₊₁ aₙ + bₙ₊₁ bₙ,
    bₙ₊₂ = aₙ₊₁ bₙ + bₙ₊₁ aₙ + bₙ₊₁ bₙ.              (G-04)

Thus the comparative product residual Qₙ₊₂−Qₙ₊₁Qₙ vanishes identically. Its **ordinary additive** Fibonacci residual does *not* generally vanish: Q₅=φ⁵=3+5φ whereas Q₄+Q₃=φ³+φ²=2+3φ.

The golden multiplicative norm gives a separate exact ternary phase in the **index**:

    N_G(Qₙ)=N_G(φ)^(Fₙ)=(-1)^(Fₙ).

Because Fₙ₊₃=Fₙ+2Fₙ₊₁, Fibonacci parity has period three, namely 0,1,1. Therefore

    N_G(Qₙ)=+1 if 3 divides n, and −1 otherwise.          (G-05)

The inverse is obtained without an irrational estimate:

    Qₙ⁻¹ = N_G(Qₙ) σ(Qₙ) = (-1)^(Fₙ) σ(Qₙ).             (G-06)

**Critical meaning boundary:** this is the Galois norm of a scalar golden unit, *not* the quaternion norm of a unit icosian (which is always +1), and not yet an identification with the author's Prime-state sign trit or physical charge.

## 3. Native noncommutative extension: Fibonacci words

Now take any two invertible quaternion group states x,y in the native binary icosahedral group G=2I, whose 120 members are represented by exact doubled golden-pair quaternion coordinates. Define W₀=x, W₁=y, and

    Wₙ₊₂ = Wₙ₊₁ Wₙ,                                        (W-01)

in **that multiplication order**. The paired state advances under

    T(x,y)=(y,yx).                                         (W-02)

For (u,v)=T(x,y), the old y=u and old x=u⁻¹v. Thus

    T⁻¹(u,v)=(u⁻¹v,u),                                    (W-03)

so T is bijective on G×G for *any* group G. Because |2I|²=14,400 is finite, **every paired-state trajectory is a closed cycle**, and the cycles partition the entire 14,400-state space.

### 3.1 Preserved generated subgroup (W-04)

Set H=⟨x,y⟩. Clearly y,yx∈H, so ⟨y,yx⟩⊆H. Conversely x=y⁻¹(yx)∈⟨y,yx⟩, hence H=⟨y,yx⟩. This is an exact invariant of every T step. It is also why the complete census may be organized by H12, H24 and full 2I without confusing those subgroup names with orbit lengths.

### 3.2 The commutator changes but its scalar part does not (W-05)

Define the ordered group commutator C(x,y)=xyx⁻¹y⁻¹. Under T,

    C(y,yx) = y[y,x]y⁻¹ = y C(x,y)⁻¹ y⁻¹.               (W-05a)

The first equality follows by expanding y(yx)y⁻¹(yx)⁻¹ and cancelling in order. For any unit quaternion q, Re(q⁻¹)=Re(q), and quaternion conjugation by a unit preserves its scalar part. Hence

    Re C(T(x,y)) = Re C(x,y).                             (W-05b)

This invariant is defined without introducing any external field law or a fitted physical scale.

## 4. The three-register native scalar trace map (W-06)

Write α=Re(x), β=Re(y), γ=Re(xy). The elementary unit-quaternion identity q²−2Re(q)q+1=0 follows by expanding q+q⁻¹=2Re(q) and multiplying by q. Since Re(yx)=Re(xy), the new three scalar registers under T are

    (α,β,γ) → (β,γ,2βγ−α).                            (W-06a)

Indeed γ′=Re(y²x)=Re((2βy−1)x)=2βγ−α. This is an **exact nonlinear comparative String** over Q(φ), with golden/dyadic coefficients retained throughout.

Derive its invariant directly. Decompose x=α+u, y=β+v with pure-imaginary quaternion vectors u,v. For unit quaternions |u|²=1−α², |v|²=1−β², and γ=αβ−u·v. Expand the ordered commutator's scalar component via quaternion multiplication (or the native vector product rule) to get

    Re C(x,y) = 1−2(|u|²|v|²−(u·v)²).

Substituting |u|²,|v|² and u·v=αβ−γ and reducing gives

    Re C(x,y) = 2(α²+β²+γ²−2αβγ)−1.                    (W-06b)

Therefore the scalar top

    I(α,β,γ) = α²+β²+γ²−2αβγ                        (W-06c)

is constant under the native trace map. This may also be checked by explicitly substituting (β,γ,2βγ−α) into I and expanding; all terms cancel. No eigenvalues, floating point, imported dynamics or postulated potential are needed.

**The trace register is not injective** on ordered pairs: nine trace values distinguish nine commutator-scalar classes but do not determine a unique Fibonacci-word circuit or a unique quaternion pair. Thus a trace-only implementation would need additional state for complete reversibility.

## 5. Exhaustive 2I pair-word census (W-07)

Construct the 600-cell carrier by the standard exact 8 axis + 16 all-half + 96 even-permuted golden vertices, using doubled golden integer pairs. Verify all 120×120 quaternion products, identities and inverses. Enumerate all 14,400 paired states under W-02, marking each orbit until it first returns to its starting pair. Require that the inverse W-03 holds everywhere; otherwise fail the run. A wholly independent implementation using a different quaternion multiplication routine reconstructed exactly the same census.

| Paired orbit length | Number of distinct cycles | Number of paired states |
|---:|---:|---:|
| 1 | 1 | 1 |
| 3 | 41 | 123 |
| 4 | 6 | 24 |
| 6 | 390 | 2,340 |
| 8 | 10 | 80 |
| 12 | 86 | 1,032 |
| 14 | 60 | 840 |
| 16 | 30 | 480 |
| 20 | 6 | 120 |
| 24 | 10 | 240 |
| 42 | 60 | 2,520 |
| 48 | 30 | 1,440 |
| 50 | 24 | 1,200 |
| 60 | 6 | 360 |
| 150 | 24 | 3,600 |
| **Total** | **784** | **14,400** |

**Exact H12/H24/full-subgroup partition by generated subgroup order:**

| Generated subgroup size | Number of paired states | Cycle length : number of cycles |
|---:|---:|---|
| 12 | 720 | 6:120 |
| 24 | 1,920 | 16:30, 48:30 |
| 120 | 9,120 | 12:80, 14:60, 42:60, 50:24, 150:24 |

The exhaustive ledger covers the other subgroup orders 1,2,3,4,5,6,8,10,20 as well (see CSV and actual stdout). These lengths are **word-pair orbit periods**, not orders of individual 2I elements or the author's h30 clock frequencies.

### 5.1 Exactly nine preserved commutator scalar values

The 14,400 paired states partition by **doubled golden coefficient trace** 2Re(C) (shown as integer coefficient pair):

| 2Re(C) | Paired states |
|---|---:|
| (−2,0) | 120 |
| (−1,0) | 720 |
| (−1,1) | 720 |
| (0,−1) | 720 |
| (0,0) | 1,920 |
| (0,1) | 2,400 |
| (1,−1) | 2,400 |
| (1,0) | 4,320 |
| (2,0) | 1,080 |

Each trace is exactly a native group conjugacy-scalar class. The real scalar is the written golden pair divided by two. The full carrier has nine conjugacy classes, but preserving a scalar class does **not** prove that the full commutator element is constant, nor that the word path is uniquely reconstructible from the scalar.

### 5.2 Exactly 1,080 commuting ordered seed pairs (W-08)

The top trace value (2,0) means Re(C)=1; a unit quaternion with Re(C)=1 must be the identity, hence C=1 and the seeds commute. Independently, for every finite group,

    # commuting ordered pairs = |G| × # conjugacy classes.

**Proof:** sum the sizes of all centralizers, Σ_{x∈G}|C_G(x)|. On a conjugacy class K of size |K|, every member has centralizer size |G|/|K|. That class contributes exactly |G|. Summing once over every conjugacy class gives the formula. Here |G|=120 and exactly nine classes are verified, yielding 120·9=1,080. This matches the direct exhaustive commuting-pair count.

**Strong boundary:** 1,080 here is a *number of pairs*, not an orbit length, physical tick count, or proof of correspondence with the separately proposed native 1080-clock family. Any relationship requires an explicitly derived correspondence preserving the relevant operations.

## 6. Central ±1 sign lifts give a genuine three-state Fibonacci action (W-09)

Let Z={1,−1} be the center of 2I; the quotient 2I/Z has 60 elements. A pair of quotient states has exactly four central-sign lifts, represented by two bits (r,s)∈F₂²:

    x̃=(-1)^r x,    ỹ=(-1)^s y.

Under the ordered word step T, the new signs relative to the simultaneously advanced unflipped pair become

    S(r,s)=(s,r+s) mod 2.                                 (W-09a)

This follows only from centrality: ((−1)^s y)((−1)^r x)=(-1)^(r+s)yx. The exact binary matrix S=[[0,1],[1,1]] has S³=I, S≠I. Its four states are one fixed point (0,0) and the nonzero three-cycle

    (1,0) → (0,1) → (1,1) → (1,0).

There is no arbitrary phase or complex square root. This is a fully proved **binary sign-pair ternary circulation** naturally attached to the *new Fibonacci-word dynamics*.

### 6.1 Exact lift-period theorem

Consider any closed quotient orbit of length L in (2I/Z)². Following it once returns the same quotient pair, and therefore permutes the four central lifts. Relative to a fixed representative section, this return is an **affine** permutation of the form

    s ↦ S^L s + t,           t∈F₂²,                       (W-09b)

where t depends on the chosen quotient orbit and representative section. The linear part is independent of those choices because of W-09a.

If L is **not divisible by 3**, S^L has order 3 and I−S^L is invertible over F₂ (check its 2×2 determinant equals 1). Thus the affine map has a unique fixed point. Its cube is identity since I+S^L+(S^L)²=0, so its remaining three points form one three-cycle. **The four full group lifts therefore produce exactly one length-L circuit and one length-3L circuit.**

If **3 divides L**, S^L=I and the return is translation by t. When t=0 the four lifts return separately after L ticks; when t≠0 they pair into two length-2L cycles. This is a complete algebraic classification of possible sign-lift behaviors, *without requiring a particular physical clock*.

### 6.2 Exhaustive quotient census

The exact 60²=3,600 quotient paired states have **272 cycles**:

| Quotient cycle length | Number of cycles | Four-lift return types |
|---:|---:|---|
| 1 | 1 | one length 1 and one length 3 |
| 3 | 25 | 10 with four length-3; 15 with two length-6 |
| 4 | 6 | one length 4 and one length 12 each |
| 6 | 90 | four length-6 each |
| 8 | 10 | one length 8 and one length 24 each |
| 12 | 20 | four length-12 each |
| 14 | 60 | one length 14 and one length 42 each |
| 16 | 30 | one length 16 and one length 48 each |
| 20 | 6 | one length 20 and one length 60 each |
| 50 | 24 | one length 50 and one length 150 each |

Counting every expanded lift reconstructs **all 784** original 2I pair cycles, with their exact census W-07; independent central sign-recurrence tests passed on all 57,600 sign-lifted initial states across multiple steps.

**Boundary:** this mathematically derives a trit-sized circulation from two binary center signs. It does **not** identify that circulation with the author's Prime-state trit, physical charge gate, four h30 clocks, or 1080 temporal framework. Those links are precisely defined future tests, not automatic consequences of a matching number.

## 7. Inverse, golden shadow, antipode and frame transport (W-10)

The golden field involution σ sends the original icosian group V to its 120-element Galois-shadow group W=σ(V), with |V∩W|=24. Since σ is multiplicative, it acts covariantly on ordered words:

    σ(T(x,y))=T(σ(x),σ(y)).                               (W-10a)

Therefore every word-cycle period on V is reproduced on its corresponding σ-images in W. This does not mean σ is an adjacency-preserving map of the original 600-cell graph.

Quaternion inversion ι(x)=x⁻¹ reverses multiplication order. If T_L(x,y)=(y,yx) and define the **different** right-ordered rule T_R(x,y)=(y,xy), then

    (ι×ι) T_L = T_R (ι×ι).                              (W-10b)

It follows by calculating ((yx)⁻¹)=x⁻¹y⁻¹. Exact tests on all 14,400 pairs corroborate both relations. In particular, right-ordered and left-ordered word paths must **not** be conflated when studying inverse/orthogonal-shadow plate transport.

For any fixed carrier group element g, simultaneous conjugation of each seed commutes with T:

    (gxg⁻¹,gyg⁻¹) → (gyg⁻¹, g(yx)g⁻¹).

All 120×14,400 such conjugation/word-step comparisons passed exact verification.

**Antipodal negation is different:** applying the central sign −1 to both pair entries **does not** commute with T because two minus signs cancel in the product channel. Its exact behavior is W-09a, not a uniform sign flip on every derived state.

## 8. Proof status, failed overextensions, and next investigations

**Proved algebraically:** Golden pair arithmetic and Galois norm; golden Qₙ multiplicative recurrence; its index-mod-3 norm sign; ordered word T and explicit inverse; subgroup-generation invariance; commutator conjugate-inverse relation and scalar invariant; exact three-register scalar map and polynomial invariant; quotient sign-fiber action and its lift-period alternatives; inverse-ordered and Galois covariance.

**Independently verified finite statements:** all 14,400 native pair-word states, their complete 784-cycle census, subgroup-order cycle profiles, nine trace values and counts, 60² quotient 272 cycles and complete lift profiles, exhaustive 1,080 commuting-pair count, all negative controls. The 784/272 and related census counts are finite computational theorems supported by two exact independent vertex implementations; no short closed combinatorial proof of every individual count is asserted.

**Demonstrated counterexamples / limitations:** Qₙ is not in general an *additive* Fibonacci String; an arbitrary quaternion word cannot reverse factors without changing its product; a commutator's scalar class does not uniquely encode a word orbit; simultaneous antipodal sign negation is not a symmetry of T; the 1080 commuting-pair count is not established to equal a clock tick system.

**Open:** Map the actual author-defined four-clock and 1080-tick operations into this new paired-state word calculus, if such a map exists; derive native incidence and higher-order transport of the word-pair orbits through the H12/H24 subgroup/bundle layers; determine what additional ordered-top transformations yield nontrivial holonomy, and what exact data a compiler must store for reconstructibility and injection repair. No physical coupling or FPGA advantage has been claimed.

**Reproduction contract:** companion exact pure-Python scripts `derive_fib_word.py`, `independent_trace_census.py`, `spinor_quotient.py`, `verify_inverse_shadow.py`, and `golden_double_fibonacci.py` plus stdout and two exhaustive CSV ledgers. Distinct golden quaternion source implementations come from the independently preserved native incidence and atlas archives; exact fingerprints and tests are recorded separately. **Vertex numbering is lexicographic doubled-coordinate order, not an identification with Hailo's RTL node numbers.**

## 9. Exact shared sign recurrence with a no-go against global sign identification (W-11)

There is an algebraically important resemblance between the **golden multiplicative norm signs** of §2 and the **central relative-lift signs** of §6. Both obey the same two-bit Fibonacci transition S(r,s)=(s,r+s) mod2. The resemblance is real but its interpretation has a sharp boundary.

**General sign-homomorphism lemma.** Let H be any multiplicative group with a homomorphism χ:H→{+1,−1}. For any multiplicative Fibonacci String hₙ₊₂=hₙ₊₁hₙ, multiplicativity gives χ(hₙ₊₂)=χ(hₙ₊₁)χ(hₙ). Writing χ(hₙ)=(-1)^(eₙ), the binary signs satisfy eₙ₊₂=eₙ₊₁+eₙ mod2. In particular, the golden norm N_G is such a homomorphism on the **unit group of Z[φ]**: N_G(φ)=−1, so Qₙ=φ^(Fₙ) has bit eₙ=Fₙ mod2 and cycles 0,1,1. This is an exact derivation from the field norm, not an analogy.

**The quaternion center sign is different.** The four relative central lifts of any ordered quaternion pair also obey the very same S, by W-09a, but the binary label is defined relative to a chosen unflipped reference pair/section. We may **not** infer that a nontrivial global homomorphism χ:2I→{+1,−1} labels arbitrary icosians. Indeed, an additional exhaustive check proves a stronger finite fact: the set of ordered group commutators

    {xyx⁻¹y⁻¹ : x,y∈2I}

is all **120 elements** of 2I. Consequently every homomorphism 2I→{±1} must be trivial: since the target is abelian, it sends each commutator to +1; because every group element is a commutator, it sends every element to +1. This is an exact **no-go theorem** for identifying the *relative lift sign* with a globally multiplicative native quaternion sign.

Thus the golden norm sign and central lift sign are **two mathematically distinct realizations of the same binary Fibonacci transition rule**, not two names for the same scalar field. Their correspondence can be studied only through an explicit choice of carriers, lifts and compatible comparison/transport maps. The new witness `verify_sign_character_boundary.py` enumerates all 14,400 commutators, confirms that all 120 elements occur and independently checks the two binary sign recurrences. This condition was appended **after** the initial full atlas proof as an explicit boundary refinement; no earlier source is overwritten.