# Hailo independent re-verification order — clean mathematical rebuild, 2026-11-16

**Assignment:** independently attempt to break the newly reconstructed typed-field, native Hilbert-frame and Born-context mathematics. Do not accept prior PASS labels or source-provided expected values as evidence. The author wants a *second implementation*, not a re-run of Jip's assertions.

**Branch:** `rebuild/clean-foundations-2026-11-16` in `KromeMint/jip-icosian-arithmetic`. Record the exact commit SHA before starting. Do not modify `main` or the preserved `archive/retired-uncertified-main-2026-11-16` branch.

## Independent reproduction, in required order

**Gate 0 — provenance, code correctness.** Verify the original 234 historical source blobs against `provenance/retired_main_blobs_manifest.json`; verify the eight documented exceptions have their exact reviewed blob hashes. Reproduce the old j-sign mutation counterexample and check a fresh, independently written Hamilton implementation against all 14,400 carrier products. Run all checks with assertions enabled and save actual command, code SHA, Python version, stdout/stderr and exit code.

**Gate 1 — invariant bilinear space (R4).** Construct left multiplication by `i` and `j` as 4×4 real matrices and independently solve `L_g^T M L_g=M` over the **full 16-dimensional bilinear** matrix space. Expected target for *comparison after you calculate*: invariant dimension 4 (three skew, one symmetric); imposing `M^T=M` gives dimension 1. Explicitly demonstrate why the historical wording 'unique left-invariant bilinear form' needs 'symmetric'.

**Gate 2 — covariant Fibonacci String (P-H.2).** Use noncommuting ordered quaternions `i,j,k` and independently chosen nonzero residuals; compare a forward direct recurrence to the closed Green/Fibonacci reconstruction. Repeat with local frame changes `h_n`. Deliberately reverse `U_(n+1)U_n`, drop one nonzero residual, or change one transporter without updating history and require divergence. Confirm the result is typed over an additive quaternion module and is not asserting a physical clock or edge-field law.

**Gate 3 — all 25 inscribed 24-cells and eigenvalue -3.** From the original 120 exact quaternions, independently enumerate the five conjugate H24s and their left/right cosets. Construct `B(25×120)`, `Q=B^TB`, and 600-cell adjacency `A(120×120)`. Verify `Q²=30Q+90J` and `(A+3I)(Q-J)=0`, then compute `rank(A+3I)` independently over rational integers or a suitable finite prime. Target is `104` giving exactly **16** eigenvalue -3 vectors. Test `(4/5)Π f=(2/75)Qf` for arbitrary mean-zero test sources, where `Π=(Q-J)/30`. Demonstrate a nonzero source lost by 25 readouts.

**Gate 4 — the 120→4 native coherent frame.** Reconstruct `F e_g=q_g` without calling Jip's vertex/frame routines. Verify `FF^T=30I_4` using exact golden pair sums. Compute the exact 120×120 Gram matrix `G=F^TF`, independently check `G²=30G`, `rank(G)=4`, and `dim ker(F)=116`. Exhibit `e_g+e_{-g}` as a nonzero regular-state vector killed by F, and exhibit distinct neighboring group labels with `<e_g,e_h>=0` but `Re(conj(q_g)q_h)=φ/2`. Test whether `W=F^T/√30` is an isometric embedding of the native 4D geometry. State precisely where an extra complexification is introduced.

**Gate 5 — metric-compatible action vs native four clocks.** For several independent choices of `a,b∈2I`, show `C(q)=a q b` induces a 120-site permutation, preserves all 14,400 pairwise metric overlaps, and satisfies `FP_C=CF`. This does **not** identify C with the physical H30 four-clock succession. If an actual native four-clock source provides an independent transition map, evaluate it separately and either construct an intertwiner or exhibit a contradiction.

**Gate 6 — the Born overlap and 75 native contexts.** Enumerate the 60 antipodal rays, their 75 mutually orthogonal tetrads, and verify exact Parseval sums on all 120 carrier vertices. Check the nine carrier overlap values and five squared values without floating point. Build the 75×60 integer incidence matrix and compute its exact rank; target **42**. Independently compute the rank of the 60×10 symmetric quadratic feature matrix over Q(φ); target **10**. Check an explicit nonquadratic positive rational normalized frame function: each of 60 entries strictly between zero and one, all 75 frame sums exactly one, augmented quadratic rank 11. The original deterministic check has SHA-256 `725e8135adbd995e8014be99550d78e81d8024ca6cd7719df996b8f9ce9e15ea` (inspect this only **after** generating your own witness; a different valid witness is fine). Do not confuse 'our quadratic projection is derived' with 'all positive discrete frame functions must be quadratic'.

