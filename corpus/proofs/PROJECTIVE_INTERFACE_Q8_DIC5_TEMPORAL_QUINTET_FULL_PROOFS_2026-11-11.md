# Proof supplement: exact projective bridges and temporal quintet

**11 November 2026** — finite mathematics independently checked; physical time-particle identification not established.

## Algebraic prerequisites and derived interface network

Let \(G=2I\subset\mathbb H^\times\) be the 120 Hurwitz/golden icosians and \(Z=\{1,-1\}\). The quotient \(G/Z\cong A_5\) has order 60. The projective address associated to a spinor (p) is \([p]=\{p,-p\}\).

**Lemma 1 (projective orthogonality).** For representatives \(p,q\in G\), the relation (\langle p,q\rangle=\operatorname{Re}(p^{-1}q)=0) holds exactly when the quotient class of (p^{-1}q) is an involution in (A_5). Proof: a unit quaternion with zero real part is pure imaginary and squares to (-1), so its image has order two. Conversely, a nontrivial involution in the quotient has a lift of order four, since the only order-two element of (2I) is (-1); for any order-four unit quaternion (x), (x^2=-1), which forces its real part to zero.

**Lemma 2 (450 interfaces).** (A_5) has exactly 15 involutions (the double transpositions), so every projective address has exactly 15 distinct orthogonal neighbors. The unordered edge count is \(60\cdot15/2=450\). Each edge lifts to exactly four signed vertices ({p,-p,q,-q}), a left coset of a cyclic subgroup of order four. Thus the 450 projective edges are precisely the 450 distinct cyclic-four coset interfaces described in the 24-cell/Dic5 intersection census.

**Lemma 3 (75 cliques).** The five point-stabilizer subgroups \(A_4\le A_5\) have unique normal Klein-four subgroups (V_4); their inverse images in (2I) are the five (Q_8) subgroups. A coset of (V_4) comprises four projective elements with pairwise relative displacements involutions; hence forms a (K_4). Each (V_4) has index 15, producing \(5\cdot15=75\) such cliques. Conversely, a triangle's two source displacements are distinct commuting involutions in (A_5), so they generate a (V_4) and determine a unique fourth clique vertex. Every edge belongs to two triangles, and each (K_4) contributes four triangles: \(75\cdot4=300\) triangles total, with each belonging to exactly one (K_4). The executable enumerator independently verifies the uniqueness, all 75 cliques, and all 300 triangles.

**Lemma 4 (central sign).** Lift a triangle to pairwise orthogonal unit quaternions (p,q,r). Set (u=p^{-1}q), (v=p^{-1}r). Then (u,v) are pure imaginary and orthogonal, so (uv=-vu), (u^{-1}=-u), (v^{-1}=-v). Consequently (uvu^{-1}v^{-1}=-1). This is a commutator of TWO displacements. The ordinary ordered edge path ((p^{-1}q)(q^{-1}r)(r^{-1}p)) is (+1), a crucial negative control. The sign is invisible in representations of (A_5) and visible only in representations with nontrivial central character.

## Independent subgroup orientations and the 5×6 census

The five (Q_8) inverse images descend to five (A_4) point stabilizers. The six (mathrm{Dic}_5) inverse images descend to the six normalizers (D_5=N_{A_5}(C_5)) of the six Sylow-five subgroups. The count six follows from (24) elements of order five, four nonidentity elements per cyclic subgroup. Each normalizer has order ten, so its inverse image has order twenty.

**Lemma 5 (intersection order).** For all five (A_4) and six (D_5) choices, their intersection has order two (identity and one involution), as checked by exact permutation enumeration. Its central inverse image therefore has order four: \(Q_{8,i}\cap\mathrm{Dic}_{5,j}\cong C_4\). Each of the fifteen involutions fixes exactly one point in the natural five-point action and normalizes exactly two distinct (C_5) subgroups; hence it is found twice in the \(5\times6\) intersection chart. Each row groups its six (D_5) orientations into three disjoint unordered pairs.

**Lemma 6 (canonical one-factorization).** The five such pairings use every possible unordered pair among the six (D_5) orientations exactly once. A pairing is a perfect matching of (K_6); five disjoint matchings yield all \(\binom62=15\) edges. Let (M_i) be the six-by-six adjacency matrix of pairing (i), equivalently the permutation that swaps the three paired points. Then (M_i^T=M_i), (M_i^2=I), and \(\sum_iM_i=J-I\). The union of two distinct matchings is a connected alternating six-cycle (two matchings cannot share an edge, and the one-factorization here has no 4+2 cycle); hence (M_iM_j) has cycle type ((3)(3)) and order three. All ten pairs pass exact enumeration.

## Exact irreducible character and stabilization projector

