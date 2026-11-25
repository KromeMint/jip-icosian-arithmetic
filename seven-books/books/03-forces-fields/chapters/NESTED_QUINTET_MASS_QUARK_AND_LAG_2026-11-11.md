# Book III — Nested subgroup registration, the temporal quintet, quark seating, mass and lag
**11 November 2026 | Consolidated conceptual, mathematical and verification chapter**

## Scope and provenance
This is a synthesis of the preserved historical **Field Equations V3 (F3, F8, F12, F15–F16)**, **Rosetta Proof Ladder (R18–R20, R25–R26, R29b, R32–R40)**, **The Hunt Codex Part IV and Full Board**, **The Temporal Quintet**, and the November exact Dic5/24-cell/60-pair research. The source texts, including their errata, are not superseded. Identifying a finite-group register with a measured quark, mass, particle, force, or physical temporal process is a separate step. A complete physical lagged field-transition operator has **not** been recovered.

There are three different objects often called a tick:
1. The classical nearest-neighbour Markov relaxation P=A600/12: linear, noninvertible, 12 simultaneous neighbours.
2. A2b/F3 causal one-hop transport: the field's claimed local rule, requiring directional, typed, and time-lagged registration; **no unique field-state transition law is presently certified**.
3. The arithmetic beat C(q)=g5 q g6: bijective global group action, signed period 30, projective period 15; a C step is **not** a one-hop edge.

The orbital 30-anchor interpolator and the 216-plate permutation are further distinct engineering implementations. No host-language runtime is hardware utilization evidence.

## 1. The group and the correct quotient
Let G=2I be the binary icosahedral group of 120 unit quaternions; Z={±1} is its centre, and G/Z≅A5 consists of 60 rays [q]. Central-even and central-odd 120-node scalar functions have dimension 60 each. G has five binary tetrahedral subgroups 2T of order 24, each containing a normal quaternion Q8 of order 8, and six conjugate dicyclic subgroups Dic5 of order 20.

Dic5 is *dicyclic*, not dihedral: with a of order 10 and x of order 4,
a^10=1, x^2=a^5=-1, xax^-1=a^-1.
Its central quotient is D5 of order 10 (the dihedral group of the pentagon). Its two 10-vertex portions are distinct native nearest-edge decagons in the 600-cell, although the algebraic generator exchanging them need not itself be a chosen nearest-edge hop. Five 2T cosets partition the 120 nodes, as do six Dic5 cosets. Every unlike pair intersects in four vertices (two antipodal pairs, a C4 coset), giving 5×6×4=120. Across all supports there are 25 distinct 24-node cosets, 36 distinct 20-node cosets, 900 incidences and 450 distinct C4 cosets (each twice).

Proof route on A5: A4 is the quotient of 2T, and D5 is the quotient of Dic5. Their intersections have order two; the spinor preimages have order four. The independent verification uses all 60 even permutations of five symbols and checks all 900 intersections exactly.

## 2. The 60-ray orthogonality graph and the quintet
Define Γ on A5 by connecting x and y when x^-1 y is one of its 15 involutions. On original quaternions this means orthogonal antipodal axes, Re(q^-1 r)=0. Its integer adjacency B has degree 15 and 450 edges, with 75 edge-disjoint K4 and 300 triangles. Character theory (or the exact matrix annihilator)
B(B+5I)(B-3I)(B-15I)=0
gives spectrum 15(1), 3(25), 0(16), -5(18).

The exact projector onto the eigenvalue-3 space is
Pi5 = B(B+5I)(15I-B)/288,
with Pi5²=Pi5 and tr(Pi5)=25. The 5-dimensional irreducible representation occurs with multiplicity five in the regular 60-ray representation: 5×5=25. This is NOT the same as saying there are 25 separate particles.

The original 120-node nearest-edge adjacency A600, whose degree is 12, annihilates the antipodally even lift of this Pi5:
A600 L Pi5=0.
The same 25-space is therefore eigenvalue **3 of the orthogonality graph** but eigenvalue **zero of the nearest-neighbour graph**. Confusing these two adjacency operators would destroy the interpretation.

