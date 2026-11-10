# Exact-verification manifest: native H24–H12 incidence-string calculus

**Date:** 2026-11-10. **Reference manuscript:** corpus/audits/NATIVE_INCIDENCE_STRING_CALCULUS_2026-11-10.md, duplicated in Books I, II and Bridge I.

## Separately executed witnesses

**A. Exact native-quaternion witness: native_incidence.py**

SHA-256: cccfde99689fcfd19c608b7ee879fc6384614b160c3876f5a8e74bdb05b5ae67

- 120 exact doubled-integer-golden quaternions; all 14,400 products checked for carrier closure, identity and inversion.
- Full element-order census: {1:1,2:1,3:20,4:30,5:24,6:20,10:24}.
- Exhaustive pair-generator subgroup closures, five H24 and ten H12; all H24 Q8⋊C3 and H12 Dic3 presentations checked against multiplication table.
- Five distinct order-24 conjugates and ten distinct order-12 conjugates, all self-normalizing, all 120 conjugations checked for the induced five-to-ten action.
- H24 pair intersections and H12 incidence, 45 H12 pair-intersections, the five-by-ten B map.
- Integer identities M²=3M+4J, 4P=M²−7M+4I, M³−11M²+24M=0.
- Five explicit cancelling quadrilaterals; a five-coordinate determinant **+1** verifies they form an **integral** basis of ker(B) over Z[φ].
- The ten basic M-generated Strings, a nontrivial golden two-lane String and a deliberately damaged incidence entry (negative control).
- Cycle census of induced five/ten permutation actions: 2 identity lifts, 30 double-transposition lifts, 40 three-cycle lifts, 48 five-cycle lifts.
- **Actual stdout:** group_exact_test.log. Exit status zero and final line ALL EXACT 2I INCIDENCE AND STRING TESTS PASSED.

**B. Independent complete subgroup-lattice witness: all_subgroups_exact.py**

SHA-256: 470cbf21d6f4cc2bfed6f73c38c029e207b434d7d512ad59a6c582a10d84416b

Independently of the assumption that every subgroup is two-generated, start with {identity}, adjoin every possible carrier element, close the resulting finite group, and repeat on every newly discovered subgroup until saturation. All 76 subgroups appear, with order-count distribution:

    1:1, 2:1, 3:10, 4:15, 5:6, 6:10, 8:5,
    10:6, 12:10, 20:6, 24:5, 120:1.

Both five H24 and ten H12 results coincide exactly with the separate pair-generator search. **Actual stdout:** subgroup_full_lattice_test.log. Exit status zero, final PASS.

**C. Independent K5-only incidence witness: independent_k5.py**

SHA-256: 6ba0c40b9038400c9ca3dd19a0f21ebfc1e6b13ff8a0ec9e98ad4b8bede09fe3

Build five labels and their ten unordered pairs without importing any carrier quaternion arithmetic. Independently check the integer identities, ten one-hot strings, both lanes of a nontrivial golden String, quadrilateral kernel examples, and the complementary Petersen operator's identities:

    P² = 2I − P + J;
    P³ − 2P² − 5P + 6I = 0;
    MP = PM.

Enumerate all simple incidence-graph cycles by canonical minimal-vertex ordering and direction reversal; counts are lengths 5:12, 6:10, 8:15, 9:20, and zero for 3,4,7,10. Enumerate all 60 even permutations of five labels; A5 orbit sizes are 5-cycles [6,6], 6-cycles [10], 8-cycles [15], 9-cycles [10,10]. Verify explicitly that an odd transposition swaps both split families. **Actual stdout:** k5_independent_test.log. Exit status zero, final ALL PASS.

## What the verification does and does not establish

These are **exact finite checks**, backed by deductive algebraic proofs of M²=3M+4J, the complementary comparison, the cubic annihilators and the integral kernel basis. There is no numerical fitting or floating-point tolerance. The exact cycle counts and group classifications have independently reproducible exhaustive finite algorithms.

The native h30 coordinating four-clock transition has **not** been derived as one of these incidence operators. No physical field law, material response, quantum probability, or resource-usage claim follows from these tests.

## Source delivery

The actual executed source scripts, SHA256SUMS.txt, stdout logs and execution README were exported together in the current conversation as native_incidence_string_mathematics_2026-11-10.zip. A shorter K5-only independent verifier is also committed at verification/native_incidence_string_independent.py. Its additional repository source commit is not itself a substitute for the archived three-script execution record.

All original historical Golden Arithmetic and String Mathematics documents remain unmodified.
