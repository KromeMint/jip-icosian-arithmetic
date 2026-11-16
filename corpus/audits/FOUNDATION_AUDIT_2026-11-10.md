> [!IMPORTANT]
> **REBUILT VERIFICATION NOTE — 2026-11-16.** This historical November 10 audit is preserved below with its original mathematical arguments. Its previously unsupported attribution to the *committed* `foundation_exact.py` is superseded: the original file never passed with the incorrect j-row. A source-preserving copy with the Hamilton j-row corrected and 64 basis associativity gates added now passes **all original assertions** in [GitHub Actions run 43862406251](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43862406251) on commit `b4c893d05f1cc000f6075dfe82788918304732e9`.
> The executable results for carrier, R29a, ordered transport, 720 edge-link products, golden continuation, R17 and R40 now have actual SHA-bound execution evidence. Historical physical interpretation, field-equation derivation and source-reconciliation prose remains research material, not automatically verified by that run. The old unaltered audit is retained at [archive snapshot](https://github.com/KromeMint/jip-icosian-arithmetic/blob/archive/retired-uncertified-main-2026-11-16/corpus/audits/FOUNDATION_AUDIT_2026-11-10.md).

---

# Foundation audit A — historical mathematics and field-equation dependencies

**Date:** 2026-11-10  
**Scope:** initial deep reconciliation of the uploaded C-PrimeFramework field equations / proof ladder and historical V4–V7 ladders, the Rosetta augmented ladder (R1–R40), the later V3 field-equation transcription, and the original String Mathematics v4/v5/v6 materials. This is NOT a complete audit of the 141-file archive. Original mathematical language and symbols are retained. No external critic's verdicts govern this manuscript.

## 1. Independently re-derived exact carrier results

The independent checker `verification/foundation_exact.py` reconstructs the 600-cell in the integer-pair representation of `Z[φ]`, representing twice each coordinate. It verifies:

- 120 distinct vertices, all with exactly unit quaternion norm;
- 720 undirected neighbor edges at the exact overlap `φ/2`;
- twelve neighbors at each vertex;
- 30 exactly orthogonal vertices to each vertex;
- 60 antipodal pairs; and
- distance shells `(1,12,32,42,32,1)` from **every** vertex, graph diameter five.

A separate numerical diagonalization of the **exactly constructed** adjacency matrix finds the normalized adjacency eigenvalue `φ/2` with multiplicity 4; numerical diagonalization is supporting evidence, not the exact spectral proof. The full eigenvalue census is compatible with R40 C1.

An independent exact checker also verifies the R29a within-pair construction: 30 order-four elements, 120 ordered orthogonal pairs, all 120 constructed `w=(-1+e_A+e_B+e_Ae_B)/2` present in 2I and satisfying `w³=1`; the outputs comprise 20 distinct elements of multiplicity 6 each. Its tilt is `arcsin(1/√3)` by orthogonality of the imaginary triple. This **recovers an important full construction** otherwise easy to lose when only the later phase expression is retained.

An explicit exact triangle verifies that the proper transport product telescopes to identity while the forward index product has real part `φ/2`, yielding a 72° SO(3) rotation. Additionally, an exact exhaustive check of **all 720 five-link cycles** confirms each edge has five common neighbors forming a 5-cycle, every properly ordered holonomy equals the identity and each index-ordered product has real part exactly −1/2. The canonical tangent SO(3) angle therefore has magnitude 120°. This removes the earlier outstanding five-link census from the reconstruction list.

## 2. Specific mathematical defects and necessary repairs

### A-01 — F7 / R17 missing radical factor (actual equation error)

The historical F7 and R17 display `11=27|T₅(√(2/3))|`. Yet direct polynomial evaluation of `T₅(x)=16x⁵−20x³+5x` gives

```
T₅(√(2/3)) = −11√6/27.
27|T₅(√(2/3))| = 11√6  ≠  11.
11 = (27/√6)|T₅(√(2/3))| = |64−120+45|.
```

The Chebyshev derivation and integer 11 survive; **the displayed equality needs the divisor `√6`**. The error was carried into the later Field Equations V3.

### A-02 — R40 C5: the 'golden pair law' is not universal over d

The augmented R40 declares `τ_d τ_d^gal = d²/(d²−d−1)`. Direct substitution into the same document's `τ_d=1/(1−λ_d/12)` yields:

| Register | Actual `τ_d τ_d^gal` | Printed proposed value | Result |
|---|---:|---:|---|
| spinor-2 | 4 | 4 | equal |
| colour-3 | 9/5 | 9/5 | equal |
| Clifford-4 | 16/9 | 16/11 | **different** |
| quintet-5 | 1 | 25/19 | **different** |
| six-dimensional | 36/49 | 36/29 | **different** |

Thus the displayed rational form is supported for the **specific spinor and colour pairs** but cannot be presented as a general all-register law. The correct general expression is

```
τ_d τ_d^gal = [(1−λ_d/12)(1−λ_d^gal/12)]⁻¹,
```

with any simplification proved on its own register domain. R40 C1 (spectrum) and C2 (coupling identity) are not invalidated by this error.

### A-03 — F18 still contains an internally invalidated winding statement

The late Field Equations V3 includes F18: ±6° transit winding and 360° per floor. But the separately preserved later work `The_Silence_the_Braid_the_Necklace_and_the_Gates` explicitly reports that a coordinate-chart singularity at two belt seats caused this apparent result and that a chart-independent census found no corresponding net floor winding. **F18 must not be carried forward as a current floor theorem.** Preserve the original formula and the debugging history; replace the active derivation only after verifying the revised great-decagon flow and chart-free linking statements.

### A-04 — Original String Mathematics scope reduced by early IAM Book I

Historical String Mathematics v4 defines **Prime Strings as arbitrary recursive sequences** `P₀=s, P_{n+1}=f(P_n)`; the natural-number string is one instance, not the general definition. It also distinguishes **direct substrings** `g(x_n)` from **comparative substrings** `h(x_n,x_{n+1})`, with split sign/magnitude outputs. Our original IAM Book I documented only the power-string/forward-difference special case. This omits meaningful mathematical structure: it is now restored to the revised Book I. The finite-difference theorem applies to the power base with `f(n)=n+1` and difference comparator, not every possible string lineage.

### A-05 — Golden field, quaternion field and phase field cannot all be one real number field

`Q(√5,√6)` is a subfield of the real numbers and **does not contain** `ω=e^{2πi/3}` (imaginary part nonzero). Neither does it contain `π`. Some corpus discussions place these quantities in the same 'native field' without specifying extension. Establish exact domains separately:

- `Z[φ]` and `Q(√5)` for the carrier and rational golden arithmetic;
- quaternions over `Q(√5)`;
- `Q(ω)=Q(√−3)` for the nonreal third root of unity;
- field composita when both algebraic systems are used; and
- a real/transcendental extension for rotation angles involving `π`.

This is a type/domain correction, not an objection to using phase or angle quantities.

### A-06 — Left multiplication is not selected by Gram preservation alone (R3)

For any unit quaternions `g,h`, both `L_g(q)=gq` and `R_h(q)=qh` are real orthogonal, orientation-preserving maps of `H`. Their combinations `q↦gqh` also preserve the real inner product. Therefore the proof of R3 cannot deduce *left multiplication uniquely* from Gram preservation alone. The chosen **registration axiom / left-action convention** must be stated as the additional selector, or a separate uniqueness theorem with stronger hypotheses must be supplied. The verified `L_g∈SO(4)` fact remains true.

### A-07 — SO(4) double-cover bookkeeping (R22)

At Lie-group level the correct relation is
```
Spin(4) ≅ SU(2)_L × SU(2)_R,
SO(4) ≅ (SU(2)_L × SU(2)_R)/{(1,1),(−1,−1)}.
```
An unqualified equality `SU(2)_L×SU(2)_R = SO(4)` drops the central `Z₂` quotient. This matters for double-spinor coverage and any later clock-family argument.

### A-08 — Physical three-field equation still requires a stated coupling mechanism

F11 gives `(curv_e−Λ)=G_nat ρ̂_e`; the arithmetic identity `G_nat=κ/(1−φ/2)=2φ²π²/9` is exact. R40 supplies a particularly interesting independent **register persistence** interpretation for its numerical factor. But one still needs to derive the mapping from the registered density to `curv_e`, the source-response operator, and any constitutive or steady-state dynamics. **The arithmetic of a coupling does not alone derive the field equation.** This is a concrete missing derivation, not an external terminology verdict.

### A-09 — String-to-geometric scale-link operator requires uniqueness or a selector

The String Mathematics v6 document tests `T(q)=g₆q` with `g₆=(1−i−j−k)/2` and `g₆³=−1`. Norm conservation follows rigorously from unit-quaternion multiplication, and the order-six closure follows from the chosen element. The additional identification of that selected `g₆` with the **unique string-derived three-order transform** requires an explicit construction from the direct/comparative string operations, or a criterion selecting it. Restore the v5 alternative quaternion encodings (scalar role A–D) rather than silently treating one choice as inevitable.

### A-10 — Early First Principles branch does not imply additivity for arbitrary intermediate states

The older logarithmic distinguishability construction includes an additive chain law. For arbitrary normalized vectors, this is false without a special composition or conditional-independence assumption. Let p=r=(1,0), q=(1,1)/√2: then I(p,r)=0 while I(p,q)+I(q,r)=2 bits for I=−log₂|⟨.,.⟩|². Tensor-product additivity still holds. The original proof is archived for scoped recovery (see EARLY_FIRST_PRINCIPLES_AUDIT.md).

## 3. Field-equation proof dependency matrix — first pass

This matrix describes what the existing sources supply and what this audit independently checked; it does NOT assign external judgments about scientific terminology.

| Field equation | Principal mathematical dependence | This-pass observation / next check |
|---|---|---|
| F1 carrier/observer | R1–R4 | exact carrier rechecked; R3 left-selection hypothesis needs precision |
| F2 unital channel | R5 | algebraic CP/TP/unital derivation carried; distinguish quantum fixed algebra from classical marginal |
| F3 relaxation/time | R6–R9 | shell depths and nontrivial eigenvalue checked; cross-scale dynamics need standalone map |
| F4 generation | R10 | 40 disjoint order-three cycles follow if chosen order-three element acts by left multiplication; recheck operator selection |
| F5 Clifford/transport | R11 | maintain distinct imaginary-part and full relative-quaternion operators |
| F6 developments | R12–R13 | exact triangle worked; **720/720 five-link products independently verified** |
| F7 radicals/11 | R16–R17 | **printed Chebyshev identity repaired** |
| F8 colour/flavour | R18–R20 | numerical principal-log Lie closure reproduced at dimension 8; exact proof and complex phase-field domain remain to formalize |
| F9 amplitude quadrature | R24 | C3 trigonometric identity sound; mapping of within-vector norm to amplitude is a separate definition to show |
| F10 curvature | R14 | numeric `κ=π²/9` exact; relation of Milnor factor to discrete development requires explicit map |
| F11 three-field coupling | R15/R40 | numeric coupling exact; source-response derivation still missing |
| F12 matter link | R25 | **exact group conjugation census reproduced:** character values by element order 1/2→12, 3/4/6→0, 5/10→2; matches 1⊕3⊕3′⊕5 on A5 |
| F13 dual actions | R21–R23 | central Z₂ quotient and left-action choice need precision |
| F14 fractional grading | R27 | given five source multiplet classes with multiplicities (6,2,3,3,1) and Y₆=(1,−3,−4,2,6), exact linear and cubic weighted sums both equal 0; the assignment itself remains an independent construction to justify |
| F15 mass/register | R25–R26/R40 | retain full register spectrum and restricted matter-lattice spectrum as distinct sets; fix R40 general pair-law scope |
| F16 phase | R29a/b | **R29a full 120-pair construction recovered and checked**; phase-role map remains explicit |
| F17 numerical forms | R24–R29 | algebraic forms distinguished from measured comparisons; independently regenerate input values before comparing |
| F18 transit winding | later hunt correction | **prior ±6° result invalidated by chart singularity; not current** |
| F19 belt hexads | belt hunt documents | original census preserved; independent 30-seat ring incidence checker remains to write |

## 4. Important recovered derivation families

1. **String Mathematics v4–v6**: arbitrary recursive Prime Strings, general direct and comparative lineages, split comparisons, four quaternion-scalar encodings, norm and finite-order transform; much was not present in the initial IAM Book I.
2. **R29a**: the *complete* within-pair → order-three-element → tilt → 20-class/six-fold census. Recover this in full, not just the numerical phase.
3. **R40**: spectral ownership by spinor-2, persistence, mass/retention expressions, nine-class sag profile. Distinguish correct special-case identities from invalid general statements.
4. **Historical transport algebra**: proper path-ordered holonomy versus noncommutative index-ordered development, including the corrected five-link product order.
5. **Belt/decagon hunt**: graph-independent orientation, chart singularity counterexample, great-decagon forced continuations and linkage; needs a coordinate-free rebuild.

## 5. Remaining tasks before 'foundation complete'

- Full byte-preserving original DOCX archive, hashes, and complete version graph (current repo contains selected text sidecars and a 141-file index, not all originals).
- Full source-to-source alignment of 141 historical files, **plus** the String Mathematics source branch and later findings.
- Independent algebraic reconstruction of all R1–R40, every added case, all F1–F19, every operator domain, and counterexample.
- Canonical symbol glossary including field extensions, product order, Galois versus quaternion conjugation.
- F8 exact matrix closure beyond numerical rank, F14 multiplet-assignment derivation beyond verified anomaly sums, F19 belt trichotomy and all newer clock/orientation material. **F6 five-link census and F12 conjugation character completed in this pass**.
- Do not move into node ordering, physical plate architecture, or computation until this work has been reconciled.

## Source map
- `KromeMint/prime-framework-physics`: `The Seven Books/The Work/Old Data For Reference/CurrentNewTheoryV_4(Final)` through `CurrentNewTheoryV_7(Dynamo)`, plus `_sidecars/history/rosetta-2026-08-04/Corpus To Be Consolidated/5 - C-PrimeFramework_ProofLadder.docx.md`.
- `CurrentNewTheoryV_9(RealMass)/C-PrimeFramework_FieldEquationsV_3.docx` (derived transcription).
- `Corpus To Be Consolidated/The_Silence_the_Braid_the_Necklace_and_the_Gates.docx` (derived transcription).
- `Compute Model/String Mathematics/String_Mathematics_Foundations_v4.docx`, `String_Mathematics_Foundations_and_Quaternion_Transform_v5.docx`, `v6.docx` (derived transcriptions).

Historical sources are preserved unchanged in `corpus/historical_transcriptions/`. **No new authored statement is made authoritative merely by publication date.**
