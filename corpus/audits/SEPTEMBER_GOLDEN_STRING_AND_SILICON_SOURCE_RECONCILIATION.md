# September source packet — native Golden Arithmetic, String Mathematics, and silicon semantics

**Reconciliation pass:** 2026-11-10. **Sources received from the author:** `IAM_1_Mathematics.md` (17 September 2026); `Icosian_Hilbert_and_Born_For_Free.docx` (14 September 2026); `ICOSIAN_TICK_NATIVE_COMPUTE.docx` (September 2026); and `String Mathematics - Silicon Milestones and Roadmap.docx` (10 September 2026). These are historical primary claims; the present ledger does not alter source documents. Their claims are distinguished from exact new proofs and from implementation-specific test reports.

## Recovered native mathematical and implementation content

1. **Golden-pair arithmetic:** two integer coefficients represent `a+bφ`, with `φ²=φ+1`, product `(ac+bd,ad+bc+bd)`, and specialized `φ(a,b)=(b,a+b)`. This is genuinely exact, without a floating-point approximation to φ.
2. **String process representation:** values, forward differences and comparative tuned lineages are separate ordered state objects. The early brief proposes a quaternion packet `(W,ΔW,Δ²W,Δ³W)` as a discrete jet. This is a *design encoding* requiring an explicit map to the carrier quaternion; four coordinates alone do not prove this identification.
3. **Cyclic carrier implementation:** the September compute brief records a specific tested `C(q)=g₅qg₆` circuit, four 30-step loops, `C¹⁵(q)=-q`, and verified routing of successors plus validity masking. This is an implemented **candidate permutation**, not by definition the complete native clock/h30/orthogonal-shadow system.
4. **Hardware evidence reported in the September 10 brief:** 1,024/1,024 physical logic-analyzer samples matched; 18/18 ALU and tick tests; 68/68 compiler/instruction tests; 35/35 focused string-to-carrier bridge checks; physical engine and pipeline comparisons. These are **source-reported historical test results**, not rerun in this audit. The device build recorded nonzero DSP and BRAM; a different sieve72 build reported 0 DSP. Never merge these separate designs into one utilization claim.
5. **Finite-String boundary:** the implementation's physical carrier circulates, but the String process may have a finite endpoint. A validity bit prevents logical wraparound, so a physically closed permutation and a terminating mathematical substring can coexist without identifying their boundary conditions.
6. **Readout:** the native-compute brief distinguishes readout by permutation from scalar addition/tree reduction, and reports routed 72-lane sieve numbers. Those particular engineering tradeoffs belong in the Compute book, not as an axiom of Golden Arithmetic.
7. **Hilbert/Born source:** the September 14 note proposes an inner-product and intensity construction on native icosians and separately lists an abstract reconstruction using named external mathematical theorems. Preserve these as *historical routes and hypotheses*. Neither should silently become a proven probability law merely because a squared overlap is algebraically available.

## Necessary exact distinctions (new reconciliation, not silent source changes)

### R-S1 — Antipode is not Galois conjugation

`A(q)=-q` negates all four quaternion coefficients; `σ` changes each golden coefficient `a+bφ` into `(a+b)-bφ`. They are different maps: on the unit scalar `1`, `A(1)=-1` but `σ(1)=1`; on `φ`, `A(φ)=-φ` but `σ(φ)=1-φ`. Therefore the source's `C¹⁵=-I=σ` cannot stand as one identity. In the tested two-sided permutation, `C¹⁵=A`; `σ` is a separate field involution. Both square to identity and can be considered together, but only after deriving their relationship on the relevant domain.

### R-S2 — Exact ring arithmetic does not imply arbitrary exact real arithmetic

`Z[φ]` is closed under addition, subtraction and multiplication. `Q(φ)` additionally permits nonzero division. A finite `mφ^s` format with `m∈Z[φ]`, `s∈Z`, still has values only in `Z[φ]` because `φ` is a unit of that ring. In particular `1/10∉Z[φ]`. Thus `0.1+0.2=3/10` is representable **exactly** only if the register incorporates rational denominators or an extension beyond that stated integer-ring format. The historical oracle check may have used such an extension; its full implementation requires inspection before the format is claimed universal. Exact algebraic arithmetic is not a representation of every real number.

### R-S3 — General golden multiplication is not automatically add-only

Specialized multiplication by `φ` or `φ^n` uses Fibonacci lane recurrence; general `(a+bφ)(c+dφ)` contains variable products `ac,bd,ad,bc`. A particular DSP-free circuit may implement these via bit shifts/LUTs/serial arithmetic, but the mathematical identity alone does **not** remove variable multiplications. Keep the algorithm/data-width/RTL evidence separate from the ring identity.

### R-S4 — Exact square roots require a declared domain

In an exponent register K=2s, the square-root rule `K↦K/2` is exact as an integer-register update only for even K. An odd K needs an additional exponent-resolution bit or an exact fractional exponent representation. An arbitrary `√(a+bφ)` need not lie in `Q(φ)`. A bit-shift cannot establish square-root closure for the entire golden ring.

### R-S5 — Carrier coordinates and scaled representatives

The 600-cell coordinates contain halves. Some coordinate numerators are integer golden pairs, but the vertex coordinates are, in general, elements of `(1/2)Z[φ]` and not literally all elements of `Z[φ]`. An exact dyadic denominator register is a representational necessity, not a fitted normalization.

### R-S6 — Norm/inner product versus probability

The real-valued quaternion overlap `⟨p,q⟩=Re(conj(p)q)` and its square are exact native geometric quantities. A squared overlap being defined is not, without a state/event/measurement rule, a theorem that physical event frequencies equal that square. Keep the source's geometric intensity and abstract probability-reconstruction claims separately labeled until their additional premises are established. Also, a single real 4D overlap and a complex amplitude-space inner product require an explicit map; they are not the same object by declaration.

### R-S7 — Number theory identities and computation

The Frobenius reduction `φ^p≡φ` or `1-φ` modulo primes p (excluding ramification at p=5) is a finite-ring algebraic fact with an explicit prime hypothesis. It does not alone establish an exact equivalence test for arbitrary composite primality. The sieve, Lucas tester and difference-of-squares engines need their own input domains and proofs, and their source-reported test counts belong in an implementation ledger.

## What to build from these sources

- Book I **Part B**: all native comparative operations, tuned compositions, products, ratios, exact reconstruction/termination, right/left order and validity boundaries.
- Book I **Part C**: golden-pair fields, dyadic quaternions, rational denominators, exponent-resolution rules, unique and non-unique encodings and exact identity witnesses.
- Book II / Bridge I: explicit maps from finite String states and their validity bits to *specified* carrier permutations, rather than replacing the native clock definition.
- Book IV / Bridge III: retain the geometric squared-overlap construction as a candidate observables layer, separated from the imported abstract route and any physical-frequency statement.
- Compute materials: preserve original route/sample/bitstream evidence, distinguish early nonzero-DSP prototype from later 0-DSP sieve builds, and record the exact operation contracts.

**Evidence boundary:** This file audits the **statements** of the supplied packet and exact algebraic implications. No bitstream, original runtime log or silicon measurement was reproduced in this pass.
