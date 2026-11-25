# Signed C4 interface readout, central spinor commutator, and half-clock ambiguity
**11 November 2026 — exact golden quaternion enumeration and finite-rank argument; physical source-response law remains open**

## 1. Objects, type and the central action
Let G=2I be the 120 unit golden quaternions and Z={1,-1}. Let R=G/Z be its 60 antipodal rays. Pick one representative q_i of every ray; a vertex-valued signal is f:G→K, where K has characteristic not 2 (e.g., integers, rational/golden limbs, or real-valued readout).

The antipodal exchange operator is (Sf)(q)=f(-q), S²=I. Its eigenspace decomposition is
  f_+=(f+Sf)/2, f_-=(f-Sf)/2,
each of dimension 60. On a representative pair define e_i=f(q_i)+f(-q_i) and o_i=f(q_i)-f(-q_i). S fixes e and negates o.

For each of 450 orthogonality edges {i,j} (one four-node C4 coset {q_i,-q_i,q_j,-q_j}), define the **unsigned** and **oriented signed** interface observations:
  U_ij=e_i+e_j,
  V_ij=o_i+o_j.
The sign convention q_i must be fixed and transported; the signs do **not** follow from an unoriented four-node set alone. Both are literal linear readouts, not assumed physical current or charge.

## 2. Complete observability of both channels
Let H be the 450×60 unsigned edge-to-vertex incidence matrix of the 60-ray orthogonality graph Γ, H_{edge,i}=1 when i is an endpoint. Then U=H e and V=H o.

Γ is connected and contains triangles (indeed 300). If Hx=0 then x_i=-x_j across every edge. An odd cycle forces all x along the cycle to vanish in characteristic not two, and connectivity forces x=0 everywhere. Hence
  rank(H)=60,
  rank(diag(H,H))=120.
Both e and o are exactly reconstructible from the full pair of observations over rational/real/golden data; this does **not** assert that the 900 raw interface values represent additional stored capacity or that an RTL datapath has been constructed.

**Caveat for characteristic 2:** plus equals minus; odd versus even is not separable by these definitions. Fixed-width signed lane arithmetic must preserve the distinction, avoid overflow, and specify scaling. The rank argument is over characteristic ≠2.

## 3. Exact quaternion commutator, and the unrelated flat loop
For any triangle of mutually orthogonal rays [p],[q],[r], put u=p^-1q and v=p^-1r. They are imaginary orthogonal unit quaternions, u²=v²=-1, uv=-vu; therefore [u,v]=uvu^-1v^-1=-1.
The ordinary oriented three-edge relative displacement product p^-1 q·q^-1 r·r^-1 p telescopes to +1. These are **different products**. The exact verifier exhaustively checks 300/300 triangles of Γ, with 450 edges and all 120 golden quaternions generated in Z[φ] integer-pair arithmetic.

The central group element -1 acts on vertex addresses by the antipodal swap, hence on readouts:
  U(Sf)=U(f), V(Sf)=-V(f).
The quaternionic commutator thus changes the sign of any nonzero odd C4 observation. It is undetectable to the even quotient, including the full 25D A5 temporal quintet. In particular **a pure even state gives V=0 before and after**: the readout's theoretical capability does not guarantee a signal exists.

## 4. A new exact ambiguity: half-clock and commutator share the same operator
For IAM's two-sided global clock C(q)=a q b with a^5=1, b^6=1, b³=-1, one has
  C^15(q)=a^15 q b^15=q(-1)=-q,
  C^30(q)=q.
This was checked on 120/120 vertices with an independent order-5/order-6 native-golden pair.

Consequently **the signed observation of a central commutator -1 has exactly the same sign signature as a fifteen-clock-step phase shift**:
  V([u,v]f) = -V(f) = V(C^15 f).
Thus an untagged signed interface measurement cannot identify whether the registered - sign arose from an independent-displacement commutator, a 15-step phase misalignment, or some other operator having the same action. Even combining all 450 signed and all 450 unsigned observations cannot distinguish histories that end in *identical 120-node states*. This is an observational equivalence, not data loss.

An external event/clock/transport history can disambiguate **if** it is independently trustworthy and the actual source-response dynamics are specified. At least retain source tick, step age, clock phase mod 30, odd/even sign convention, and readout pipeline age; the physics's causal one-hop lag is not identical with these phase/RTL lags.

## 5. Comparison with the flat Dic5 forbidden-pair connection
The 20 K6 triangles formed from six Dic5 orientation families have flat **coordinate-relabeling** holonomy. This is consistent with -1 on the distinct 300 Γ triangles of independent quaternion displacements. The former acts on six coset index sets; the latter acts on signed vertices. Neither observation by itself establishes nonlinear field curvature or a physical spin-2 excitation.

## 6. New exact negative controls and physical proof gates
- Nonzero signed-odd payload: 450/450 readouts reverse on S.
- Pure even payload: every signed readout zero; S cannot be detected.
- Pure odd payload: unsigned readouts zero; signed reversal remains.
- Rank: unsigned and signed edge incidence each rank 60 over characteristic≠2 by connected/odd-cycle proof.
- C^15(q)=-q for all 120 and C^30=I.
- Under a 15-phase history offset the *same* signed readings appear as after the central commutator: **no intrinsic state-only discriminator**.

**Still open:** an instantiated signed C4 RTL readout; orientation/phase event stamps with measured latency; independently specified lagged A2c apply–agree–arbitrate–transport rule; physical interpretation of any odd signal as charge, mass, gravitational radiation or other field. No resource, timing, power or empirical physics claim follows.

## 7. Reproduction
  python3 verification/verify_signed_c4_spinor_lag_2026_11_11.py
Uses only the standard library and exact integer pairs in Z[φ]. It checks multiplication closure (120×120), 300 Q8 commutators, 450 interface tests, exact graph connectivity, and clock central return.

Related:
- corpus/research/DIC5_FORBIDDEN_PAIR_FLAT_CONNECTION_Q8_TRIANGLE_SEPARATION_2026-11-11.md
- corpus/research/DIC5_TEMPORAL_QUINTET_60_RAY_SPECTRAL_BRIDGE_2026-11-11.md
- corpus/research/FIELD_COMMUTER_COMPARISON_RELAXATION_VS_REVERSIBLE_2026-11-11.md
- seven-books/books/03-forces-fields/chapters/NESTED_QUINTET_MASS_QUARK_AND_LAG_2026-11-11.md