**Gate 7 — prove the probability hinge explicitly.** Start only with norm-one carrier vectors, the normalized left-invariant symmetric inner product and the explicitly defined rank-one orthogonal projector `E_v`. Derive `||E_v u||²=|<u,v>|²` in full. Distinguish (a) geometric squared projection; (b) a chosen rule that uses it as a measurement value; and (c) empirical frequency interpretation. Independently check the historical September and November primary documents before changing their claims.

## Existing executables (for comparison AFTER the independent rederivation)

- `verification/verify_foundation_clean.py`
- `verification/verify_typed_bridge_exact.py`
- `verification/verify_hilbert_frame_exact.py`
- `verification/verify_hilbert_contexts_exact.py`
- `corpus/audits/NATIVE_HILBERT_TYPED_BRIDGE_AUDIT_2026-11-16.md`
- `seven-books/books/04-quantum/chapters/NATIVE_HILBERT_FRAME_AND_BORN_CONTEXTS.md` (complete proof also duplicated in Books I/II and Bridge III)

**Report format for every gate:** source/commit, independent input definitions, full derivation or exact algorithm, positive observation, negative control, pass/fail and smallest reproducible counterexample if failed. Include exact counts and every unsupported assumption; do not silently correct an inherited source. Mark mathematical identity, test execution, and physical claim separately.

## Acceptance rule

A result is **not certified merely because both AI agents print PASS**. Independent arithmetic implementations must agree on the same typed object; proof steps must be written; and alleged physical consequences need their own measured input/output map. Report divergences in a separate review document without rewriting the archived manuscripts or silently patching the clean reconstruction.

## Additional mandatory source-specific audits — RTL four clocks and F11 (2026-11-16)

The field/clock check produced an explicit issue requiring Hailo's own simulator-level verification. Start with [complete Book III source-bound proof](../../seven-books/books/03-forces-fields/chapters/F5_F6_F11_NATIVE_CLOCK_AND_FIELD_BOUNDARY.md) **only after** independently reading the original sources. The source-specific verification programs are:
- `verification/verify_f5_f6_f11_field_boundary_exact.py`
- `verification/verify_hailo_four_clock_rtl_source_exact.py`

**Hailo gate 8 — the RTL generator pair.** Reconstruct the exact order-five/order-six left/right factors from `icosian-physics-general/rtl/ztick8.sv`, *not* from its commentary or `plate.py`. Then compare with historical M157 `g5,g6` in identical coordinate frames. The clean source-exact witness found only **0/120** directly matching vertices, but a single inner conjugation by the unit icosian `u=[φ-1,-1,0,φ]/2` intertwines both maps on **120/120**. Independently prove or disprove that exact mapping and check the two possible central quaternion lifts. Decide explicitly whether the source generator change was an intended frame rebase rather than a separate native clock law.

**Hailo gate 9 — independently enabled clocks versus constant output.** In the *actual* `rtl/zclock4.sv`, four `adv` bits can advance the four seed registers separately, while the six exposed pairwise `shell` outputs are hardcoded at elaboration from lockstep invariants `{1,1,2,1,1,1}`. In a clean Verilator/SystemVerilog simulation, reset all four clocks and advance **only clock 0 once** (`adv=4'b0001`). Inspect `q[0]`, `q[1]`, and `shell[0]`, compute the same current-state shell with independent `zdot` or exact quaternion coordinates. The source-level independent witness predicts **current dot pair `(2,-2)`, correct shell `5`, while reported constant shell remains `1`**. Repeat on all six pairs with independently advanced phases; the mathematical number of distinct shell classes over 900 phase combinations is **[7,7,5,5,7,7]**. Classify whether independent phase advance is supported, and either (a) document/assert synchronized advance on the actual module interface, or (b) provide an RTL repair with live relative-phase readout. Do **not** silently modify Hailo's RTL while testing; preserve the originally checked source blob.

**Hailo gate 10 — F5/F6 before F11.** Independently enumerate **1,200** triangular faces and **720** five-vertex edge links; verify chronological F5 transport returns identity in every case and index-ordered F6 returns `Re=φ/2` for triangles and `Re=-1/2` for edge links. Then inspect *primary* F11 to determine whether `curv_e` is independently defined as variable information curvature or merely the constant `Λ=2π/3` link development. The conditional test uses one edge with `rho_e=delta` and 719 edges with `rho_e=Haar`, producing exact centered information coefficients `(719/720,-1/720,...)` times `ln120`. **Do not declare the physical F11 model refuted** until the admissibility of such edge distributions and its actual evolution law are grounded in source.