On six orientations, the (A_5) permutation representation has character equal to the number of fixed (D_5) subgroups. By element orders (1,2,3,5) the fixed-point counts are (6,2,0,1). Subtract the trivial line to obtain (\chi_5=(5,1,-1,0,0)) on conjugacy classes (1A,2A,3A,5A,5B). This is the irreducible quintet character, giving \(\mathbb R^6\cong\mathbf1\oplus\mathbf5\), with \(V_5=\{x:\sum x_i=0\}\).

For the five (Q_8) orientations, the analogous fixed-point counts are (5,1,2,0), giving (\chi_4=(4,0,1,-1,-1)) after removing the trivial line. Thus \(\mathbb R^5\cong\mathbf1\oplus\mathbf4\).

Since (Jx=0) on (V_5), the exact one-factorization identity entails \(\sum_iM_i|_{V_5}=-I_5\). Define the symmetric averaging operator
\[
E=\frac16(I+M_1+M_2+M_3+M_4+M_5)=\frac J6.
\]
Then (E^2=E), (\operatorname{rank}(E)=1), \(E\mathbf1=\mathbf1\), and (E|_{V_5}=0). This operator is *not* a single reversible clock tick: it is noninvertible averaging of SIX channels. Individual (M_i) are reversible. The exact analogy with a previously proposed one-step temporal stabilization is an operator-level candidate, NOT a proof that nature or the FPGA selects this averaging rule.

## Projective clock and provenance boundary

The previously verified native (C(q)=g_5qg_6) satisfies (C^{15}(q)=-q), (C^{30}(q)=q), so it induces fifteen-step returns on (A_5) addresses. The native quaternion reproducer in the research session also found 20 fifteen-step orbits among the 300 projective triangles, and established covariance of the matchings under the separate left/right quaternion generators. Those latter generator-specific claims require the native golden quaternion ROM/seed convention; the standalone checker committed here independently proves the (A_5)-intrinsic counts and swap identities, not ROM phase alignment.

**Verification:** Run `python verification/quintet_5x6_standalone_exact.py` (stdlib only). Every stage raises AssertionError on failure, including the 300 triangles, 75 cliques, 5×6 intersection table, exact pair swaps, projectors, characters, and independent 12+12 three/five commutator census. Cross-check native-lift claims against `verification/native_icosian_exact.py` and the source ROM before asserting physical scheduling or RTL effects.

---

# The 300 triangular crossings, five Q8 pairings, and temporal-quintet stabilization

**Exploratory research addendum · 11 November 2026**  
**Scope:** exact finite geometry and representation theory; NOT an empirical identification with physical time, a new particle, or a measured dissipative mechanism. Main corpus audit paused during exploration. This present proof-and-verifier publication is explicitly authorized by the owner; no unrelated audit work is resumed.

## Starting objects

Let G=2I be the 120-element binary icosahedral group, Z={+1,-1}, and G/Z≅A5. The 60 vertices of the projective address system are classes [p]={p,-p}. Two distinct classes are adjacent iff their quaternion representatives p,r are orthogonal under Re(p^{-1}r)=0. This is equivalently the condition that p^{-1}r has quaternion order 4, i.e. its projective image is an involution in A5.

The projective orthogonality graph has 60 vertices, 450 edges, 15 neighbors per vertex, 75 edge-disjoint maximal K4s, and 300 triangles. Its adjacency spectrum is 15¹,3²⁵,0¹⁶,(-5)¹⁸.

## The central spinor sign on each triangle

Take three pairwise adjacent projective axes [p],[q],[r]. Define u=p^{-1}q and v=p^{-1}r (unit quaternions). Each is purely imaginary; they are mutually orthogonal because their source axes were mutually orthogonal. Hence u²=v²=-1, uv=-vu, and

    [u,v]=uvu^{-1}v^{-1}= -1.

All 300 triangles satisfy this exact identity. They are grouped by the actual H30 clock C(q)=g5*q*g6 into 20 projective orbits of length 15 (clock signed period30). Under any common isometric transport the anticommutator is preserved. **Critical distinction:** the three-edge relative displacement holonomy p^{-1}q q^{-1}r r^{-1}p = +1, by telescoping. The nontrivial sign is a *commutator of independent local displacements*, not the ordinary triangular edge holonomy.

Each maximal K4 is the four projective addresses contained in one left coset of a Q8 subgroup of G. There are five Q8 subgroups (each the Sylow-2 subgroup of one 2T subgroup), and each has index 15 in G, producing precisely 5×15=75 cosets. Each such clique has four triangles, hence 75×4=300.

