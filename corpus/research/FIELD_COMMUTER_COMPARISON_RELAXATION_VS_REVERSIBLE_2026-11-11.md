# Native field commuter comparison: clock, decagon, relaxation, and reversible causal transport
**2026-11-11 | independent carrier tests, source-typed field boundaries**

## Historical field definitions recovered, not replaced
The original `KromeMint/prime-framework-physics` Proof Ladder (derived sidecar `_sidecars/history/rosetta-2026-08-04/Corpus To Be Consolidated/5 - C-PrimeFramework_ProofLadder.docx.md`) distinguishes:
- **A2b/R7**: one nearest-neighbor adjacency transfer per causal tick; 5-hop graph diameter.
- **R6**: classical marginal relaxation, det=0 and eigenvalue contraction φ/2; this is deliberately noninvertible.
- **R8**: global two-sided clock `C(q)=g5*q*g6`, order30, is an arithmetic permutation and cross-scale beat, **not automatically one local edge transfer**.
- **R9**: separate frustration-deficit, registered-information density, and lag/temporal fields.
- **R15/F11**: `(curv_e-Λ)=G_nat rhohat_e`, with `rhohat_e=S(rho_e||Haar)-<S>`. The ladder explicitly calls the susceptibility relation a defining/conditional relation; there is not yet a unique source-dependent causal propagation operator.
This note respects the corpus' original ontology rather than replacing its field equations with a toy model.

## A. Check on the actual local directed U/D edge-field family
For any chosen right-relative pole h among the twelve nearest neighbor icosians, define on each directed parent edge q->r the label f_h(q,r)=+1 or -1 according to which of the two five-rings the edge occupies relative to qh, and 0 on the polar pair. All 12 f_h are antisymmetric in edge orientation, have exactly five plus, five minus and two zero directions at every node, and satisfy vertex divergence zero. Their span on 720 undirected oriented edge coordinates has dimension 6.

The independent geometric right translation `D_t(q)=q*t` obeys the *exact field covariance*
    f_h(q,r)=f_(t^-1 h t)(D_t(q),D_t(r)).
The global clock `C(q)=a*q*b` similarly obeys
    f_h(q,r)=f_(b^-1 h b)(C(q),C(r)).
Exhaustive test: all 12 pole choices × 1,440 directed edges = 17,280/17,280 comparisons for each of clock and a nearest-edge decagon generator, zero mismatches. ALL 12 native nearest-edge t choices also pass.

**Crucial type and parity distinction:** As an oriented 1-cochain f(q,r)=-f(r,q), yet under simultaneous antipodal exchange of both edge endpoints, f(-q,-r)=f(q,r). Thus it is EDGE-ORIENTATION ODD but ANTIPODAL EVEN. The two signs MUST NOT be conflated. Its vertex divergence is identically zero, so scalar vertex density readouts of divergence alone cannot reconstruct its nonzero circulations. The 60-ray quintet vertex projection cannot even be applied directly to this edge-typed object without a chosen vertex readout map.

## B. Independent field commutator census
Let K=C D_t C^-1 D_t^-1=R_(t^-1 b^-1 t b). For twelve actual nearest-edge order-ten t, its quotient order is three in six cases and five in six cases. In the six-dimensional real edge-flow family, the induced orientation-preserving signed permutation representation has, FOR EITHER family:
    6 = 2 stationary modes + 4 moving modes.
Verified by the exact finite-order averaging projector `(I+K+...+K^(m-1))/m`. Compare with the scalar 60-ray temporal quintet under K:
    25 = 5 stationary + 20 moving.
The decompositions differ because the group acts on DIFFERENT REGISTER TYPES, while both are invariant under the same exact commutator. This is a direct and meaningful commuter comparison.

## C. Existing adjacency relaxation kills the quintet
Let A600 be the 120×120 graph nearest-neighbor adjacency, A_perp the 60-ray orthogonality adjacency, and Q5=A_perp(A_perp+5I)(15I-A_perp), so Pi5=Q5/288. Let L be the 120×60 even lift `L(q,[r])=1 if [q]=[r]`. Direct integer-matrix verification establishes
    A600 * L * Q5 = 0 (all 120×60 entries).
So on vertex scalars, the 25-dimensional temporal quintet is a ZERO-EIGENVALUE sector of A600, although it is an eigenvalue-3 sector of the DIFFERENT orthogonality graph A_perp. It is killed in one averaging application P=A600/12, exactly as anticipated by R6's noninvertible statement. The reversible clock, Dic5 transports and their generated group preserve the quintet sector. CONCLUSION: R6 relaxation and information-preserving transport must remain distinct channels.

## D. Alternative causal commuter: a two-time-slice reversible wave String
Consider the explicit HYPOTHETICAL local update for arbitrary signed 120-vertex register data:
    x_(t+1)=P*x_t-x_(t-1),     P=A600/12.
In block form `[x_(t+1);x_t]=[[P,-I],[I,0]][x_t;x_(t-1)]`.
Its inverse is `[x_t;x_(t-1)]=[[0,I],[-I,P]][x_(t+1);x_t]`. This uses only the twelve nearest neighbors plus one preceding local time slice. It is exactly reversible on 240 scalar temporal coordinates.