These are new findings from the clean mathematical audit, **not** claims about routed silicon or physical field measurements. Submit exact code SHA, input, observed state, waveform or alternative independent arithmetic, status, and smallest counterexample; preserve old and new generators and both the proper and index transport conventions.

## ADDITIONAL PRIORITY — four-clock RTL and F11 source-field counterexamples (new November 16 audits)

**Sources and findings:** [Four-clock source/async conjoin audit](../audits/HAILO_FOUR_CLOCK_SOURCE_AND_ASYNC_CONJOIN_AUDIT_2026-11-16.md) and full [F5/F6/F11 chapter](../../seven-books/books/03-forces-fields/chapters/F5_F6_F11_NATIVE_TRANSPORT_FIELD_BOUNDARY.md).

**Clock Gate C1 — independent generators, not a copied source label.** Reconstruct `rtl/ztick8.sv` directly as an 8×8 rational integer map, factor it into exact `a q b`, and explicitly compare to the earlier M157 mathematical generator pair. The literal maps mismatch on 120/120 original labels but are related by common quaternion inner conjugation `h`; independently find `h` and `-h` and verify every state. Test whether an alternate handedness/normalization changes the answer.

**Clock Gate C2 — independent phases.** Do not simply re-run the 30-tick lockstep orbit. Drive the four `adv[3:0]` independently in an RTL simulation. Compare `shell[0:5]` with recomputed `zdot` from the actual four state words. We predict all twelve directed one-clock-advance pair comparisons expose nonconstant overlap while RTL's `CONJ` outputs remain fixed. Preserve the smallest actual mismatching phase pair, output code and golden dot pair.

**Clock Gate C3 — 180-value relative phase construction.** Independently prove `dot(T^a x,T^b y)=dot(x,T^(b-a)y)`, build six 30-entry exact shell lookup strings and check against all 5,400 phase-pair combinations. Derive a self-consistent dynamic `shell` implementation and compare area/timing against an explicit lockstep-only validity bit. Do **not** silently modify RTL; return a patch proposal for review.

**Field Gate C4 — all faces, proper vs indexed product.** Independently enumerate 1,200 triangles and 720 pentagonal edge links. Require `q_(n-1)...q_0=I`, `Re(q_0...q_(n-1))=φ/2` on triangles, `=-1/2` on pentagonal links. Adversarially reverse path order, rotate the choice of first vertex and change orientation; report exactly which claims remain invariant under which operations.

**Field Gate C5 — variable F11 definition.** The F6 pentagonal trace-derived principal SO(3) development is uniform `2π/3`. The archived F11 uses `(curv_e-Λ)=G_nat rho_hat_e`. Independently produce a nonuniform centered edge entropy field `rho_hat` and determine whether a **separately defined dynamical `curv_e`** exists in the historical source, or whether the equation is a restricting/defining relation. Do not call the uniform F6 angle a variable source field without an additional explicitly tested map.

**Independent executed references (for checking after your rederivations):**
- [CI 43869282841](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43869282841): original exact 1,200/720 F5/F6 calculation and conditional F11 negative control.
- [CI 43869548947](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43869548947): 120-state source-RTL factorization, common inner conjugation, 5,400 asymmetric clock pair states.
- [CI 43869836091](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43869836091): exact six 30-entry relative-phase LUTs matching all 5,400 asynchronous states.

Any failure of these gates must include actual failing numerical/source input, not only an assessment that the user's physics model violates an external convention. Any success remains confined to the explicitly defined typed mathematical object and revision.

**Clock Gate C3a — double-spinor exact compression (new).** After independently deriving the 30-entry phase-difference conjoin, exploit `T^{15}=-I` to test the stronger relation `L_ab[d+15]=-L_ab[d]`. Derive six 15-entry tables plus a phase-half sign and check all 5,400 pairwise states without tolerances. Distinguish values of signed golden dot from the finite 4-bit shell codes, which may intentionally separate antipodal values. [Original 90-entry execution 43870281004](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43870281004). Hardware memory/resource estimates remain open until independent RTL synthesis.

## Priority spectral-proof mop: independent F2/F3/F15 reconstruction

**Primary source:** `corpus/historical_transcriptions/C-PrimeFramework_FieldEquationsV_3.docx.md`, F2, F3 and F15 (derived sidecar, original primary DOCX controls source wording). **Complete new mathematical chapter:** `seven-books/books/03-forces-fields/chapters/F2_F3_F15_NATIVE_GRAPH_SPECTRUM.md`.