The central sign -1 acts trivially on the 5D temporal quintet because that representation factors through A5. It acts nontrivially on genuine spinorial representations of 2I. **Therefore the triangle sign cannot itself be detected by the bare quintet.** A spinorial-sensitive observable or lift is necessary.

## The 5×6 subgroup orientation intersection chart

Let Q_1,...,Q_5 be the five distinct Q8 subgroups; D_1,...,D_6 the six distinct Dic5 subgroups. For every i,j, exactly

    |Q_i ∩ D_j| = 4;

and that intersection is C4, the full lift of an A5 involution. Across 30 pairs there are fifteen distinct C4 subgroups, each appearing exactly twice. For each Q_i, its three C4 subgroups each occur with exactly two D_j values. Each D_j meets the five Q_i along five different C4s. Thus Q_i defines a matching of the six D_j orientations into three unordered pairs. The five matchings are edge-disjoint and cover all 15 edges of K6: a 1-factorization of K6.

This yields canonical combinatorial swaps M_i on the real six-component orientation register. Each M_i simultaneously swaps its three paired D_j coordinates and so is an involutive orthogonal permutation matrix: M_i²=I. The five matchings partition the complete graph K6, so their adjacency matrices sum to

    Σ_{i=1}^5 M_i = J - I,

with J the six-by-six all-ones matrix. The union of two distinct matchings is one six-cycle; therefore M_i M_j is a product of two disjoint three-cycles, and

    (M_i M_j)^3=I,  i≠j.

These five swaps are **derived combinatorially**, not claimed to be individually realized by one native quaternion multiplication. Under conjugation by any g∈2I, the group permutes Q_i and D_j orientations compatibly and transports one matching to another. Exact test for the actual clock arms g5 and g6 passed.

## Quartet and quintet decomposition

The action of A5 on the five Q8 subgroup orientations is the standard five-point permutation action, decomposing R5=1⊕4, character χ4=(4,0,1,-1,-1) on the identity, double-transposition, 3-cycle, and two 5-cycle conjugacy classes.

The action on the six Dic5 subgroup orientations is the six-point permutation action, decomposing R6=1⊕5, with character χ5=(5,1,-1,0,0) on the same classes.

Let V5={x∈R6: Σ_j x_j=0}, a five-dimensional irreducible A5 module. Since J vanishes on V5,

    (Σ_i M_i)|_{V5} = -I_5.

Individual M_i act on V5 with +1 eigenvalue multiplicity2 and -1 multiplicity3. Products M_i M_j act as order-three permutations (eigenvalue1 once and each primitive cubic root twice).

## A canonical one-step quintet eliminator — and why this matters

The operator

    E = (I + M_1 + M_2 + M_3 + M_4 + M_5) / 6 = J/6

is the orthogonal projector onto the common orientation mode:

    E(1,1,1,1,1,1) = (1,1,1,1,1,1),
    E x = 0 for every x∈V5,
    E²=E, rank E=1.

Thus **the five subgroup-selected pair-swap channels plus the identity define exactly the one-step quintet-annihilation map mentioned in earlier temporal stabilization work.** This is an exact compatibility between the geometry and that *form* of tick model. It is *not* a derivation that nature applies E, nor that E is a time particle, nor that any dissipative physical mechanism is present. Mathematically E is simply the group-invariant average on the six-orientation permutation representation. If only Ex is retained, all quintet information is destroyed; keeping the separate M_i x channels is reversible since each M_i is a bijection.

Under g5 conjugation (fivefold clock arm), the five Q8 orientations form one 5-cycle and the six Dic5 orientations form one fixed point plus one 5-cycle. Under g6 conjugation (projective threefold clock arm), the Q8 orientations form one three-cycle and two fixed points, while the Dic5 orientations form two three-cycles. Both arms permute the five M_i compatibly.

## Limits and next tests

- A 15-step projective return C^15=I and a 30-step signed return C^30=I are established. The central -1 on triangular displacement commutators cannot by itself be observed in the A5 quintet; it requires a signed spinor or central-character-sensitive sector.
- The sum-of-swaps E=J/6 is a *noninvertible* coarse-graining, though the underlying swaps are reversible. An implementation must distinguish lossless exchange from dissipative projection.
- Test whether the corpus temporal-stabilization tick is **literally** E after a documented basis change. Matching kernel and rank alone are insufficient; require operator equality or similarity, including treatment of signs, normalization and input/output identification.
- For a microscopic physical model, independently define the transport around projective triangles; do not confuse the algebraic commutator -1 with standard triangle-edge holonomy +1.

## Reproduction

Run `python triangular_quintet_probe.py` alongside `quark_seat_nested_cell_exact.py` and `probe_dic20.py`. Requires SymPy and NetworkX. All group products use integer pairs in the golden ring and all matrix comparisons are exact.