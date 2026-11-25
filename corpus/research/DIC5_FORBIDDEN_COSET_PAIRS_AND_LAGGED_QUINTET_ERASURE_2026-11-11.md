# Dic5 forbidden coset pairs and the phase-alignment quintet-erasure theorem

**11 November 2026 — Book III mathematical research addition.** Proven finite-group identities, exact executable witness, and typed conditional consequences. The model's physical causal lag and arbitrate law remain unresolved.

## 1. Setup and the elementary intersection theorem

Let G=A5 (the antipodal quotient of 2I). Its six D5 subgroups H_i each have order 10 and index six. Write C_{i,a}=g_a H_i for their six LEFT cosets, a=0,...,5. Define the 60-by-6 incidence matrix B_i with (B_i)_{x,a}=1 if x belongs to C_{i,a}, else 0. Thus B_i^T B_i=10I and B_i 1_6=1_60.

**Lemma 1 (pairwise intersection).** Any two distinct D5 subgroups H_i,H_j intersect in a subgroup of order two.

Proof: Every D5 is the normalizer of one of six distinct Sylow-5 subgroups of A5. Distinct Sylow-5 subgroups have trivial intersection. The intersection H_i cap H_j therefore contains no order-five element and has order dividing gcd(10,10)=10, hence order one or two. Each D5 has five involutions; the six D5 give thirty involution incidences over the fifteen involutions of A5, uniformly two normalizers per involution by conjugation. Thus each involution lies in exactly two of the six D5. There are fifteen unordered D5 pairs, exhausted by those fifteen involutions; each pair shares exactly one involution, so intersection order two. QED.

**Lemma 2 (forbidden pair).** For i != j, every left coset of H_i intersects five left cosets of H_j in exactly two A5 elements, and is disjoint from exactly one H_j coset. This holds columnwise too.

Proof: If gH_i and kH_j intersect, choosing x in their intersection gives gH_i=xH_i and kH_j=xH_j, so their intersection is x(H_i cap H_j), of cardinality two. As each coset contains ten elements and the six H_j cosets partition G, five nonempty intersections are forced. The remaining one is empty. The same argument applies with i and j exchanged. QED.

Hence the cross-incidence matrix X_ij=B_i^T B_j is exactly

    X_ij=2(J_6-S_ij),

where S_ij is a permutation matrix specifying the unique excluded coset in each row and column. This is an *exact exclusion code*, not a statistical near-orthogonality.

## 2. Direct derivation of the 1/5 principal-angle law

Write Q=I-J/6, U_i=B_i Q/sqrt(10), P_i=U_i U_i^T=(1/10) B_i Q B_i^T. B_i^T B_i=10I implies each P_i is a rank-five orthogonal projector onto the zero-sum coset fluctuations.

From Lemma 2,

    U_i^T U_j=(1/10) Q X_ij Q
              =-(1/5) Q S_ij Q.

Permutation matrices preserve the zero-sum subspace and act on it orthogonally. Therefore every principal-angle cosine between im P_i and im P_j is 1/5. In particular,

    P_i P_j P_i = (1/25) P_i  (i != j).

This derives the previously observed pairwise-isoclinic identity **from subgroup intersections alone**, without forming the global 60-by-60 projector or diagonalizing any adjacency matrix.

The earlier exact rank-five tight-fusion-frame identity is

    sum_{i=1}^6 P_i=(6/5) Pi5.

Consequently all six views reconstruct Pi5, and any five do so with
    Pi5 f=(5/6)(I+5P_m) sum_{i != m} P_i f.

## 3. An exact erasure threshold

The sum of k distinct local quintet subspaces has dimension

    rank(span(im P_i : i in I)) = min(5k,25),  1<=k<=6.

For k<=5 this also follows from pairwise constant angles plus the verified independent rank; it is independently checked for every k in the exact A5 witness. Thus:
- one channel: 5 dimensions;
- two: 10;
- three: 15;
- four: 20;
- five or six: 25.