**Gate S1 — F2 support.** Prove that the random-unitary channel `E_q(X)=Σ_g q(g)L_g X L_g†` is completely positive, TP and unital for any normalized nonnegative `q`, but the fixed algebra equals the commutant of the **support-generated** subgroup. Test `q(delta_identity)` and a noncentral rank-one projection as a concrete counterexample to an unconditional full-group commutant claim. State the support-generation hypothesis needed to recover the printed F2 statement.

**Gate S2 — exact F3 walk and strictness.** Independently rebuild `A` as the 120×120 nearest-neighbor adjacency of the actual icosians, `P=A/12`. Show 12-regularity, symmetry, uniform Haar fixed state, `D(Pp||Haar)≤D(p||Haar)`, and the exact point-mass one-step decrease `ln12`. Show that Haar itself has **equality**; unqualified strictness is false.

**Gate S3 — full exact nine-mode F3 gap.** Rebuild and evaluate the exact degree-nine polynomial `p(X)=X(X+2)(X−12)(X²−9)(X²−4X−16)(X²−6X−36)`. Require `p(A)e_v=0` for ALL 120 integer basis vectors. Independently construct a length-nine Krylov sequence, prove rank nine modulo a suitable prime (e.g. 101), and compute nine exact traces `tr(A^k)` for `k=0..8`. Solve the nine-root Vandermonde system rather than copying multiplicities. Targets after derivation: `12^1,(6φ)^4,(6ψ)^4,(4φ)^9,(4ψ)^9,3^16,(-3)^16,0^25,(-2)^36`, with `ψ=1−φ`; thus `|λ_2(P)|=φ/2` and `gap=1/(2φ²)`.

**Gate S4 — 25 *explicit* null modes.** Construct the 3×3 quaternion adjoint `R_q` exactly from `q i q^-1,q j q^-1,q k q^-1`. Let it act on five symmetric traceless 3×3 tensors; build all 25 matrix-coefficient functions `f_ab(q)=[ρ_5(q)]_ab`. Check `Σ_(r∈N(1))ρ_5(r)=0_5` in `Q(φ)`, check `A f_ab=0` for all 25 functions and all 120 seats, and prove coefficient rank 25 mod 101 using the root `φ=23 mod101`. Independently prove `rank(A)=95` mod101, bounding its rational nullity above by25. Together they prove `ker(A)` exactly equals this constructed 25-dimensional five-plet space. Do not equate “zero eigenvalue” automatically to an observed physical mass of zero.

**Gate S5 — F11 dependency.** The identity `gap=1/(2φ²)` is now a verified graph theorem. Check the remaining definition `κ=(π/3)²` and the resulting exact number `G_nat=κ/gap=2φ²π²/9` separately from the still-unproved dynamical source→curvature imprint `curv_e−Λ=G_nat rho_hat_e`. A dimensionless algebraic coefficient and a physically validated field equation must not share a PASS grade.

**Executed references to consult AFTER independent reconstruction:**
- [F2/F3/F15 full 25-mode certificate, CI 43871220625](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43871220625)
- [Full nine-eigenvalue polynomial/trace proof, CI 43871617888](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43871617888)

For any counterexample, report the exact input distribution or vertex, the tested source statement, the smallest failure, and whether it invalidates an algebraic fact, a universal quantifier, a proof attribution, or a proposed physical interpretation.

## NEW ADVERSARIAL GATES: unresolved F3/F11 source dynamics and genuine edge curvature

**Relevant complete proof chapters:**
- [F3/F11 source-domain, angle-capacity and variable-link existence](../../seven-books/books/03-forces-fields/chapters/F3_F11_VARIABLE_CURVATURE_SOURCE_DOMAIN_THEOREMS.md)
- [Causal phase lag, local injection, global edge connection and nonabelian tetrahedral Bianchi](../../seven-books/books/03-forces-fields/chapters/CAUSAL_PHASE_LAG_EDGE_CONNECTION_AND_BIANCHI.md)

**Gate D1 — original source version identification.** Explicitly distinguish `CurrentSpatialDocumentsV_0` (F3 = Dirac-square, F11 = frustration structure) from `CurrentNewTheoryV_9` (F3 = entropy/walk, F11 = information-density/curvature coupling). Both exist in `prime-framework-physics` and are not equivalent formulas. Independent proof must identify which version is actually being tested.