## 3. Exact six-channel Dic5 sewing and its inverse
Index the six D5 subgroup families i=1..6. Each has six disjoint left cosets of size ten on A5. Let Bi be the 60×6 zero-one coset incidence matrix. Then Bi^T Bi=10 I6. Let Q6=I6-J6/6 be the zero-sum orientation projector and define
Ti=Bi Q6 / sqrt(10),    Pi=Ti Ti^T=(Bi Q6 Bi^T)/10.
Each Pi is rank five, Pi²=Pi and Pi5 Pi=Pi: the nonconstant part of each six-coset partition lies in the global temporal-quintet sector.

**Exact sewing identities, checked over rational matrices**:
sum_(i=1)^6 Pi = (6/5) Pi5
and for i≠j: Pi Pj Pi = Pi/25.
The 15 latter identities imply equal principal-angle cosines 1/5 between distinct five-dimensional channel images. The full six-channel frame gives
Pi5 f = (5/6) sum_i Pi f.
More surprisingly **any five** suffice. If subsystem m is omitted and Y=sum_(i≠m) Pi f, then
Pi5 f = (5/6)(I+5 Pm)Y.
Proof: Y=((6/5)Pi5-Pm)f. Since Pi5 Pm=Pm, multiplication by I+5Pm gives (6/5)Pi5 f. This is an exact operator reconstruction, not merely a rank argument. Applying Pm to reconstructed Y is mathematical postprocessing; it is not evidence of a free sixth hardware datapath.

The 25 24-cell support indicators lie instead in the constant plus B-eigenvalue-zero sector, rank 1+16=17. Dic5 support sums span 1+25=26, and together the two families span 1+16+25=42 dimensions. The 450 unsigned C4 interface sums span all 60 central-even dimensions; consistently oriented signed counterparts can span the 60 central-odd dimensions. Overcomplete observation is not additional storage.

## 4. Five Q8 pairings: orientation algebra, not a new native group
Each of the five Q8 subgroups has three C4 subgroups. Each C4 lies in exactly two of the six Dic5 subgroup orientations. Therefore each Q8 gives a perfect matching of the six orientations, and the five matchings form a one-factorization of K6: fifteen edges, no repeats.

Let Mi be the 6×6 permutation that swaps the three matched pairs in Q8 orientation i. Then Mi²=I and sum_i Mi=J-I. On the six-orientation space R6=1⊕V5,
E=(I+sum_i Mi)/6=J/6  (rank 1),
Q=I-E (rank 5).
E annihilates quintet variation; Q selects it. Retaining all separate swap channels is lossless, whereas storing only E x loses V5. For distinct i,j, (Mi Mj)^3=I; the abstract five swaps generate S6 (order 720). **S6 here is a combinatorial coordinate permutation group**, not a claim of 720 newly available 2I quaternion elements or already routed FPGA instructions.

## 5. The 300 crossings and spinor sign
A Q8 coset has four projective addresses, furnishing a maximal K4 and four triangles. There are 5×15=75 such K4s and 75×4=300 triangles.

For any triangle of mutually orthogonal projective axes p,q,r, put u=p^-1 q and v=p^-1 r. Then u²=v²=-1 and uv=-vu, so
[u,v]=uvu^-1 v^-1=-1.
This is a commutator of **independent local displacements**. The ordinary cyclic edge-product
(p^-1 q)(q^-1 r)(r^-1 p)=+1
telescopes. The former exposes the central spinorial sign; the latter is flat. Because the quintet factors through A5, -1 acts trivially on it. A signed spinorial-sensitive register is needed to detect that sign. Do not claim the triangles alone prove gauge curvature.

## 6. Original native mass and persistence laws, correctly scoped
Historical F15/R26 defines the dimensionless matter-register invariant
m_d=sqrt(abs(lambda_d lambda_d^sigma))
and the Galois-asymmetric amplification r_d=lambda_d/lambda_d^sigma, with sigma(phi)=1-phi.
The four matter-lattice sectors 1,3,3',5 have neighbour-class eigenvalues 12, 4phi, -4/phi, 0 and thus m={12,4,4,0}. In particular m_3=m_3'=4 while m_5=0.

