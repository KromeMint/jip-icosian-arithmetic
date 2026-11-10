# Foundation 0 — native arithmetic and quaternion-string identities

*Independent first-pass derivation, not a claim of full historical corpus reconstruction.*

## 1. Golden number ring

Let `φ=(1+√5)/2`. Its minimal polynomial is `φ²−φ−1=0`. Represent `a+bφ` by `(a,b)`, with integers `a,b`.

```
(a,b)+(c,d)=(a+c,b+d)
(a,b)(c,d)=(ac+bd, ad+bc+bd)
φ(a,b)=(b,a+b)
φ⁻¹(a,b)=(b−a,a)
```

**Proof of product.** Expand `(a+bφ)(c+dφ)=ac+(ad+bc)φ+bdφ²`; substitute `φ²=φ+1`.

**Proof of lane shift.** `φ(a+bφ)=b+(a+b)φ`. Since `φ⁻¹=φ−1`, `(φ−1)(a+bφ)=(b−a)+aφ`. Applying the two maps in succession restores `(a,b)` exactly.

`Z[φ]` is a ring, while `Q(φ)` is its field of fractions. Arbitrary nonzero division is justified in the field, not automatically in the integer ring.

## 2. Galois action
Let `ψ=1−φ`, the conjugate algebraic root. The field involution `σ` has
```
σ(a+bφ)=(a+b)−bφ.
```
This changes the coefficient field; it is **not** quaternion conjugation.

## 3. Quaternion algebra
Let `K=Q(φ)` and `H_K=K+Ki+Kj+Kk`, with `i²=j²=k²=ijk=−1`. For `q=w+xi+yj+zk`,
```
conj(q)=w−xi−yj−zk
N(q)=q conj(q)=w²+x²+y²+z²
q⁻¹=conj(q)/N(q), if q≠0.
```
As `K⊂R`, the norm is positive for nonzero quaternions.

Write `p=(a,u)`, `q=(b,v)` with vectors `u,v∈K³`. Then
```
pq=(ab−u·v, av+bu+u×v).
qp=(ab−u·v, av+bu−u×v).
pq−qp=(0,2u×v).
```
Thus multiplication order can change the result.

## 4. Conjugation is order reversing
```
conj(pq)=conj(q)conj(p)
conj(q₀q₁…qₙ)=conj(qₙ)…conj(q₁)conj(q₀).
```
Proof: use the vector form of multiplication above; the scalar is unchanged and the vector sign flips because `v×u=−u×v`. Induct across the ordered product.

The inverse of a product is
```
(q₀q₁…qₙ)⁻¹=qₙ⁻¹…q₁⁻¹q₀⁻¹.
```
For unit quaternion factors, each `qⱼ⁻¹=conj(qⱼ)`. But an elementwise-conjugated string in original order is **not** generally the conjugate of its ordered total product.

## 5. Connection to difference strings
For any quaternion-valued string `s(n)`, the forward difference `Δs(n)=s(n+1)−s(n)` is valid under quaternion addition. Its integer-binomial iteration is unchanged. Multiplicative constructions are not generally commutative and need their own ordered derivations.

## 6. Deferred
Construction of the complete 600-cell, node enumeration, orientation classification, physical field equations, and computation are deliberately not asserted here. The next foundations must recover the full original source derivations before those are synthesized.