**Gate D2 — F11 principal-angle source bound.** Independently derive `rho_hat∈[-3/(φ²π),3/(2φ²π)]` from `0≤curv_e≤π`, `Λ=2π/3`, `G=2φ²π²/9`. Derive the five 2I-only source bins and the 720-edge sum rule. Independently demonstrate why the delta/Haar nonuniform edge source exceeds the allowed positive range under raw KL scaling. Challenge the conditional assumption that `curv_e` must be an SO3 principal angle; if the author's physical field is a distinct scalar, mark this no-go inapplicable rather than disproving the algebra.

**Gate D3 — causal lag observability.** Rebuild the actual source `ztick8` with no imported orbit table. Recompute all 720 edge scalar overlaps after a common tick with fixed per-vertex BFS lag: prove they remain constant. Test `max(0,t-depth)` startup and exact settlement by global tick 5. Independently inject +1 phase at every one of 120 vertices and compare all incident scalar overlaps with the full oriented quaternion transporter. The test reports scalar detection counts `{12:94,11:16,10:10}`; full transporter detects `1440/1440`. Find a minimal missed scalar example, and check for orientation and sign error.

**Gate D4 — flatness despite time evolution.** Across an actual single-vertex phase injection, reconstruct 720 proper spatial pentagonal loops before and after injection; then reconstruct all 720 four-link spacetime plaquettes using pure frame time links. All must return exactly identity. Do not identify phase change or a nontrivial F6 index product with proper connection curvature. Ask what additional edge DOF can be justified from the user's native temporal carrier.

**Gate D5 — globally consistent defect, not fabricated individual loop.** Reconstruct the 120 exact vertices, 720 undirected edges, 1200 triangular faces and 600 tetrahedra **independently**. On one edge inject a rational unit rotor `R_t=(1-t²)/(1+t²)+i·2t/(1+t²)`, preserving `U_vu=U_uv^-1` on its reverse. Check that for each nonzero rational `t` exactly **five triangular faces** become nonflat and the other 1195 remain flat. Test `Re H=4/5` for `t=1/3`, outside the finite 2I trace alphabet, and prove arbitrary local vertex gauge transformations preserve every face trace. This is an *existence* proof: demand a separately justified physical choice of `t_e`.

**Gate D6 — the nonabelian tetrahedral Bianchi law.** For oriented `H_abc=U_ca U_bc U_ab` check, on all 600 tetrahedra and all tested defect states,

```
H_adb H_acd H_abc = U_ba H_bcd U_ab.
```

This is a transported **noncommutative** identity, not independent face freedom. Require a negative control where removing the conjugating path generally breaks equality. The correct edge/face F11 map must satisfy the incidence constraints; it cannot label arbitrary 720 scalars as independently realized link curvatures.

**Gate D7 — prove or reject a genuine source-to-connection dynamics.** The current clean mathematics does NOT derive `p_e(t) → R_e(t)`, a transfer/lag law or the precise F11 curvature from native geometry alone. Seek a source definition with independently testable consequences, preserve the center/spinor sign, and distinguish a definition `curv:=Λ+Gρ` from a predictive evolution equation. A physical match is a separate evidentiary threshold.

**Executed source receipts for comparison after independently deriving:** [F3/F11 admissible-domain and variable-link test, 43871788161](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43871788161), [causal lag with full transporter and spacetime no-go, 43872697478](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43872697478), [global edge connection and 600-tetra Bianchi, 43873252154](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43873252154). The stronger 120-vertex injection census is independently visible in [43872506381](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43872506381).

**Gate D8 — source-specific tick-tangent curvature, exact and versioned.** Inspect `KromeMint/icosian-physics-general/host/tg_curvature.py` at blob `953fb1181264ccf6ead076e5ad7d38a9724e702e`. It already labels its normalized commutator candidate as **NOT** the later F11 variable curvature. Independently compute `X_q=Im(q⁻¹ C(q))`, `Y_q=X_{C(q)}`, and `K=|[X,Y]|²/(4|X|²|Y|²)` for all 120 carrier states with exact `Q(φ)` arithmetic and the actual `ztick8` operator. Compare the observed three-value/multiplicity census `(3−φ)/4:30, 4/5:60, 8/9:30`, with exact mean `(583−45φ)/720`. Prove `0≤K≤1` independently by Lagrange's identity. Under the *later* F11 centered source law, `mean(curv)=Λ=2π/3>2`, so `curv=K` is impossible for any centered source over a consistently selected edge domain. Check and explicitly distinguish the 120 tick transitions from the 720 nearest-neighbor edges, and do not confuse a sectional-curvature scalar with a principal SO(3) angle. [Source-bound exact CI 43874631301](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43874631301); [complete self-contained chapter](../../seven-books/books/03-forces-fields/chapters/HAILO_TICK_TANGENT_CURVATURE_F11_TYPE_BOUNDARY.md).
