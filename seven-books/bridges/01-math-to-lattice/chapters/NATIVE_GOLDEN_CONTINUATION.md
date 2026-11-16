Bridge I reading: this complete shared mathematical result supplies a candidate transition from three-point String Mathematics to exact directed-edge histories on the carrier. The mathematics is established; the proposed meaning of a registered state and a physical tick remains a separately stated bridge obligation.

# Native golden continuation: a complete shared derivation

**Stable mathematical claim family:** IAM-GC-001 through IAM-GC-006.  
**Edition:** 2026-11-10. This is a self-contained derivation using only string comparison, golden-pair arithmetic and the finite icosian carrier. No normalization, imported physical equations, particle identifications, or hardware assumptions are used.

## 1. Exact algebraic definitions

Let `φ` denote the positive solution of `φ²=φ+1`. Use the real embedding of `K=Q(φ)`, so `φ>1`. Let `V` be the explicitly constructed 120-element group of unit quaternions with coordinates in `K`, consisting of the 8 axis vertices, 16 half-unit vertices, and 96 even-permutation golden vertices. Let the symmetric `K`-bilinear form on quaternion coordinates be

```
⟨a,b⟩ = Re(conj(a)b).
```

Define the ordered-adjacency set

```
H = {(u,s) ∈ V×V : ⟨u,s⟩ = φ/2}.
```

A complete census gives `|H|=120×12=1440`.

## 2. Native string comparator (IAM-GC-001)

On an ordered quaternion-valued string `x_n`, define the three-sample comparative substring

```
C_φ(x)ₙ = xₙ₊₁ − φ xₙ + xₙ₋₁.
```

It is a total additive comparator because `φ` is central and no division is used. It vanishes precisely on strings satisfying the recurrence

```
xₙ₊₁ = φ xₙ − xₙ₋₁.                       (1)
```

This is a **native three-value relationship**, distinct from the Fibonacci comparator `xₙ₊₁−xₙ−xₙ₋₁`. Both have the same golden coefficient domain; they do not have the same characteristic polynomial.

## 3. Native ordered-pair map and its inverse (IAM-GC-002)

The recurrence is the pair map

```
T(u,s)=(s,φs−u),             T⁻¹(s,w)=(φs−w,s).       (2)
```

For adjacent unit vectors `u,s`, put `w=φs−u`. Exact bilinearity gives

```
⟨w,w⟩ = φ²⟨s,s⟩+⟨u,u⟩−2φ⟨u,s⟩
      = φ²+1−φ²=1.

⟨s,w⟩ = φ⟨s,s⟩−⟨s,u⟩
      = φ−φ/2 = φ/2.
```

Thus `w` has unit norm and remains adjacent to `s`. **Finite carrier membership** is an independent step: exact enumeration over all 1440 ordered edges confirms `w∈V` in every case. Hence `T` permutes `H`; the inverse in (2) proves bijectivity without invoking a physical time evolution.

## 4. Five-step antipode and ten-step closure (IAM-GC-003)

The two-slot linear map is

```
A = [[0,1],[-1,φ]].
```

It satisfies `A²−φA+I=0`, by direct matrix multiplication. Using only `φ²=φ+1`, the following reduction is exact:

```
A³ = φ A − φ I,
A⁴ = A − φ I,
A⁵ = −I,
A¹⁰ = I.
```

For any pair `(u,s)` (not just members of `H`), its fifth iterate is `(−u,−s)`. On `H` this is not the original pair, since the components are nonzero. To see no shorter period can occur, suppose `A^k (u,s)=(u,s)` for `1≤k<10`. The two vectors `u,s` are linearly independent (their unit inner product is `φ/2<1`), and their two-dimensional span carries the companion matrix with eigenvalues `e^{±iπ/5}`, of exact order ten. Therefore any periodic pair with independent components has period exactly ten.

The `1440` ordered edges decompose into `1440/10=144` disjoint ten-cycles. The exact finite census reproduces all 144 cycles.

## 5. Conserved pair form (IAM-GC-004 — new explicit synthesis)

For any `u,s` in the real quaternion vector space, define the native quadratic pair expression

```
J_φ(u,s)=⟨u,u⟩+⟨s,s⟩−φ⟨u,s⟩.        (3)
```

**Proof of exact conservation.** Under `T`, `u'=s` and `s'=φs−u`. Expand without approximation:

```
J_φ(u',s')
= ⟨s,s⟩+⟨φs−u,φs−u⟩−φ⟨s,φs−u⟩
= ⟨s,s⟩+φ²⟨s,s⟩+⟨u,u⟩−2φ⟨u,s⟩
  −φ²⟨s,s⟩+φ⟨u,s⟩
= J_φ(u,s).
```