A six-channel reading does **not** carry six disjoint quintets: it is an overcomplete 30-coordinate observation of a 25-dimensional sector. One erased **distinct** channel is recoverable; two erased distinct channels are not reconstructive for arbitrary quintet state.

This is an erasure/coverage statement, not an FPGA bit-error or channel-failure measurement.

## 4. Lagged observation requires phase-correct *subgroup IDs*

Let C=L_a R_b be the implemented global two-sided clock on 60 rays, and let U_C be its permutation representation on scalar states. Left translation preserves each left-coset partition, while right translation maps the H_i family to the conjugate family b^{-1}H_i b (up to convention of pull versus push); hence

    U_C P_i U_C^{-1}=P_{sigma(i)},

where sigma permutes the six Dic5 families and has two cycles of length three for a projective-order-3 right arm b.

For a **pure clock-transport control model** x_t=U_C^t x_0, an observation y_i=P_i x_{t-tau_i}, moved forward to the common epoch, satisfies

    U_C^{tau_i} y_i = P_{sigma^{tau_i}(i)} x_t.

Therefore the six *historical* labels i need not denote six distinct *present-epoch* projectors. The post-alignment coverage set is

    I_aligned={sigma^{tau_i}(i): i=1..6}.

The full 25-dimensional quintet can be reconstructed exactly from such aligned observations if and only if |I_aligned|>=5. If |I_aligned|<=4, the observation is noninjective on the quintet, regardless of the exactness of the clock.

**Exact negative control:** for a canonical D5 labeling from even permutations of five letters, sigma cycles (0,5,2)(1,4,3). Assign lag ages (0,0,1,1,2,2); then the aligned IDs are (0,1,0,1,1,0). All six raw channels are distinct, yet the aligned readout covers only two 5-spaces: rank 10 instead of 25. These lag integers are a CONSTRUCTED algebraic counterexample, NOT fitted field latencies or observed hardware pipeline delays.

The correction is to transport both the payload and its subgroup orientation index, and then check the actual set of distinct aligned subspaces before invoking any five-of-six reconstruction identity.

## 5. Scope and limits

- This proves an information-coverage failure mode for **delayed observation under a prescribed reversible clock transport**. It does not assert that the F3/A2c physical field law transports as a pure C-clock; the corpus distinguishes its actual one-nearest-neighbor causal tick, averaging, and the C beat.
- A clock-permutation right arm may change the subgroup label. Left-coset and right-coset conventions must remain explicit; reversing transport reverses sigma.
- Lag (causal hop age), a phase offset modulo 30, standing-lag budget eta(W)=9, post-tick injection offset, and four-stage RTL readout are different objects. The example uses only the *clock phase age* modulo three.
- Incomplete quintet observation is **not physical destruction of information**. The unobserved components remain in the 60-ray state.
- Signed central parity, edge circulation, nonuniform source mixing, and nonlinear apply/agree/arbitrate require independent typed tests.
- No mass or quark rest-mass value, QCD coupling, physical time particle, or new FPGA resource utilization follows.

## Independent verification

Run `python3 verification/verify_dic5_phase_lag_2026_11_11.py` (SymPy). The script enumerates all 60 even permutations, 6 D5 normalizers, all 15 pairings, exact 0/2 intersection matrices, clock-conjugation orientation cycles, phase-offset collision, and exact ranks for k=1,...,6.

Companion chapters:
- `seven-books/books/03-forces-fields/chapters/NESTED_QUINTET_MASS_QUARK_AND_LAG_2026-11-11.md`
- `corpus/research/DIC5_TEMPORAL_QUINTET_60_RAY_SPECTRAL_BRIDGE_2026-11-11.md`
- `corpus/research/SEWN_60_PAIR_GLOBAL_DIC5_CLOCK_COMMUTATOR_CLOSURE_2026-11-11.md`
