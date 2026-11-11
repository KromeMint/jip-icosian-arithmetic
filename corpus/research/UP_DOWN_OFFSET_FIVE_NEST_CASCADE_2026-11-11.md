# Offset exchange and five-nest directional cascade — 2026-11-11

**Status:** numerical finite-carrier experiment plus exact consequences of the stated model. **No identification of scale nesting with clock ticks is established.**

## Source model

Use the 120 binary-icosahedral quaternions, the two-sided orbit permutation C(q)=g5 q g6 (g5^5=1, g6^3=-1), and two five-element ring sums U and D. Two **distinct readings** must be preserved:

- Fixed-frame: U_t=Σ_{u∈U}[C^t(u)], D_t=Σ_{d∈D}[C^t(d)].
- Moving-arbiter: ~U_t=Σ[g6^{-t} u g6^t], ~D_t=Σ[g6^{-t} d g6^t], using the reference station o_t=C^t(1).

The station-relative equality o_t^{-1} C^t(u)=g6^{-t} u g6^t follows by cancellation. Consequently the co-moving states repeat at three ticks because g6^3=-1 is central. This is **a conjugation period**, not an identified physical ternary field by itself.

Let Q_{k,j}=~U_k ~D_j, J_{k,j}=Q_{k,j}-Q_{j,k}. For a representative choice of g5,g6 and the local pentagon axis, a 30×30 exhaustive numerical-coordinate, integer-address group-algebra experiment found:

| Shift ℓ | five-shift phase 5ℓ | ||J_{0,5ℓ}||₁ |
|--:|--:|--:|
|0|0|0|
|1|5|30|
|2|10|30|
|3|15|0|
|4|20|30|
|5|25|30|
|6|30|0|

The zero every three shifts follows algebraically from g6^3=-1, because 5 is coprime to 3; the **numerical 30** is representative-specific. This is a comparison of clock-phase shifts, not yet a five-**edge** hop propagation calculation.

For A=J_{0,5}, B=J_{0,10}, the same representative experiment found:

- ||A||₁=||B||₁=30; ||A+B||₁=52; ||A−B||₁=40; hence A≠±B.
- The 25-dimensional quintet projector in the 120-site regular representation gives ⟨Π₅A,Π₅A⟩=⟨Π₅B,Π₅B⟩=41/12 and ⟨Π₅A,Π₅B⟩=−1/4.
- These are statements about a chosen numerical coordinate realization and exact matched group addresses. No silicon/RTL measurement was performed.

## Conditional one-tenth scale cascade

**Assumption S (unproved):** each successive radial nesting corresponds to five steps of the native two-sided clock, with per-nest amplitude 1/10; reverse nesting reverses the order in which the three co-moving residue classes occur. Under S, the signed direction-sensitive histories are exactly

```
F_down / ε = (10 A + B)/999
F_up   / ε = (10 B + A)/999
(F_down − F_up)/ε = (A−B)/111.
```

Derivation: the repeating sequence at ℓ=0,1,2,3,... is 0,A,B,0,A,B,... and weights are 10^{−ℓ}. Thus Σ_{m≥0}(A 10^{−(3m+1)}+B 10^{−(3m+2)})=(10A+B)/99.9? Correct evaluation: (A/10+B/100)/(1−1/1000)=(100A+10B)/999. **Attention to indexing:** a second allocation of ε/10 at the source would produce (10A+B)/999 instead. The latter convention was used in the earlier experimental script. Thus the displayed F expressions assume an **extra source-channel factor 1/10** in addition to the 10^{−ℓ} nesting weights. This convention must be kept explicit to avoid a factor-of-ten error.

With that convention, ⟨Π₅F_down,Π₅F_down⟩/ε² = ⟨Π₅F_up,Π₅F_up⟩/ε² ≈ 0.00034076452161203576 and ⟨Π₅(F_down−F_up),Π₅(F_down−F_up)⟩/ε² ≈ 0.0005951897843789735. These are **model observables**, not measured physical amplitudes.

## Exact versus open

Exact: the co-moving conjugation period divides 3, the exchange antisymmetry J_{k,j}=−J_{j,k}, and the algebraic geometric-series sum once nesting and normalization are stated.

Observed in representative numerical model: A and B inequivalent, projected inner products above, L1 values and 1,800 fixed/co-moving comparisons.

**Open:** (1) derive scale nest → 5 clock shifts from native arbiter transport; (2) compare actual one-edge-per-tick 600-cell propagative tick with two-sided C (they are not equal); (3) derive directional ε/10 transfer, and preservation or reversal at the five-**edge** antipodal fold; (4) test across all ring axes and all legal g5,g6 choices; (5) identify arbiter's actual co-resident observer rather than proxy.