This is an **invariant derived from a chosen adjacency spectrum and chosen mass definition**, not yet a prediction of SI rest masses. The equality of triplet values is an exact Galois-pair result. On the full nine-irreducible representation spectrum the historical extension gives values {12,6,6,4,4,3,3,0,2}, with ordering tied to the corresponding representations.

R40 defines spectral persistence for normalized averaging:
tau_d=1/(1-lambda_d/12).
The slow nontrivial phi/2 eigenvalue belongs to a spinor-2 sector, tau_2=2phi², whereas lambda_5=0 gives tau_5=1. The coupling identity G_nat=kappa tau_2=2phi² pi²/9 with kappa=(pi/3)² is algebraically exact. The proposed field equation (curv_e-Lambda)=G_nat rhohat_e requires a source-to-curvature constitutive operator and independent physical validation. The original R40 printed universal golden pair law tau_d tau_d^sigma=d²/(d²-d-1) is **false** for d=4,5,6 (foundation audit A-02); retain only separately proved special cases.

Averaging kills the quintet; group translations preserve it. Calling the zero eigenvalue a physical massless temporal particle is a **model identification**, not a consequence of the spectral theorem. The historical birth multiplicities <chi2^n,chi5> for n=1..8 are (0,0,0,1,0,5,0,21). The central parity explains vanishing for odd n and the first appearance at fourth order. The physical spin-2/graviton/fifth-force label remains open.

## 7. Quark seating and composite selectors
In the original Codex's thirty order-four equatorial belt seats, three ten-seat polar witness rings give the exact incidence partition
30=6 dark (zero-ring) + 18 private (one-ring) + 6 shared (two-ring),
with 18 private seats = three colour-related hexads of six seats. The six-seat hexad contains three antipodal pairs, so a physical six-flavour/antiquark assignment must separately specify orientation, generation and seat roles. The 2+4 anatomy is historical and its colour-labeling reconciliation is still open.

An order-three conjugation cycles the three hexads; the historical colour/outer-generation gradings are distinct constructions, with an abstract Weyl-Heisenberg pair on C³ satisfying DP=omega PD. Threefold colour geometry and Lie-algebra closure do NOT alone establish physical SU(3) QCD. Exact singlet multiplicities in the historical character study include one invariant in 3⊗3⊗3 and one in 3'⊗3'⊗3'; mixed channels have specified null cases. The arithmetic budget 3×m3=12 is an internal register identity, **not** a predicted proton mass or confinement proof.

The within-family amplitude model a_k=1+A cos(2pi k/3+delta) obeys Q=sum(a_k²)/(sum a_k)²=1/3+A²/6; amplitude choices for colourless/coloured channels and phase delta are further model premises. The original one-phase quark mass snapshot was **rejected by the corpus's own comparison**. The quark running/rung flow, exact six-flavour mapping, composite binding, and measured mass predictions remain open.

## 8. Lag, field type, and how to avoid a false result
**Do not identify distinct lags.** Historical F3 gives a one-nearest-neighbour-per-causal-tick claim and diameter five. The group clock C has C^15(q)=-q and C^30(q)=q. A seam relation between forward and inverse arms has a *relative clock offset* of 28≡-2 (mod 30). Historical phase metering uses an extremal winding budget eta(W)=9 and a standing-lag sag correction: neither is proven equal to two group ticks, five hops, or silicon readout latency.

The implemented 216-plate RTL applies a one-shot post-tick register override: after N commanded transport ticks, the difference has N-1 subsequent permutation transports. Its addressed readout has four separately registered selection stages. These are implementation latencies, NOT a derivation of F3's physical lag.

A directional one-hop right translation Rh:q↦qh with h nearest-neighbour is an invertible permutation and commutes with Pi5, while A600 Pi5=0 results from collapsing all directions into the neighbor sum. Therefore delayed directional histories may retain and then cancel quintet contributions without transferring their sector. A nonuniform vertex gate can mix sectors, and a central-odd sign mask transfers even inputs to the odd carrier. **These are algebraic tests on explicitly chosen operators**, not the as-yet-unidentified actual apply/agree/arbitrate/transport physical rule.