Hence `J_φ` is an invariant of the **pair continuation** itself, not an invariant introduced by post-hoc rescaling. On unit adjacent pairs its value is prescribed by geometry:

```
J_φ=2−φ²/2=(3−φ)/2.
```

This quantity is positive, since `1<φ<2`. Its conservation extends to arbitrary quaternion pairs; the fixed value above is specific to `H`.

## 6. Temporal three-value identity (IAM-GC-005 — new explicit synthesis)

Equation (1) implies `xₙ₋₁+xₙ₊₁=φxₙ`. Consequently, the **ancestor/self/child** (three-value) sum obeys

```
xₙ₋₁+xₙ+xₙ₊₁ = (φ+1)xₙ = φ² xₙ.   (4)
```

The same identity holds at every index of every ten-cycle, including across its closure. It follows exactly from the recurrence; it is not a proposed force, a time coordinate, or a statement about measured charge. It gives an immediate local equality test of a recorded history using only addition and multiplication by `φ`.

There are two related, but distinct, tests:
```
C_φ(x)ₙ = 0                                (three-point recurrence)
xₙ₋₁+xₙ+xₙ₊₁−φ² xₙ = 0              (three-value sum)
```
They are equivalent by `φ²−1=φ`.

## 7. Golden phase versus Fibonacci growth (IAM-GC-006)

The string recurrence in (1) has operator polynomial

```
E²−φE+1,
```

which has determinant-one companion action, complex unit-circle roots, and exact order ten. The Fibonacci coefficient update `(a,b)↦(b,a+b)` has operator polynomial

```
E²−E−1,
```

with determinant `−1` and real roots `φ,1−φ`. The two recurrences share golden arithmetic but differ in their dynamical and algebraic roles. This distinction must be preserved in any registration or clock model.

## 8. Independent reproduction and limits

The exact golden ring is implemented by coefficient pairs `a+bφ`, with integer arithmetic and no floating-point acceptance conditions. Full finite results for the 600-cell continuation were independently recomputed on 2026-11-10: **120 vertices, 1440 directed edges, 1440 images inside H, 1440 fifth-step antipodal pairs, 144 cycles all of length ten**.

The proof above is self-contained. The 120-vertex carrier membership/edge census can be reproduced from the coordinate recipe in `verification/foundation_exact.py`; no previously numbered node order is necessary. The manuscript does not claim that these ten-cycles are the historical 30-cycles, the six orientations, or physical time. Those are additional relationships for Bridge I to investigate.

## 9. Reversal is the exact inverse operation (IAM-GC-007 — new consequence)

Define the ordered-pair reversal `R(u,s)=(s,u)`; as a two-slot matrix, `R=[[0,1],[1,0]]`. Its determinant is `−1`, and `R²=I`.

The full conjugation identity is

```
R T R = T⁻¹.
```

**Proof:** `RTR(u,s)=R[T(s,u)]=R(u,φu−s)=(φu−s,u)=T⁻¹(u,s)`. Therefore reversing the orientation of an ordered history reverses its continuation direction without changing the original adjacency data.

**Distinct reversed cycles.** The unordered pair `{u,s}` and the ordered pair `(u,s)` are not interchangeable states. In fact, the ten-cycle containing `R(u,s)` cannot be the same ten-cycle as the one containing `(u,s)`. Were they the same, some `0≤k<10` would satisfy `T^k(u,s)=R(u,s)`. Because `u,s` are linearly independent, this equality forces the two-slot matrix identity `A^k=R`; but `det(A^k)=1` while `det R=−1`, a contradiction.

Hence reversal partitions the **144 ten-cycles into 72 distinct reversal pairs**. Each pair consists of two oppositely oriented histories over the same ten vertices in reverse order. This is exact orientation structure, not a selected physical clock family, and must not be counted as proof of six orientations or 72 hardware plates.

The group generated by `T` and `R` obeys

```
T¹⁰=I,     R²=I,     RTR=T⁻¹.
```

It is therefore a dihedral action on directed-edge histories. This is a new explicit structural consequence of the native recurrence, with no external dynamical assumption.

## 10. Methodological boundary

The pair form, three-value identity, and reversal pairing are strict algebraic consequences. Assigning physical time, energy, force, spin, state storage or a specific orientation family remains a distinct definition/derivation task. All seven claims IAM-GC-001 through IAM-GC-007 are mathematically phrased; the editorial source registry keeps synchronized copies across independently readable books and bridges.
