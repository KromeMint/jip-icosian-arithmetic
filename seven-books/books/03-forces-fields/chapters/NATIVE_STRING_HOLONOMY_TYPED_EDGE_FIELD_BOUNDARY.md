# Book III / Bridge II — Exact String and holonomy prerequisites for a typed native edge field

**2026-11-11.** **Mathematical interface only.** This standalone note explains which new exact String tools can be used by a future physical field derivation without attributing a physical law or value to them. The user's three-field model remains the authoritative source for the definitions and interpretation of its actual `curv_e`, `G_nat`, and `rho_hat_e` fields; none is silently imported from Standard Model analogies.

## 1. Which values live where?

A scalar **vertex** String has 120 entries per 600-cell. A signed **edge** String has 720 entries. A triangular **face** String has 1200 entries and an oriented tetrahedral String 600 entries. Their canonical integer boundary operators satisfy `∂1∂2=∂2∂3=0`. The full edge space decomposes into 119 vertex-gradient and 601 divergence-free circulation dimensions; this is a mathematical decomposition of a particular 600-cell chain complex, not a decomposition of physical charge or stress-energy.

There are also 25 native 24-cell incidence readouts per original carrier and 49 overlapping readouts in the 216 original/shadow support; the latter rank only 33 on 216 vertex inputs. It is invalid to reconstruct an arbitrary edge field from these aggregated vertex values unless another physical constraint is proved. This is why a per-vertex/class lookup cannot by itself answer a per-edge `rho_hat_e` question.

## 2. Mathematical edge evolution is not field dynamics

Define `L1=∂1^T∂1+∂2∂2^T` on the chosen 720-edge basis. The exact degree-28 integer annihilator `p28(L1)=0` gives a lawful **String evolution under the *chosen* update** `s_(n+1)=L1 s_n`. No assertion has been proved that the user's physical field evolves by this update; doing so would require identifying the field and the time/transport rule independently from the source corpus.

A 24-cell vertex indicator `b` obeys `Ab=3(1-b)`. The edge cut `∂1^T b` obeys `L1(∂1^T b)=15(∂1^T b)`. The 25 such vectors span a 16-dimensional eigen-15 sector. This is a complete mathematical subsystem-to-edge comparison. Only a **separately derived** field equation can decide whether this sector contributes to physical development or density.

## 3. The 24-core interface changes topology, not automatically physics

The exact abstract gluing of two simply connected 600-cell boundaries at 24 *isolated* common vertices, adding no other cross-carrier edges, has `π1=F23`, `H1=Z23`, `H3=Z²`. Twenty-three closed interface cycles have integer-dual cocycles. An explicitly chosen unit-quaternion connection can be flat on both 600-cell halves and nontrivial around an interface cycle, e.g. the commutator of holonomies `i,j` equals the central element `−1`.

This **proves mathematical possibility**, not inevitability. The number 23 is the rank of abstract topological loop classes, not a count of physical force carriers, gauge fields, independent particle types, silicon memory units or independently measured analog signs. The chosen edge transport must be compared with the actual IAM wiring, and scalar physical field extraction remains an additional hypothesis requiring a test.

## 4. Galois/shadow must carry an edge-model tag

The intrinsic nearest shadow edge graph uses dot `φ/2`; the algebraically σ-transferred original edge graph uses dot `ψ/2`. These are disjoint edge sets. Golden Galois preserves multiplication but **does not** identify the two native nearest-edge graphs. Any curvature definition based on `edge` must choose exactly one graph and specify how the other is compared. An untyped σ-step followed by a metric-neighbor curvature calculation is not a valid proof of an equality of fields.

## 5. Necessary proof gates before a physics promotion

1. Supply the actual physical field's **edge/vertex type**, state dependence, units and precise per-edge definition from the original field-equations corpus.
2. Supply the actual IAM clock/transport map rather than an `aqb` permutation with similar cycle length.
3. Show mathematically how that physical map acts on the selected chain, 24-cell and interface-loop spaces; test arbitrary injected source data, not only a uniform vacuum.
4. Prove gauge covariance and orientation/sign return in both 2I and its A5 quotient, with exact path order and model M versus model S chosen.
5. Test the claimed closed law against an **independent external target**, not a formula re-using the same source values; report counterexamples and failures.
6. Only then provide matched routed FPGA implementation measurements. A 0-DSP result or small symbolic coefficient set alone is not a physical or cost proof.

**Status:** chain ranks and algebra, 23 interface cycles, local transport identities and negative controls are **mathematically proved/verified** in the linked full mathematical chapters. Their identification with the user's specific `curv_e`, `rho_hat_e`, observed orbital acceleration, charge or force is **OPEN**. The historical field-equations text is not rewritten by this note.