For every future source-response witness, record (source tick, transport age, arrival tick, H30 phase, readout-pipeline age), separate even/odd vertex channels and oriented edge circulation, and compare to a true independently sourced physical observation. A finite-group projection does not reconstruct arbitrary 720-edge circulations without edge/face data.

## 9. Proof and verification status
- **Exact:** A5 subgroup and coset counts; 5×6×2 ray intersections; B spectrum/projector; six rank-five Pic; all fifteen isoclinic identities; all six five-channel recovery formulas; five Q8 matchings; combinatorial S6; left/right equivariance. See verification/verify_nested_quintet_mass_2026_11_11.py.
- **Exact from existing corpus, not retested in this new script:** original 120-node neighbour spectrum/mass character derivations; 30-seat quark-belt geometry; 300 triangle commutators; proposed amplitude identities. Their historical source paths are listed below.
- **Proven only for stated candidate operators:** reversible one-hop quintet invariance, local sector mixing, delay cancellation.
- **Open:** physical field transition and lag; mass imprint into curvature; experimental quark map, running, QCD dynamics, spin/force identification; FPGA implementation and utilization of these new algebraic transforms.

## Reproduction
Run: python3 verification/verify_nested_quintet_mass_2026_11_11.py
Requires SymPy; all 60×60 group, incidence, projector and equivariance assertions are exact integer/rational arithmetic. Run also the pre-existing verification/verify_dic20_quintet_bridge_2026_11_11.py for an independent coordinate reconstruction and verification/verify_sewn_60_pair_clock_decagon_commutator_2026_11_11.py for native clock and commutator geometry.

Primary preserved textual sources (historical, not rewritten):
- corpus/historical_transcriptions/C-PrimeFramework_FieldEquationsV_3.docx.md
- corpus/historical_transcriptions/Rosetta_ProofLadder.docx.md
- corpus/historical_transcriptions/The_Hunt_Codex.docx.md
- corpus/historical_transcriptions/The_Temporal_Quintet.docx.md
- corpus/audits/FOUNDATION_AUDIT_2026-11-10.md
- corpus/research/DIC5_TEMPORAL_QUINTET_60_RAY_SPECTRAL_BRIDGE_2026-11-11.md
- corpus/research/FIELD_COMMUTER_COMPARISON_RELAXATION_VS_REVERSIBLE_2026-11-11.md


## 10. Added exact theorem: excluded Dic5 coset pairs and lagged quintet observation

For any two **different** D5 subgroup orientations H_i,H_j in A5, H_i intersection H_j is C2. Any intersection of left cosets gH_i and kH_j is therefore either empty or has exactly two projective addresses. Each ten-ray coset intersects precisely five of the opposite family's six cosets, and exactly one is forbidden. Consequently the cross-incidence of the two 60×6 coset matrices is

    B_i^T B_j=2(J-S_ij)

with S_ij a 6×6 permutation matrix, a purely combinatorial obstruction to arbitrary cross-subgroup seating.

Centering both six-orientation registers using Q=I-J/6 gives

    (B_i Q)^T (B_j Q)/10=-(1/5) Q S_ij Q.

Since S_ij is orthogonal on the zero-sum five-space, the five principal-angle cosines are all 1/5. This supplies an elementary subgroup proof of the isoclinic projector identity P_i P_j P_i=P_i/25 originally established by exact 60×60 matrix calculation.

**Observation timing theorem.** Suppose, as an explicit *control model*, the entire carrier state evolves only by the reversible global arithmetic clock C=L_a R_b, and observations y_i=P_i x_(t−tau_i) are made at different epochs. Transporting each y_i to the common epoch t conjugates its projector to P_(sigma^tau_i(i)), where sigma is the six-family permutation induced by the right clock arm. The projective order-three arm permutes the six Dic5 subgroup families in two disjoint three-cycles.

Therefore six initially distinct labels need **not** remain six distinct quintet subspaces after phase alignment. Exact counterexample: six ages (0,0,1,1,2,2) under one canonical labeling yield just two aligned subgroup families and rank **10**, despite six uncorrupted readings. Every collection of k distinct aligned Dic5 family subspaces has rank min(5k,25), as checked for all 63 nonempty subsets; hence reconstruction of the full 25-space requires at least five distinct families **at the same registered phase**.

