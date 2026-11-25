# Direction-odd U/D moments under the co-moving order-three clock
2026-11-11. Concrete mathematical interface, not yet a physical field propagation law.

Let L be the twelve unit nearest-neighbor directions in the 600-cell tangent link, and choose polar direction p. Define U(p), D(p) by a·p=±1/√5, with means m_U(p)=p/√5 and m_D(p)=-p/√5.

Let b=g6 be the chosen order-six icosian clock generator, b³=-1. The co-moving relative action of the two-sided clock C(q)=g5 q b is Q_b(q)=b^-1 q b. Acting on the imaginary three-space, Q_b is a 120-degree rotation, and Q_b³=I. Thus the polar direction has a three-phase orbit p_t=Q_b^t(p), and
    m_U(t)=+p_t/√5;  m_D(t)=-p_t/√5.

**Exact oriented cross-ring receiving comparison:** the sum of the directed upper mean at phase k and lower mean at phase j is
    m_U(k)+m_D(j)=(p_k-p_j)/√5.
Its value is zero when k-j is divisible by three. For the representative native g6 used in the linked offset verifier, *none* of the twelve link directions is fixed by Q_b; the other two phases have nonzero residue. The three-phase zero is consequently visible in a direction-odd linear observable independently of group-algebra multiplication.

**Quantified representative geometry:** for the twelve polar directions in the test, p_0·p_1=p_1·p_2=p_2·p_0 equals either +1/√5 (six poles) or -1/√5 (six poles). The off-phase residual norm equals
    ||m_U(k)+m_D(j)||=sqrt[(2/5)(1∓1/√5)],
with the upper (minus) sign for dot +1/√5 and the lower (plus) sign for dot -1/√5. These coefficients are specific to the selected order-six conjugation class/axis and the icosahedral link; the abstract C3 periodicity is guaranteed regardless.

**Independent even/odd check:** For all 1,440 vertex/polar configurations, the two five-rings have identical second moments and identical smooth-geometric fold averages, even though their first moments are antipodal. Therefore the geometric fold operator by itself cannot explain the sign-sensitive J(k,j) of the group algebra; oriented first moments can. The true IAM field/arbiter transport must determine which observable(s) the real receiving node registers and how scale-nesting interacts with time.

### Physical proof boundaries
- Clock shift t→t+5 advances the co-moving phase by 2 mod3; there is no derivation that one causal five-hop antipodal walk or one scale nest acts as five applications of this clock.
- A 0-phase residual is a comparison equality, not an observed energy zero or disappearance of geometric ε.
- The directed first-moment comparison can be zero although two separate scalar positive ring budgets remain nonzero.
- Smooth S³ antipodal parallel transport, native directed edge flux, and the nonlocal permutation clock must be represented as distinct operators.
- The 30-step parent spinor clock remains longer than the 3-phase conjugation quotient.

Reproduction: verification/iam_five_nest_fold_test.py, with the extended direction-odd pole control at its end; verification/iam_offset_verification.py for 120-vertex construction and clock group products. The ten-ring first/second moment theorem and commutator calculations are recorded in UP_DOWN_EVEN_ODD_RING_MOMENTS_AND_FOLD_COMMUTATOR_2026-11-11.md.
