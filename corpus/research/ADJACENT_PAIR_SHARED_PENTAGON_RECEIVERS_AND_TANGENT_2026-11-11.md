# Adjacent source pair: shared pentagon, offset receivers, and golden tangent correlation
**2026-11-11 · research continuation of the five-hop / ε fold note**

## Exact local incidence: all adjacent pairs
Let `V` denote the 120 600-cell unit quaternion vertices and `N(q)` the 12 immediate neighbors. For every adjacent pair `q~r`,
```
|N(q) ∩ N(r)| = 5.
```
The five shared neighbors induce an ordinary pentagonal 5-cycle in the 600-cell edge graph. A direct enumeration checked all 720 undirected edges. When local polar axes are oriented along the connecting edge, the edge-facing up rings of both source nodes consist of the *same five absolute vertex addresses*, although each local quaternion reference is different. Under the global two-sided clock `C(q)=g5*q*g6`, the shared pentagon remains a shared pentagon when **both sources advance at the same clock phase**, for each of the 30 phases. This follows because simultaneous left/right multiplication is an isometry of the 600-cell embedding and preserves nearest-neighbor adjacency.

## Conditional simultaneous scalar allocation
The proposed field rule assigns `w=ε/10` to each of ten nonpolar ring channels. Two adjacent vertices then each send `w` to each of the five common receivers. Each shared receiver gets `2w=ε/5` as an unsigned scalar budget, for a total of `ε` over the common pentagon. These values are **conditional on adopting that field distribution rule**, not physically measured forces or demonstrated angular holonomies. Scalar accumulation does not force aligned vector accumulation.

## Native golden tangent theorem
Let `x ∈ N(q)∩N(r)`. The three unit four-vectors satisfy
```
q·r = q·x = r·x = c,     c = φ/2 = cos(π/5).
```
Define incoming unit tangent vectors at `x` on the round 3-sphere:
```
t_q = (c x - q)/sqrt(1-c²),
t_r = (c x - r)/sqrt(1-c²).
```
Then by direct expansion
```
t_q·t_r = (c-c²)/(1-c²) = c/(1+c) = φ/(φ+2) = 1/sqrt(5).
```
This is exact for **each of the five receivers**, and indeed for every triangular face of the nearest-neighbor 600-cell graph. The arrival angle is `acos(1/sqrt(5)) = 63.4349488229... degrees`.

**Conditional vector-field corollary.** If equal-magnitude incoming vector contributions are `w*t_q,w*t_r`, the norm of their sum is `w*sqrt(2+2/sqrt(5))`, whereas the norm of their difference is `w*sqrt(2-2/sqrt(5))`. Neither norm equals the unsigned scalar channel budget `2w`. Which sign/transport applies to actual IAM frustration is an outstanding physical field-law question.

## Clock-offset receiver census: two different coordinate comparisons
The co-moving common-reference rings were compared as 120-address indicator vectors for all 30 offsets and four ring pairings:
- `Uq(t) vs Ur(t+Δ)`: five shared relative addresses for `Δ≡0 mod3`, two for `Δ≠0 mod3`. Corresponding conditional receiver histograms: `(five double, zero single)` versus `(two double, six single)`.
- `Dq(t) vs Ur(t+Δ)`: zero shared relative addresses at `Δ≡0 mod3`, two otherwise.
- `Uq(t) vs Dr(t+Δ)` and `Dq(t) vs Dr(t+Δ)`: no shared relative addresses in the tested representative configuration.

**Vital limitation:** these are *co-moving registered* address coincidences, not automatically the same physical 600-cell vertex at two different clock phases. For example, absolute Uq phase-zero versus Ur phase-one have **zero** shared vertex IDs even though the co-moving comparison has two. Actual temporal delivery requires an explicit causal transport address map. The zero/2/5 coincidence pattern in one chosen common frame must not be treated as a verified propagation signal or as additional evidence of the five-hop fold.

The ordered group-algebra products and their quintet signatures are a different observable from receiving-address coincidences; keep their registers separately typed.

## Antipodal shared-pentagon projection
Let `P = sum_{x∈N(q)∩N(r)} δ_x`; let `-P = sum δ_{-x}`. The two five-address supports are disjoint, but the 5-sector character satisfies `χ5(-g)=χ5(g)`. Hence
```
Π5(P - (-P)) = 0,     ||Π5(P+(-P))||² = 5/2.
```
The verified normalization is `||Π5 P||²=5/8`. Thus the quintet **cannot distinguish** antipodal paired receiving surfaces by their projected state, while the 120-address substrate still distinguishes them. Antipodal identification is not proof that a causal upward arrow becomes a downward arrow, nor of physical reflection of flux.

## Required next law-of-motion experiment
1. Specify the transported local field as scalar, vector, quaternion, or representation-valued object. Preserve separate even/odd signatures.
2. Define registration from the actual edge connection/arbiter, not by applying independent clock phase as though it were graph-edge propagation.
3. Propagate both sources to the same receiving vertex and compare their transported values *at the same reception event*.
4. Run all edges, every pentagonal receiver, all permitted relative phases, both spins, and polar controls. Check whether the orientation-even part reinforces while orientation-odd part cancels or is rotated.
5. Compare the resulting native graph-fold state with the independently computed clock-offset J(k,j) and with the conditional 1/10 scale nesting; derive the transport coupling rather than assuming its desired five-phase value.

### Reproduction note
The local experiment `iam_shared_pentagon_receivers.py` and its CSV have been generated in the conversation working environment. Exact group-address comparisons are made after rounding the 120-vertex coordinate realization to a unique address. Group and character computations use integer matrices. This document records derivations and checked census results; the local script should be incorporated into repository verification separately before promoting this to an integrated proof chapter.