The conserved quadratic invariant is
    E(x,z)=||x||²+||z||²-<x,Pz>.
Since ||P||2=1, `E` is positive definite (eigenvalue bounds of its 240×240 metric: 1±||P||/2, i.e. 1/2 to 3/2). Direct algebra verifies E(Px-z,x)=E(x,z). Tested five random 50-tick runs and inverse steps.

On the pure 25-dimensional quintet, Px=0, so with previous slice zero the CURRENT register follows
    x0,0,-x0,0,x0,...
It is NOT lost: the second slice retains it while the first is zero. One pure quintet gives an exactly 4-periodic sub-String under this candidate. P and its two-slice extension commute with global clock and every native Dic5 graph isometry because all preserve A600.

**Negative control/limitations:** This wave update does NOT preserve nonnegative probabilities: from a single vertex probability δ with previous slice zero, the second updated slice has entry -11/12 at the original vertex, and the total sum is approximately zero. It therefore CANNOT replace R6's classical probability relaxation or the nonlinear density `S(rho||Haar)` without a typed amplitude-to-density map. It requires a second temporal state slice, not free storage.

## E. The full 720-edge commuter via divergence + face circulation
Let B1 be the oriented 120×720 vertex boundary incidence and B2 the oriented 720×1200 triangular-face boundary incidence on the 600-cell S³ boundary. Then `B1 B2=0`. Since H1(S³)=0, every edge cochain is uniquely determined by its vertex divergence `d=B1 x` AND face circulation `c=B2^T x`: the edge Hodge matrix
    L1=B1^T B1+B2 B2^T
has no kernel and
    x = L1^-1 (B1^T d+B2 c).
This is a complete injective 720-input observation, unlike the rank-25 quintet or 60-ray scalar even-only projection. Numerically checked exact recovery (residual <1e-10) of four arbitrary randomly generated 720-edge fields from their d,c data. On the six native U/D flows, B1 x=0 but B2^T x has rank six, confirming their data is in circulation, not divergence.

An edge-specific reversible candidate is `f_(t+1)=(I-L1/24)f_t-f_(t-1)` on two 720-edge time slices. The computed largest L1 eigenvalue is 15.7082039325 <24, giving stable conserved quadratic norm for that choice. This is a graph/face-local LINEAR control, not a claim of the original physical source-response equation or an FPGA implementation.

## F. Causal-clock negative control
In one representative selection of native a(order5), b(order6), the *global permutation clock* step q->a q b moves every 600-cell vertex by graph distance **three or four**, not a single adjacent edge: 60 vertices at distance3 and 60 at distance4. Hence R8's global arithmetic clock cannot simply be substituted as a single R7 one-nearest-neighbor causal tick. One must supply an actual edge-path factorization and check the required arbiter ordering, timing, and intermediate states.

## Research decision
**Best supported combined scheme:**
1. Use the global 60-ray/Dic5/C4/clock group actions for finite address registration, parity tags and algebraic synchronization, not a free physical one-hop hop.
2. Use orientation-consistent native local edge/face incidence for field circulation; full edge observability is divergence + curl.
3. Keep R6 relaxation as a noninvertible within-scale statistical channel, distinct from reversible information-preserving transport.
4. Treat the two-slice recurrence as a concrete **alternative candidate** for conserving arbitrary signed field data while using nearest-neighbor interactions; do not claim it implements physical IAM frustration without deriving the actual R9/R15 source, positivity and coupling constraints.
5. For the original physical model, next find the exact A2c apply/agree/arbiter state update and the typed map `rho_e -> rhohat_e -> curv_e`; test the resulting nonlinear rule for sign, positivity, locality, source response and whether it preserves/annihilates the 25 quintet and six directed edge-flow modes.

Reproducibility: conversation scripts `iam_field_commuter_comparison_2026_11_11.py` and `iam_reversible_causal_commuter_2026_11_11.py`, executing against the previously constructed native 600-cell independent regenerators. The project repository's separate exact edge Hodge verifier and quintet/Dic5 bridge provide independent algebraic witnesses.

## G. Conditional new composite 60-tick arithmetic return (NOT a detected physical clock)
On the 60-ray temporal-quintet space, the actual global arithmetic clock C has exact order 15, not merely a divisor of 15. This was tested by the exact integer quintet numerator Q5: C^k Q5 ≠ Q5 for k=1,3,5, whereas C^15 Q5=Q5. The clock permutation commutes with Q5 as required.

On that SAME 25-dimensional sector, the proposed reversible two-slice neighbor recurrence has P=A600/12=0, so its doubled temporal action is W(x,z)=(-z,x), of exact order four. Because the global clock commutes with P and acts on both time slices, C and W commute. Their orders 15 and four are coprime, hence the composite action (CW) has **exact order lcm(15,4)=60** on the doubled quintet sector.

This produces a mathematically explicit group-wide/nested **60-step arithmetic cycle**, but it is CONDITIONAL on choosing the new two-slice wave commuter. The coincidence between the period 60 and number of antipodal pairs 60 does not by itself make the candidate the native physical clock; nor does it imply each of the 60 ray addresses is visited once in that orbit. A physical claim would require the actual field update to supply W and correct registered observables.
