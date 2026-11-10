# Proof and derivation protocol

## Claim grading
- **DEFINITION:** vocabulary/construction, not evidence of physical truth.
- **THEOREM:** proof follows stated axioms with a checkable chain.
- **PROVED-CONDITIONAL:** valid only under enumerated assumptions.
- **COMPUTATIONALLY-VERIFIED:** finite exhaustive check or numerical witness, with method, range and code.
- **IDENTIFICATION:** interpretive map between mathematical objects and physical quantities; requires explicit justification.
- **HYPOTHESIS:** testable unproved claim.
- **COMPARISON:** agreement with independent data; not a derivation.
- **OPEN:** not yet proved, undecidable from available evidence, or pending experiment.
- **RETRACTED:** incorrect or superseded statement retained with exact reason.

## Required record for each statement
`ID | exact statement | domain | hypotheses | dependencies | derivation steps | edge cases | units/conventions | falsification/negative control | source reference | status`.

A physically meaningful equation also records:
- mathematical objects and their domains;
- what is constrained versus free/empirical;
- units and frame conventions;
- gauge/coordinate dependence;
- whether existence/uniqueness/normalization are actually established;
- comparison and calibration datasets kept distinct;
- competing readings and known counterexamples.

## Ladder principle
A theorem is a conclusion, **not** a label bestowed by a result file. The proof ladder must separate (a) formal implication, (b) exhaustive discrete census, (c) numerical measurement, (d) physical identification. A claim may occupy more than one category but cannot upgrade itself through terminology.

## Three distinctions never to erase
1. Quaternion conjugate `conj(q)` versus inverse `q⁻¹ = conj(q)/N(q)` for nonzero q; equal only for unit norm.
2. Conjugation of each quaternion in a product versus reversal of product factors: `conj(ab)=conj(b)conj(a)`.
3. Algebraic correspondence with a familiar physical law versus an independent derivation and experimental test of that law.

## Editorial fidelity
No abridgment of an authoritative source during import. A new exposition can be written separately with a strict pointer to the original. Historical errors and corrections remain discoverable and citeable.
