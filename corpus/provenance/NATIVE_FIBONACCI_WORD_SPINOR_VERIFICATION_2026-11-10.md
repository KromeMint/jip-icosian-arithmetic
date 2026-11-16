# Native Fibonacci-word and central spinor-sign calculus — proof/witness manifest

**Research date:** 2026-11-10. **New theorem:** `corpus/research/NATIVE_FIBONACCI_WORD_TRACE_AND_SPINOR_CALCULUS_2026-11-10.md`. Same complete standalone theorem reproduced in Book I, Book II and Bridge I.

**Reproducible archive:** `native_fibonacci_word_spinor_atlas_2026-11-10.zip` in this conversation. SHA-256 `e1779847ac88c9f9799541b34c9c83dc41e66ac91298a590d37932671b8437c8`. ZIP integrity check passed, and all 21 additional payload hashes in its included `SHA256SUMS.txt` were checked exactly. Includes seven Python 3 scripts, two independently written source icosian multiplication algorithms, seven actual stdout captures, three generated CSVs and full theorem/manuscript.

## Independent executable sources and fingerprints

| Witness | SHA-256 | Verified result |
|---|---|---|
| `derive_fib_word.py` | `170535f22681c53bcb246fe0dea08238e506cfb430810a7c09d9153e41c6da56` | 120 golden quaternions; all 14,400 ordered pair states; 784 orbits; generating-subgroup classifications and 9 trace classes; exact commutator transformation |
| `independent_trace_census.py` | `672f892098757c84a2cd3c6be6019176c5812c84a37424e2a2e90aaf7d9c54c8` | Independent alternate quaternion multiplication, identical full orbit census, scalar trace-map identity for all pairs, 1,080 commuting pairs, exactly nine mutually distinct scalar conjugacy classes |
| `spinor_quotient.py` | `fd5215bd19b3b90e59a28b971c755a6167288d4f12d18c7f8226822eff41555f` | 60² quotient: 272 cycles; four-spinor-sign affine lift profile; exact reconstruction of all 784 120² cycles; all 57,600 sign-lifted initial states checked over repeated steps |
| `verify_inverse_shadow.py` | `6722eb6804bcdb340bdbe3dc17e578d1f90da610485c504fcd30c8d77b5ad3a7` | All 14,400 quaternion inverse/Galois-sign tests; all 120×14,400 conjugation covariance; 13,320 negative controls for naive order-preserving inversion |
| `golden_double_fibonacci.py` | `52ee00408b3fd49a599e357074f067af44f838cbd9a17228e42dc22af12dd0e3` | Fibonacci-indexed golden powers, exact Galois norms and reciprocal, negative control of ordinary additive Fibonacci law |
| `make_vertex_table.py` | `6cd1a7e92ba92d4bf574f53ba59804b162db7fe025898a2aaa5cf389033738ac` | Complete 120 doubled-coordinate golden quaternion lookup and antipodes |
| `verify_sign_character_boundary.py` | `c8f6d518d4d6b473e0f3943f55cefe2e65d2fb65756ef22d68c3ee1d23eee222` | Every one of 120 elements is an exact quaternion commutator, so no nontrivial 2I→C2 homomorphism; golden scalar norm and central-lift signs obey same recurrence but are distinct maps |

**Clean-copy execution:** all seven scripts reran in a separate directory; stdout results and all three CSV files matched the original run **byte for byte**. The modified independent trace witness, including the explicit nine-classes/nine-scalars check, reran and matched its clean copy too.

## Complete finite artifact coverage

- `fibonacci_word_states_14400.csv`: 14,400 records. SHA-256 `fc397822ac986ca21113b42c79740d0c26f50942bb7a6431766d4ba1451942ec`.
- `fibonacci_word_orbits_784.csv`: 784 records. SHA-256 `65b6ec1b7c1565a5b524d2cc47ab77075e71ab1a02ec559f40ff1ecb27468cb2`.
- `vertex_120_golden_coordinates.csv`: 120 exact coordinate records. SHA-256 `79fc8154bab5d3785e26e6e883dd892be67474ff72cb3a3f2702a904444251df`.

**Native index caveat:** CSV vertex IDs are lexicographic 0–119 quaternion coordinate indices; they do not match Hailo's historical/RTL ID assignments without explicit quaternion-key translation.

## Statement-status register

**Proved by symbolic native arithmetic:** `Q_n=phi^(F_n)` multiplicative recurrence and Galois sign; ordered Fibonacci-word inverse and subgroup preservation; exact commutator conjugate-inverse relation; nonlinear trace-register map and polynomial invariant; binary central-sign Fibonacci three-cycle and affine quotient-return theorem; inverse/Galois/conjugation transport covariance; finite-group commuting-pair counting identity.

**Independently verified finite claims:** 784 exact 120² pair-orbit cycles; 272 exact 60² quotient pair-orbit cycles; detailed subgroup-period profiles; nine commutator trace values/counts; 1,080 commuting seed pairs; all lift cycle types.

**Counterexamples/negative results:** indexed golden powers are not generally an additive Fibonacci String; naive quaternion inversion without factor-order reversal fails on 13,320 noncommuting pairs; center antipode does not act as uniform sign negation across word recursion; commutator trace does not uniquely identify a word path.

**Open:** any correspondence to the author's native 1080 clock family, four h30 clocks, physical trit, field-response equations, operator implementation on silicon, or validated hardware savings. None is asserted by this mathematical result.

No historical source, RTL implementation, physical architecture definition, or prior theorem was overwritten.

## Strict additional no-go (W-11)

The proved sign-functor lemma applies to golden unit norm χ=N_G, but it cannot be promoted to a nontrivial **global** group sign character on 2I. Every one of the 120 icosian elements occurs among all 14,400 ordered commutators. Any group homomorphism from 2I into an abelian sign group kills every commutator and thus is trivial. The ternary relative center-lift sign action and the global golden scalar norm may share the same mod-2 Fibonacci transition without being identical physical or mathematical observables. New witness, clean-run PASS, with explicit source hash above. The full mathematical chapter now contains this proof in §9.
