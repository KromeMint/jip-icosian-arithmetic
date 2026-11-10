# Native golden edge continuation: ten-cycle theorem

**Date:** 2026-11-10. **Placement:** foundational mathematical development, prior to node ordering, data representation or hardware plates. An external contemporary mathematical spine suggested examining a directed-edge recurrence; the theorem and finite census below were then re-derived independently from the IAM carrier and verified over all 1,440 directed edges. No external collaborator identity or unpublished wording appears here.

## Definition

Let `K=Q(φ)`, with `φ²=φ+1`. Let `V⊂H_K` be the exact 120-element unit-icosian vertex set of the regular 600-cell. Let

```
H = {(u,s)∈V² : ⟨u,s⟩=φ/2}.
```

There are exactly 1,440 ordered adjacent pairs in `H`.

Define `T:H→H` by

```
T(u,s)=(s,φs−u).
```

**Exact well-definedness.** For any `(u,s)∈H`, put `w=φs−u`. Then
```
⟨w,w⟩=φ²+1−2φ(φ/2)=1,
⟨w,s⟩=φ−φ/2=φ/2.
```

These identities establish unit norm and adjacency, but **not by themselves that w belongs to the finite set V**. A separate exhaustive exact census of all 1,440 directed edges verifies `w∈V` in every case.

The inverse is explicitly
```
T⁻¹(s,w)=(φs−w,s).
```
Because the mapping and its inverse stay in `H`, it is a permutation of the directed edges.

## Five-step antipode, ten-step return

Let `x₀=u, x₁=s`, and `x_{n+1}=φx_n−x_{n−1}`. Every coordinate obeys the characteristic polynomial

```
t²−φt+1=0.
```

Since `φ=2cos(π/5)`, its roots are `e^{±iπ/5}` in a scalar extension. Therefore every solution has period dividing ten with

```
x_{n+5}=−x_n,       x_{n+10}=x_n.
```

Equivalently, the two-register update matrix is
```
A = [[0,1],[-1,φ]],       A⁵=−I,       A¹⁰=I.
```

Because the pair comprises nonzero unit quaternions and `A⁵=-I`, its period is not five. There is no shorter positive return: any return `T^k(u,s)=(u,s)` would make `e^{ikπ/5}=1` on the real plane spanned by the two nonparallel adjacent vertices. Hence the orbit period is ten.

All 1,440 directed edges therefore partition into exactly `1440/10 = 144` disjoint directed cycles. The exact enumeration verifies this result directly.

## Two distinct golden recurrences, not one conflated operator

Book II established the Fibonacci-shift recurrence
```
E²−E−1=(E−φ)(E−ψ),
ψ=1−φ.
```
Its roots `φ` and `ψ` are real; `ψ=-1/φ`. The coefficient-pair map `(a,b)↦(b,a+b)` has determinant `−1` and is not a finite-order rotation.

The directed-edge continuation instead obeys
```
E²−φE+1=0.
```
Its two roots lie on the unit circle and its two-register transformation has determinant `+1`, with exact tenth-order closure. This is a **different polynomial and a different transformation**, although both are defined entirely using the same golden ring.

The distinction separates a Fibonacci amplitude-growth law from a golden phase-transport law. They are mathematically connected through the coefficient field but should not be identified with one another.

## Why this matters before node ordering

The directed-edge history is the fundamental state of this continuation: an ordered pair `(u,s)`, not a single chosen vertex or Hamiltonian index. Its reversible ten-step orbit and five-step antipodal property exist independently of any storage layout or vertex enumeration.

It provides a precise object against which subsequent orientation decompositions, inverse/conjugate transformations, and temporal-string operations can be compared. It does **not** determine six orientation families or prove that a ten-cycle is a physical time clock.

## Reproducibility

Exact integer-pair check: `verification/foundation_exact.py`, function `golden_edge_continuation_audit`. No floating-point tolerance or imported node order is required. The checker verifies all 1,440 transitions, all five-step antipodes and all 144 cycle lengths.
