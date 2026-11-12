# Forward/up and inverse/down clocks: exact central-sign no-go and staged-event witness

**Research continuation, 2026-11-11.** An exact mathematical test of two-sided IAM clock history against a Q8 displacement commutator, using 120 native Z[phi] quaternions. It **does not** identify or simulate the unknown physical F3/A2c apply/agree/arbitrate field transition.

## 1. Independent definitions and timing types
Let G=2I (120 vertices), let z=-1 its central involution, and define S(q)=zq=-q. Let C(q)=a q b with a of order five and b of order six, b^3=z. Since left and right actions commute, C^15=S and C^30=I. Inverse arm C^-1(q)=a^-1 q b^-1.

A signed vertex field f:G->K (char K≠2) has even and odd coordinates on 60 rays: e_i=f(q_i)+f(-q_i), o_i=f(q_i)-f(-q_i). The 450 orthogonality-graph C4 interfaces read U_ij=e_i+e_j, V_ij=o_i+o_j. Connectivity plus 300 triangles make the signless incidence map rank 60, hence (U,V) recovers the full 120-coordinate field. Yet full state recovery is NOT full event-history recovery.

Time labels must be distinct: k_clock (integer clock phase modulo30), k_source (event-generation tick), k_age (one-hop causal age), k_stage (position within any independently staged commutator), k_read (registered readout pipeline latency). The latter three are **not** algebraically equated to the clock phase.

## 2. The exact no-go theorem
Because z lies in the center, SC=CS and SC^-1=C^-1 S. Since S=C^15, for all q and t,
\[
\boxed{C^t(Sq)=C^{t+15}(q),\qquad C^{-t}(Sq)=C^{-(t+15)}(q).}
\]
The same identities hold on *any* vertex-data field under the induced permutation action, and therefore on every signed/unsigned C4 observation. A **completed** independent-displacement commutator [u,v]=z produces the same final transform as an already accrued fifteen-step phase offset. No two-arm time series generated **only from that completed state** can infer which physical event produced it. This is a non-identifiability theorem, not a failure of information preservation.

Exact control: 120/120 vertices, 31 sampled phases t=0..30 on forward and inverse arms, plus joint 450+450 interface outputs; all identities pass in the corresponding native-golden witness.

## 3. A staged commutator has a different observable history
Take a triangle of orthogonal projective rays [p],[q],[r]. Let u=p^-1q and v=p^-1r, so u²=v²=z and uv=-vu. Its four **ordered** independent-displacement stages are
\[
h_0=1,\quad h_1=u,\quad h_2=uv,\quad
h_3=uvu^{-1},\quad h_4=uvu^{-1}v^{-1}=z.
\]
For k=1,2,3, h_k≠z and h_k≠1. A tagged nondegenerate full 120-coordinate state moved by R_(h_k) has different signed+unsigned C4 observations from one already moved by R_z. Thus IF the four intermediate stages are separately time-resolved and the controls are known, their histories distinguish the processes, although the final state does not.

Native exact controls: for each of the 300 orthogonality triangles, the Q8 commutator is z and the ordinary geometric edge-loop product telescopes to +1. One representative Q8 stage sequence was compared with a fully completed central reversal, yielding different joint signed C4 readings at stages 1,2,3 and identical central group action at stage 4.

**Essential locality caveat:** u and v have quaternion real part zero (order four). They are orthogonality displacements, not nearest-neighbor 600-cell edges (which have dot/real part phi/2). Calling the four commutator factors “four physical causal hops” would be false. Decomposing these factors into native F3 edge paths, and establishing their actual arrival times and arbitration, is a separate unsolved task.

## 4. What forward/inverse together can and cannot do
The two arms have exactly complementary clock indices: C^t and C^-t. Their signed half-returns are both z. Adding the inverse arm is useful for *consistency verification of a separately specified event chronology*, but not for extracting independent provenance from a state when z=C^15.

To distinguish a genuine Q8 staged event from a clock phase offset in IAM physics, one needs a source/event witness independent of final state, plus a validated physical transport/decomposition. Examples of candidate observables are a time-stamped edge-current circulation (full edge information requires divergence plus face curl, not vertex quintet alone) and a registered applied/agree/arbiter decision history. Neither is proved to be part of present RTL by this test.

## 5. Verification and boundaries
The exact native-golden test is `verification/verify_forward_inverse_spinor_history_2026_11_11.py`. It checks: full 120-vertex group closure; all 300 orthogonality triangle commutators; the 450 interface even/odd parity behavior; forward and inverse clock half/full return; two-arm t=0..30 phase equivalence on 120 vertices; observable distinctness at three intermediate Q8 stages; and the locality negative control.

**Proved:** the central sign and half-clock are the same action; two-arm post-event phase ambiguity is unavoidable from final state alone; independently observed intermediate stages can distinguish histories.

**Not proved:** the F3 physical one-hop state update, its lag, an RTL event-trace port, a QCD/gauge force interpretation, or that an observed antipodal sign uniquely identifies a new particle.
