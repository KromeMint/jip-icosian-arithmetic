# Audit B — early first-principles lineage and non-transferable assumptions

**Date:** 2026-11-10. The earliest First Principles v1.0–v1.2 and their expanded Claim Proofs have been imported as immutable historical transcriptions. Their mathematical content is not to be automatically grafted onto the later quaternion/600-cell reconstruction.

## B-01: An earlier distinguishability proof uses a different starting axiom system

The early documents define
```
I(p,q) = −log₂ |⟨p,q⟩|²
```
from a representation-space inner product, invariance, additivity, monotonicity and continuity. This is a mathematically useful logarithmic functional-equation construction, but it is not a cold derivation from the same premises as the later native `Re(conj(a)b)` quaternion overlap.

There is an explicit **additivity-domain issue**:

- For independent tensor products `p=p₁⊗p₂, q=q₁⊗q₂`, squared overlaps multiply, hence the negative logarithms add. This is an exact theorem under the tensor product hypotheses.
- For an arbitrary chain `p→q→r`, additivity is false without a composition rule giving `|⟨p,r⟩|² = |⟨p,q⟩|² |⟨q,r⟩|²`.

**Counterexample (exact):** `p=r=(1,0)`, `q=(1,1)/√2`. Then `I(p,r)=0`, but `I(p,q)+I(q,r)=1+1=2` bits. If the early proof intends a special sequence of conditional projection states, its precise law must be stated. The word 'chain' alone cannot supply multiplication of overlaps.

Recover the complete logarithmic uniqueness argument only together with its valid domain, then decide whether it belongs as an optional extended construction rather than a founding IAM axiom.

## B-02: Early G₂/SU(3) and later clock/shift su(3) are distinct constructions

The v1.x documents discuss a G₂/octic (octonionic automorphism) route to SU(3) through a stabilizer/branching. The later R18–R19 route obtains the eight-dimensional Lie algebra from a finite three-state Weyl–Heisenberg clock/shift pair. They may furnish related representations, but an equivalence map has not yet been provided. **Preserve both derivation families; do not replace one with the other merely because both involve SU(3).**

## B-03: Earlier metric via Hessian of log-density differs from later discrete torsion/development

The v1.x source defines an emergent metric from a Hessian of a density profile; later sources describe a flat quaternion transport plus separate noncommutative index developments. These are not automatically equivalent notions of curvature. To reconcile, specify their domains, metric, connection, and the map (if any) from density Hessian to group transport development.

## B-04: Early fixed-point/vacuum-suppression and effective-mass mechanisms may contain useful lemmas

The early Claim Proofs contain domain-theoretic fixed-point arguments, vacuum suppression, and effective Yukawa-type mass expressions. They rely on early representation-space and density assumptions that may not survive in the later native corpus. Recover the mathematical calculations and explore whether they can be restated using the native objects **without silently importing their premises**.

## B-05: The first carrier proof needs a uniqueness qualifier

The separate `PrimeFramework_Foundation.docx` calls 2I 'the unique 120-element subgroup of the unit quaternions'. Without a condition this is false: the unit quaternion group has cyclic `C₁₂₀` subgroups and binary dihedral subgroups of order 120. Thus cardinality 120 alone cannot derive the binary icosahedral group. A selection proof must state the relevant nonabelian icosahedral, adjacency, H4 or other structural hypotheses.

## B-06: Recovered exact self-incidence identity

Using the exact regenerated graph, for **every** one of the 120 vertices `v`, there is exactly **one** vertex adjacent to all twelve neighbors of `v`, and it is `v` itself. This independently verifies a concrete incidence claim underlying the historical 'self-referential central icosahedron' language.

This is a graph-theoretic incidence fact; deriving the full twelve radial-cell arrangement and its claimed `φ²` scale requires a separate reconstruction.

## Placement

- Preserve original first-principles documents under `historical_transcriptions/early_first_principles/`.
- Separate optional or historically distinct mathematics in a **branch register**.
- New Book I starts with recursive String Mathematics, not a Hilbert-space axiom or externally selected likelihood.
- No older chain, G₂ construction, Hessian metric or effective mass may become an IAM foundational theorem without explicitly connecting its premises to the adopted base.
