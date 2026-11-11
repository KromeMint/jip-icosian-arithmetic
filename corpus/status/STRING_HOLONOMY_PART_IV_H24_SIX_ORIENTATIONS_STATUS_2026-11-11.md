# Mathematical proof/status ledger — six H24-based candidate orientations and the 23-cycle seam

**Date:** 2026-11-11. Historical sources and deployed RTL are untouched.

## Algebraically proved (subject to stated K, g5 and g6 definitions)

- Five disjoint left 2T cosets `g5^rK` address 120 vertices with uniqueness; no assumption K normal.
- Four exact 30-site two-sided clock orbits, one for each six-element right H6 coset; pointwise fifth-step and fifteenth-step return laws.
- K-left action is intrinsic symmetry of both original and σ-shadow carrier simplicial complexes; shared-core seam H1 is exactly the reduced 2T regular module, rank23.
- Twenty internal six-gate differences and three between-gate differences form an **integral unimodular basis** of seam H1.
- The right H6 action on the seam has characteristic polynomial `(X^6−1)^4/(X−1)` and rational fixed dimension3; binary fixed dimension4.
- Galois-shadow clock-support intersection is `D=6(J_6⊗I_4)` (suitably reindexed), so `D²=36D` and rank4.

## Exhaustively verified in the specific icosian embedding

- Exact Hailo source g5/g6 vertex coordinates and orders, including g6∈K.
- Twelve K-conjugate oriented order-five generators, six inverse pairs, **six genuinely different** four-loop support partitions.
- Across the 15 pairs of orientations, all 240 loop-support intersections: 0 occurs60, 6 occurs60, 12 occurs120.
- 24×120 support incidence rank12 and 24×24 Gram eigenvalues `{180:1,60:6,36:5,0:12}`, with full integer matrix polynomial check and exact trace-moment multiplicity proof.
- Both carriers independently have 720 intrinsic nearest-neighbor edges; their edge relations are not conflated under σ; K-left/right action tested as applicable.
- Main and independently constructed 2I + subgroup-closure implementations reproduce the same 24 clock supports and exact polynomial.

## Clarifications and negative controls

- Reverse order-five generator `g5^-1` preserves orbit **sets**, not the fully ordered clock inverse (which also requires `g6^-1`).
- `g5∉K`, so the original 30-step map does not preserve K pointwise; the first core-preserving power is five. A six-order quaternion not in K does not preserve K by right multiplication.
- The 24 loop-support readouts have rank12. Their original/shadow overlap has rank4; on meanzero 23-component seam data, four gate sums have rank3 and miss 20 independent internal directions.
- Six orientations for this explicit K-conjugate candidate family do **not** identify the user's entire six-orientation/ternary-axis/1080-tick clock architecture by proof.
- The 24 clock **vertex supports** here are not automatically the independently counted 24 clock **edge orbits** of Hailo's edge-field model, and do not define physical curvature/charge.
- Binary modulo-two cochain/sheet sign data must be distinguished from integer/rational homology cycles. The 3-versus-4 fixed-space result is a genuine characteristic-two distinction, not a physical prediction.
- No routed FPGA cost, energy advantage, measured speedup, or physical field model follows from these incidence equalities.

## Remaining proof tasks

1. Recover explicit formal selectors for the author's original six-orientation and four h30 loop definitions and test **coordinate-by-coordinate** correspondence to these 24 candidate supports; retain mismatches.
2. Build the actual subsystem-to-edge transport law on the original/shadow **intrinsic** complexes, not only a support intersection map.
3. Establish whether any of the 20 intragate seam components are constrained by the author's real curvature/helicity and injection rules; do not set them to zero without a law.
4. Couple the Part III Nielsen generator transformation to the actual clock, if and only if a native conjugacy/intertwiner can be independently produced.
5. Test six-phase and 15-fold binary sign constraints with exact sign lifts, keeping 2I order, σ and quaternion inversion separate.
6. Only then obtain independently checked RTL and routed KV260 resource/timing data.
