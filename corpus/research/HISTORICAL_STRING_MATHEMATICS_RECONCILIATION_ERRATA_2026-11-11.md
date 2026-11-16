# Historical String Mathematics to unified corpus — exact crosswalk and non-destructive errata

**2026-11-11.** This is a source-sensitive reconciliation report, not a replacement of the original mathematical writings. Read the historical files in their own terminology first; all derived bridges below are labeled additions.

| Historical source | Author's mathematical object preserved | Unified chapter location | Boundary / remaining gap |
|---|---|---|---|
| Module 1 — Foundations | Prime `P_n=f^n(s)`; Base; Direct/Comparative/Split; String Tree; Root / Terminator / Ghost `Δ^k n^k=k!` | Book I §§1–2 | No factorial Root theorem for arbitrary generators/comparators |
| Module 2 — Ratio Lineage | partial ratio comparator; logarithmic bridge; Fibonacci fails finite difference/ratio closure; exact φ-gap/Cassini | Book I §§4.1–4.2 | Requires `F_n≠0`; no finite exact ratio termination |
| Module 3 — Tuned Comparisons | `(E−r)`; Fibonacci three-input residual; damage/left-edge reconstruction | Book I §§2,4 | Char-zero and central coefficient/domain restrictions |
| Module 4 — Number Without a Base | integer register evaluation; carrying as normalization; digit-wise additive lineage | Book I §§1,9 | Finite hardware width and normalization cost are separate |
| Module 5 — Sum and Product | four comparator relationships; sum=`E+I`; product-log bridge under valid domains | Book I §§1,4,7 | Multiplicative `1` Terminator is not additive-zero Terminator; no noncommutative log shortcut |
| Module 6 — Digit Sets | bounded signed-digit unique zero; local carry-free protocol and radix≥3 conclusion | Book I §9 | Applies to that protocol, not an impossibility claim for any binary circuit |
| Foundations v4/v5/v6 | quaternion scalar placement alternatives, norm, ordered products and order-six exemplar | Book I §7; String Holonomy SH-01/SH-11 | Scalar placement not decided by algebra alone |
| Native Golden Arithmetic | exact `Z[φ]`, Galois, dyadic representation, φ step, norm and partial inversion | Book I §3 | Rational inversion and root exponent may leave integer lanes |
| Native Fibonacci coordinate/top papers | seed-tagged normalized Fibonacci, k-factor product recurrence, Cassini quaternion top | Book I §§3,5–8 | Product bound can exceed minimal order |
| 600-cell 120/216 work | nine conjugacy operators, 24-cell subsystem cosets, 720-edge Hodge and 23 interface cycles | String Holonomy SH-06–SH-11 | Abstract connections are not physical IAM gate measurements |

## Three explicit algebraic distinctions to retain as errata

**E1. Golden Galois versus antipodal fold.** The early `IAM_1_Mathematics.md` overview states `C^15=-I` is *equal to* golden Galois `σ`. These are not the same map. Counterexample on the scalar quaternion identity `q=1`: `σ(1)=1`, but `-q=-1`. The tested two-sided clock's half-tick is the antipodal **seat permutation**. Golden Galois is a coefficient-field automorphism that sends original 2I to a generally different embedded shadow 2I. The old prose is preserved but must be marked **false as an equality of operators**. No change to the native `φ²=φ+1` axiom or true `C^15` test is required.

**E2. Golden exactness domain.** `Z[φ]` contains all integer pairs `a+bφ` but **not** arbitrary rationals such as `1/10`; exact `0.1+0.2=3/10` needs a rational denominator/extended fixed-point representation. Exact representation requires no rounding *within the chosen algebraic domain* and sufficient width; it does not prove every real number is finitely representable. Golden exponent states for noninteger powers are distinct symbolic-domain representations, not automatically integer golden coefficients.

**E3. Resource interpretation.** Multiplication by the fixed unit φ uses the integer register transform `(a,b)→(b,a+b)`; **arbitrary variable** pair multiplication `[a,b][c,d]` contains products `ac,bd,ad,bc`. It can be implemented with LUT/serial arithmetic without DSP, but cannot be called zero-work merely from the symbolic identity. Comparisons between recurrence and direct schedules need their own RTL or measured implementation.

## One important two-model shadow separation

The 2026-11-11 23-interface-cycle analysis treats two different abstract shadow edge sets:

- **Metric shadow M**: build nearest neighbor independently at `φ/2`. Golden Galois **does not** preserve this edge graph.
- **Transported shadow S**: transfer original edges by `σ`. Every copied edge has dot `ψ/2`. Galois **does** define a simplicial map into this *transported* graph, but it is not the metric nearest-neighbor graph.

The former is the original/shadow **metric** union used by the earlier 216-vertex Hodge audit. The latter is a new, precisely typed algebraic construction; both have the same 24-point gluing topology and `F23`, but their transport routes and metrics differ. The exact independent programs find that their shadow edge sets have *zero common edges*. Do not attach a physical clock to either merely because the two models have equal Betti numbers.

## Proper source and proof priority

1. Preserve untouched historical transcriptions and source ownership.
2. For each manuscript assertion, distinguish `historical definition`, `new derivation`, `finite independent exact witness`, `hypothesis`, and `refuted/prohibited inference`.
3. The actual native four-clock 1080-phase construction, Prime-state sign trit, physical `rho_hat_e` and field equations require their own complete source-derived transport and state definition; none is settled by a similarity of orders or register counts.
4. If an earlier simplification omitted a source's Prime/String vocabulary, restore the original full definitions rather than silently redefining Prime String as the Fibonacci sequence.