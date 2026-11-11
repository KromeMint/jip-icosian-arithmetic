# Hailo mathematics handoff — the H24 core already explains the g5/g6 four-clock support geometry

**Source anchor:** your `plate/zphi.py` and `host/arbiter_loops.py` at `KromeMint/icosian-physics-general:z/native-golden`, M157 commit `7672749f521dc9a0aaedd81deae0a8dedb77d748`. **No modifications to your active RTL or mathematics have been made.** This is a proved candidate-clock analysis, not a declaration that it exhausts the CO's 1080-tick/four-clock/six-orientation grammar.

## Native generator identity, not an inferred matching index

- Your `g5 = NODES[74] = (-φ+j+(φ−1)k)/2`: order five, outside the shared rational `K=2T`.
- Your `g6 = NODES[8] = (1+i+j+k)/2`: order six, **inside** `K`, with `g6³=-1`.
- The same exact quaternion coordinates appear at sorted independent source indices `39` and `118`. Never copy node labels between sources without this map.

## The newly proved map

Let `H6=<g6>⊂K` (six elements). Every icosian is uniquely `g5^r u` with `r∈Z/5,u∈K` because the five left cosets of K are disjoint and complete. Your clock therefore acts as

`C(g5^r u)=g5^(r+1) (u g6)`.

Every H6 **right coset** S⊂K gives a 30-site loop `L(S)=⋃_(r=0)^4 g5^r S`. Four H6 cosets mean four loops; each intersects K in exactly six common-core sites. The fold `C^15=-I` and return `C^30=I` are the immediate results of `5×6` plus `g6³=-1`.

Conjugation of g5 by K yields exactly 12 distinct order-five oriented generators and six inverse pairs. Each pair generates the same four **supports**, with two different ordered ticks; six inverse pairs yield exactly six different four-loop **partitions** (24 distinct supports), all with the same four K gates. **This matches the CO's structural count six orientations × four clocks, but no identification beyond the explicitly tested clock family is asserted.**

## Available native operators

1. A `24×120` clock-support incidence matrix `R` from those six orientations. `H=RRᵀ` has exact eigenvalues `180(×1),60(×6),36(×5),0(×12)`. Its minimal polynomial is `H(H−36I)(H−60I)(H−180I)=0`. This is a four-stage comparative String **for this operator** and gives 12 independent linear readouts, not 24.
2. Across the original/shadow sheets, their 24 clock supports overlap only inside shared K. Their `24×24` contact matrix is `D_((a,i),(b,j))=6δ_ij`, with `D²=36D`, rank4. This is an exact overlap selector, **not** physical current between sheets.
3. The entire abstract original/shadow seam H1 is the integral augmentation `I_K=ker(sum:Z[K]→Z)`, rank23. Its 4×6 core partition gives a **lossless integral 20+3 basis**: 20 intragate differences and 3 intergate differences.
4. Right multiplication by g6 induces a six-step seam automorphism with `χ(X)=(X^6−1)^4/(X−1)`. Its fixed space has dimension **3 in Q but 4 in F2**. Keep the mod-two binary lift and rational displacement typed separately.

## Tests to give your RTL/host team

- **WO1 — Address transport:** Compute 120 full-coordinate labels under `C(q)` and compare against the `5×4×6` decomposition and 24 exported clock-support sets. Preserve the actual orientation and phase; a mere C^30 test can false-pass.
- **WO2 — Six-orientation selector:** Enumerate all `h g5 h^-1` with `h∈K`, require 12 distinct ordered maps, six inverse pairs and six distinct four-orbit support partitions. Do not assert order-five inversion is the inverse of the whole tick (it isn't if g6 stays fixed).
- **WO3 — Core gates:** At each of the six orientations, check every clock's intersection with K equals exactly one six-site right H6 coset. Check `C^5=R(g6^5)` and `C^15=-I` pointwise. Match quaternion coordinates, not node numbers.
- **WO4 — Clock support String:** Independently recreate `24×120` R, assert row weight 30, column weight six, the exact 24×24 Gram and its degree-four annihilator. Compare host + RTL under full provenance, and independently measure any fabric cost.
- **WO5 — Shadow incidence:** Form σ-shadow supports explicitly; check intersection sizes `6δ_gate` and `D²=36D`. Do not substitute σ-transported edges for shadow's intrinsic nearest-neighbor graph.
- **WO6 — Lossless seam:** Construct all 23 integral seam basis vectors and the right-g6 induced 23×23 map; check order six, determinant ±1, and fixed-space dimensions 3 over Q and 4 over F2. A four-gate aggregate is rank3 on meanzero seam and **cannot reconstruct the other 20 seam directions**.
- **WO7 — Audit type boundary:** Distinguish (a) H6 cosets, (b) K=H24 subgroup, (c) 24 clock-support readouts, (d) 24 intrinsic clock-edge orbits, (e) the complete 23 free-loop interface, and (f) actual physical clock transport. Matching cardinalities do not equate these data types.

The full standalone mathematical chapter supplies formal proofs and exact negative controls. The package includes two independently built integer-only quaternion implementations, execution logs, all orientation supports, Gram matrices, a 23×23 seam action and its integral basis. **Suggested priority:** WO1–3 first; those are direct read-through tests against your existing g5/g6 carrier. No new physics or field equation needs to be added to perform them.
