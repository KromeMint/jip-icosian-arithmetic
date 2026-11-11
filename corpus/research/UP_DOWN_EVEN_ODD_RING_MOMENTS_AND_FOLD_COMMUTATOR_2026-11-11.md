# Antipodal ring fold: even operator, odd orientation and exact noncommuting residue
**2026-11-11 — standalone geometry theorem / physical field coupling not yet derived**

## Setup and sign conventions
At a 600-cell vertex x, use the round S³ unit tangent link L of twelve directions. Pick unit polar tangent p ∈ L. Its antipode -p is also in L, and the remaining directions split into pentagonal rings
U={a∈L | a·p=+1/√5}, D={a∈L | a·p=-1/√5}.
They are antipodal tangent sets D=-U. Both have cardinality five. These are directed local tangent vectors, not the globally addressed group-algebra ring sums in the clock-census.

The five-hop Levi-Civita fold identified at the opposite vertex via the antipodal derivative is F_a = 2aa^T-I_3. It satisfies F_{-a}=F_a and F_a²=I_3.

## Theorem ODD-1. Up and down have opposite first moments
The regular pentagon has cancellation of the transverse components, and each tangent in U has projection 1/√5 along p. Hence
    m_U=(1/5) sum_U a=+p/√5
    m_D=(1/5) sum_D a=-p/√5.
Thus the directional first-moment difference is exactly m_U-m_D=2p/√5, while the common first-moment sum is zero.

## Theorem EVEN-1. Up and down have identical second moments and identical fold means
Since D=-U as sets,
    Q_U=(1/5)sum_U aa^T = Q_D.
The 12 link axes form an icosahedral second-moment tight frame, Σ_L aa^T=4I_3. The chosen polar pair contributes 2pp^T, leaving ten ring axes with sum 4I_3-2pp^T. Because U and D have identical second moments,
    Q_U=Q_D=(2/5)I_3-(1/5)pp^T.
Therefore the individual five-ring fold means and the ten-ring fold mean coincide:
    T_U=T_D=(1/5)sum_U F_a=(1/5)sum_D F_a
             =(1/10)sum_{U∪D} F_a
             =-(1/5)(I_3+2pp^T).
The mean has eigenvalues -3/5 along p, -1/5 transversely. It is invertible and even under p↦-p.

**Interpretation:** The 10-channel fold mean alone cannot distinguish upper from lower ring, because F is quadratic/even in the direction. A physical native up/down marker requires an orientation-sensitive observable (such as an odd first moment, signed edge transport or ordered noncommutative record), not merely this even fold average.

## Theorem ORDER-1. Ring averaging and individual ring folding do not commute
Let P=pp^T and A=aa^T, with a a ring direction. Then |p·a|=1/√5. With T=-(I+2P)/5 and F_a=2A-I,
    [T,F_a]=-(4/5)[P,A].
This is a rank-two real skew-symmetric operator. Its two nonzero singular values each equal
    (4/5)|p·a| sqrt(1-(p·a)²)=(4/5)(1/√5)(2/√5)=8/25.
Therefore ||[T,F_a]||_2=8/25 and ||[T,F_a]||_F=(8√2)/25.
For a polar direction a=±p, [T,F_a]=0 exactly.

Thus ordered application of single geodesic folds and the collective ring mean has a native noncommuting residue, but **it is not identical to** the earlier 120-address group-algebra offset difference J(k,j), nor does it automatically implement a physical time arrow.

## Verified finite scope and negative control
The independent reproduction script checks all 120 vertices × 12 choices of pole = 1,440 configurations; every local first moment, second moment, fold equality, polar commutation and each of five upper ring commutator norms passes to <1e-9 (observed max first/second-moment error ~2.3e-16). The interpretation is geometrical and uses a chosen standard round-three-sphere connection. The corpus's physical edge connection, density response and scale-to-clock coupling remain open.

## Next required native bridge
Recover the actual historical field equation's typed edge flux and transport, then compare its odd-direction response with the first moment and its even response with T. Track the five shared receiving vertices of adjacent sources, include both pole directions as controls, and compute causal same-event transport. Do not equate the 30-tick nonlocal clock C with five nearest-neighbor hops or the numerical 8/25 coefficient with a measured coupling.
