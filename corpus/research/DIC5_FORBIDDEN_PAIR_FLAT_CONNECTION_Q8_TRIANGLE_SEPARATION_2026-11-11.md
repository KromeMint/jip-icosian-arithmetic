# Dic5 forbidden-coset connection is flat; Q8 matching colours are not its curvature
**2026-11-11 · exact A5 computation, proof, and a no-go boundary for second-order physical interpretations**

## 0. Executive finding
The fifteen previously derived **forbidden cross-coset pairings** between six Dic5/D5 families define a flat coordinate connection. Their products around **all twenty triangles of the six-family complete graph K6** are identity. This is not the same as the previously proved spinor commutator -1 on the **300 triangles of the 60-ray orthogonality graph**. Confusing these two types of triangles creates a false holonomy claim.

The five quaternion Q8 subgroup orientations give a **five-colouring / one-factorization of the fifteen unordered family pairs**. Every K6 triangle has three different matching colours. The five resulting simultaneous pair-swap involutions generate a *combinatorial* S6 on six orientations, but do not give fifteen nontrivial forbidden-map holonomies, a new subgroup of 2I, or a physical response law.

## 1. Canonical six-point labels: the previously missing gauge
Let G=A5, the projective quotient of the 120-element 2I. There are six Sylow-5 subgroups K_i, each normalized by a D5 subgroup H_i=N_G(K_i), |H_i|=10. The conjugation action of G on the set Ω={H_0,...,H_5} has point stabilizer H_i (D5 is self-normalizing). Therefore each left coset gH_i labels exactly one point
\[
\ell_i(gH_i)=gH_i g^{-1}\in\Omega.
\]
This is independent of representative g: hH_ih^{-1}=H_i for h in H_i. The map \ell_i is a bijection from the six left cosets of H_i onto \Omega.

For i \ne j, cosets gH_i and kH_j are either disjoint or meet in two elements. If x is in both, the associated labels xH_i x^{-1} and xH_j x^{-1} must differ because H_i\ne H_j. Thus **equal labels force an empty intersection**.

Each row of the 6x6 intersection matrix has exactly five size-two entries and one zero (the elementary intersection theorem in the preceding chapter), so equal labels determine *the unique* forbidden column. Hence
\[
F_{ij}=\ell_j^{-1}\ell_i
\]
is the forbidden-coset permutation, written as a map between the two six-coset index sets. In matrix form, with \mathsf S_{ij} its permutation matrix and \mathsf B_i the 60x6 coset incidence matrix,
\[
\boxed{\mathsf B_i^T\mathsf B_j=2(J_6-\mathsf S_{ij}).}
\]
This gives a canonical proof of the formerly observed 0/2 cross-incidence pattern and of its global compatibility.

## 2. Flatness theorem and all closed paths
For any i,j,k,
\[
\boxed{F_{jk}\circ F_{ij}=\ell_k^{-1}\ell_j\ell_j^{-1}\ell_i
=F_{ik}.}
\]
Consequently
\[
\boxed{F_{ki}\circ F_{jk}\circ F_{ij}=\mathrm{id}}
\]
for every triple of distinct D5 families. Any longer chain of forbidden maps telescopes in the same way; all closed paths return the identity. If we choose the canonical labels \ell_i as coordinates, **every forbidden transition becomes the identity map**. The connection is pure gauge.

Verifier: 15 unordered pairs, all 120 oriented distinct-index triangles (20 unordered), all oriented four-step loops, **zero nontrivial permutations**. This is a no-go theorem for interpreting *forbidden-pair relabeling alone* as a nonflat second-order field strength. It does NOT imply that group-translation commutators or quaternionic independent-displacement commutators are trivial.

## 3. Five Q8 matchings color K6 edges
The five A4 subgroup orientations of A5 are lifts of five 2T containing their distinguished Q8 in 2I. For each A4 subgroup T_a, the shared involutions in T_a intersect the six D5 subgroups in three disjoint D_i/D_j pairs. Every involution belongs to exactly two D5 and exactly one of these five V4 kernels, so the five matchings partition all 15 edges of K6.

Write m_a(i) for the matched partner of i in the a-th matching. Then each m_a is a fixed-point-free involution on six labels and
\[
\boxed{\sum_{a=1}^{5}M_a=J-I.}
\]
The union of two distinct matchings is a single six-cycle; hence (M_aM_b)^3=I. The exact permutation closure of the five M_a is S6 of order 720. This 720-element coordinate permutation group is **not** the 120-element binary icosahedral group. The simple three-edge K6 cycles have three distinct matching colours, which is a colouring statement, **not** a nontrivial parallel-transport holonomy.

A useful distinction: the 15 family-pair labels (i,j) are linked to the 15 projective involutions C4/Z and are coloured by the five Q8 orientations. The F_ij act between **coset coordinate sets**, whereas the M_a act on the **six subgroup-family labels**. Conflating their domains makes apparent algebraic curvature out of a change of index.

## 4. Three independent notions of second-order comparison
**A — Forbidden address change:** F_ki F_jk F_ij=I, proven flat. Has no spinor sign because it is defined in A5.

**B — Independent quaternion displacements:** At a triangle of mutually orthogonal projective rays, u=p^-1 q and v=p^-1 r anticommute. Their group commutator is [u,v]=-1 in 2I. This concerns **300 ray-graph triangles** (not the 20 K6 triangles) and is invisible in the 5D A5 quintet; a central-sensitive spinor lift is required.

**C — Native global-clock versus independent decagon translation:** [C,D_t] can be nontrivial (projective order 3 or 5, as proven in the sewn-clock research). This is yet another connection on a different action space; it does not follow from F_ij.

A flat F_ij and a nontrivial commutator [u,v]=-1 are perfectly compatible: they compare different operations.

## 5. Consequence for lag and the quintet
The flat coordinate connection makes it possible to label every Dic5 family's six cosets by the same underlying six-point set. The six rank-five local quintet subspaces are **distinct images in the 60-ray space** even though their coset labels can be identified consistently. The exact five-of-six reconstruction stays valid only for five distinct *aligned projector families*. A physical lag can move family IDs under the right arm of the clock, so the phase-alignment counterexample from the preceding chapter still holds; coordinate-flatness does not prevent duplicate observations after lag correction.

Do **not** equate the label relabeling F_ij with the source-dependent field's apply/agree/arbitrate/transport. The latter requires a separately typed state transition, including temporal history, odd parity, and edge circulation.

## 6. Reproduction and precise status
- Independent standard-library witness: `verification/verify_dic5_forbidden_connection_2026_11_11.py`.
- All finite-group enumeration checks use exact permutations of five symbols, without floating-point or hardware timing assumptions.
- Previous dependent proofs: `corpus/research/DIC5_FORBIDDEN_COSET_PAIRS_AND_LAGGED_QUINTET_ERASURE_2026-11-11.md`; `corpus/research/DIC5_TEMPORAL_QUINTET_60_RAY_SPECTRAL_BRIDGE_2026-11-11.md`; `corpus/research/SEWN_60_PAIR_GLOBAL_DIC5_CLOCK_COMMUTATOR_CLOSURE_2026-11-11.md`.
- **Verified:** 15 forbidden maps, 20 triangular returns, all ordered square returns, five Q8 matchings, three-colour K6 triangles, abstract S6 swap closure.
- **Unproved physical readings:** lagged causal field law, quintet as particle, mass imprint, colour QCD dynamics, nontrivial curvature from forbidden maps, and any new FPGA utilization claim.