**Boundary:** the theorem is valid for the stated reversible C-clock transport and chosen observations, not yet for the physical lagged F3/A2c source-response law. This is an observation-coverage failure, not erasure of the carrier state itself. The group-clock lag is separate from causal nearest-neighbor hop age, eta(W)=9 standing lag, post-tick injection offset and four-register silicon readout.

Proof and counterexample: [Dic5 exclusion and lag theorem](../../../../corpus/research/DIC5_FORBIDDEN_COSET_PAIRS_AND_LAGGED_QUINTET_ERASURE_2026-11-11.md). Independent exact verifier: `verification/verify_dic5_phase_lag_2026_11_11.py`.


## 10. New no-go/closure: forbidden Dic5 pair connection has no index curvature

The fifteen excluded cross-coset pairings from §3 are not independent noncommuting holonomies. Every left coset gD_i has a canonical six-orientation label gD_i g^{-1}. Its unique forbidden D_j coset carries the *same* canonical label. Therefore the comparison map is F_ij=ell_j^{-1}ell_i, and for every triple F_ki F_jk F_ij=I. The exact A5 verifier checks all 20 unoriented triangles (120 directed) and all ordered 4-cycles. The five Q8/V4 matchings do colour the 15 edges of the six-family K6 and generate the abstract S6 swap group. However the Q8 independent-displacement sign [u,v]=-1 concerns the DIFFERENT 300 triangles of the 60-ray orthogonality graph, and cannot be inferred from the flat forbidden-coset address changes. See [full proof](../../../../corpus/research/DIC5_FORBIDDEN_PAIR_FLAT_CONNECTION_Q8_TRIANGLE_SEPARATION_2026-11-11.md) and [self-contained exact verification](../../../../verification/verify_dic5_forbidden_connection_2026_11_11.py). All lag, quintet, quark and mass physical interpretation boundaries above stand unchanged.


## 11. Signed C4 detector and a clock/commutator ambiguity

On the 120 original vertices, antipodal exchange S(f)(q)=f(-q) fixes the central-even 60-space and negates the central-odd 60-space. The 450 C4 interface sums with consistently chosen ray representatives are a full-rank signless incidence readout of each 60-space: a connected graph with triangles has incidence rank 60 over characteristic other than 2. In particular, the signed C4 observations change sign under an independent Q8 displacement commutator [u,v]=-1, established for all 300 orthogonality-ray triangles, but unsigned observations do not. The actual global clock also satisfies C^15=-1; **signed state alone cannot distinguish a central commutator from a 15-step clock-phase offset**. Independent event timestamps and correct 30-phase registration are required, beyond payload reconstruction. This does not derive the F3 physical lag law. Full proof: [signed C4 spinor commutator and half-clock lag](../../../../corpus/research/SIGNED_C4_SPINOR_COMMUTATOR_AND_HALF_CLOCK_LAG_2026-11-11.md), exact witness [verification](../../../../verification/verify_signed_c4_spinor_lag_2026_11_11.py).


## 12. Two-arm forward/inverse clock: central-sign no-go and staged event witness

Let S(q)=-q and C(q)=g5 q g6. S=C^15 and S commutes with both C and C^-1. Hence for every t, C^t S=C^(t+15) and C^-t S=C^-(t+15). Even simultaneous signed C4 readouts of *both* forward/up and inverse/down streams therefore cannot distinguish an already-completed Q8 central commutator from a 15-step clock-phase offset. In contrast, a separately measured ordered commutator prefix (1,u,uv,uvu^-1,-1), with imaginary orthogonal u,v, differs from the completed -1 state at stages 1,2,3 and is recoverable from the jointly full-rank signed+unsigned C4 readouts. Those order-four displacement factors are **not** single native 600-cell neighbor hops; no physical F3 timing follows. Detailed theorem: [two-arm clock history and no-go](../../../../corpus/research/FORWARD_INVERSE_CLOCK_SPINOR_EVENT_HISTORY_NO_GO_2026-11-11.md); [exact witness](../../../../verification/verify_forward_inverse_spinor_history_2026_11_11.py).
