# Native F5/F6 transport, F11 field compatibility, and the exact four-clock source interface

**New exact-audit chapter — 2026-11-16.** This document keeps the native theory's named objects and their types. It does not replace the original FieldEquationsV3 primary source. No mass-energy identification, Standard Model coupling, fitted measurement, or unverified clock-selection premise enters.

## Primary sources, immutable evidence

1. `corpus/historical_transcriptions/C-PrimeFramework_FieldEquationsV_3.docx.md` (sidecar Git blob `a7817e76bc35f5cd30dcef4e7f44f0a4257bc9c7`): F5 (Clifford/transport), F6 (proper versus index-ordered development), F11 (`curv_e`, `G_nat`, centered edge information `rho_hat_e`). This sidecar itself says the DOCX is authoritative.
2. `corpus/definitions/NATIVE_CLOCK_SCOPE.md` (blob `adb834776ea8c94710286618d4413bfde8e832ca`): the author's six-orientation/ternary-axis/four-clock structure must be distinguished from an arbitrary two-sided group permutation.
3. `KromeMint/icosian-physics-general/rtl/ztick8.sv` (blob `35b290487a7504c2a772e5b17eb3ecb1c9f6c831`), `rtl/zclock4.sv` (blob `370f1a40f58c9b6be9f7a2bb46a1b786b9f347be`), `rtl/zdot.sv` (blob `380070fbb8b0225ad8f9ed89f1104150183d5244`): actual integer tick, four seed registers/independent advance enables, and nine-shell encoding.
4. Historical M157 generator description in `corpus/research/STRING_HOLONOMY_PART_IV_H24_SIX_ORIENTATIONS_2026-11-11.md` (blob `e434026853775b716a11644940df42faea1e7e8f`).

The tests are `verification/verify_f5_f6_f11_field_boundary_exact.py` and `verification/verify_hailo_four_clock_rtl_source_exact.py`. Both ran with assertion-enabled Python 3.12.16 as required clean-branch jobs in [GitHub Actions run 43869698328](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43869698328), with successful process exit. This is **source-level rederivation**, not a Verilator waveform, route, or silicon power measurement.

## I. F5 proper transport is flat, and F6's indexed development is distinct

Let `V=2I` be the exact 120 unit golden quaternions. For any oriented pair of seats `v→w`, F5 defines the **full** unit quaternion transport

```
Q(v,w)=w conj(v).
```

The inverse is `Q(w,v)=Q(v,w)^-1`. For any closed oriented path `v0→v1→...→v_(m-1)→v0`, form the chronological, left-acting transport (rightmost factor acts first):

```
Hproper=Q(v_(m-1),v0) ... Q(v1,v2) Q(v0,v1).
```

**Proof:** substitute `Q(v,w)=w v^-1`; adjacent `v_i^-1 v_i` factors telescope, so `Hproper=v0 v0^-1=1` for every closed loop. This is a globally pure-frame connection. It cannot by itself create a nontrivial proper loop holonomy by changing the starting vertex.

F6 studies a **different** precisely ordered product,

```
Dindex=Q(v0,v1) Q(v1,v2) ... Q(v_(m-1),v0).
```

Quaternion factors do not commute, so `Hproper=1` does not require `Dindex=1`. For a triangle the two orders differ by the explicitly computed group commutator structure; this does not turn `Dindex` into a gauge-invariant physical curvature without an independently typed development definition.

**Complete exact finite result:** the rebuilt verifier constructs every one of the **1,200 unoriented triangular faces** (ordered by increasing canonical node label) and every one of the **720 pentagonal edge links**, with an unambiguous cyclic walk chosen by their graph adjacency. It checks the proper and forward products separately, using exact integer-golden quaternion arithmetic.

| Loop geometry | Count | Proper F5 return | F6 forward scalar `Re(Dindex)` |
| --- | ---: | --- | --- |
| Native triangle | 1,200 | `1` every time | `φ/2` every time |
| Five-vertex link of 600-cell edge | 720 | `1` every time | `-1/2` every time |

Their canonical nonnegative SO(3) rotation magnitudes are `2π/5` and `2π/3`, respectively. The latter does **not** carry an automatically selected sign, circulation direction, physical time scale or source-response law.

## II. F11 cannot be promoted from uniform development to variable dynamics for free

The historical FieldEquationsV3 displays

```
curv_e - Λ = G_nat * rho_hat_e,
Λ = 2π/3,
G_nat = 2 φ² π² / 9  != 0,
rho_hat_e = S(rho_e || Haar) - <S>.
```

It grades the F11 relation as a **definition/rearrangement**, not an independently established field-response prediction. The later notation lineage refines the `G_nat` coefficient through the R40 persistence identity while leaving a separate **imprint assumption**. Neither grade supplies an independently derived local map from `rho_e` to an *edge-varying* `curv_e`. We retain this exact historical boundary.

**Conditional no-go theorem (not a model-wide inconsistency):** suppose an attempted F11 implementation identifies **the entire** `curv_e` field with nothing more than the F6 uniform five-link development, `curv_e=Λ` for all 720 edges. Then

```
0 = curv_e-Λ = G_nat * rho_hat_e.
```

Since `G_nat !=0`, this entails `rho_hat_e=0` for every edge. Therefore **any nonuniform, nonzero centered source field requires an additional curvature-response variable or update law**; the known uniform F6 constant alone cannot carry it.

**Explicit sourced negative control:** place a classical 120-state delta distribution on edge `e0` and the uniform Haar distribution on the other 719 edges. With ordinary relative entropy, `S(delta || Haar)=ln120` and `S(Haar || Haar)=0`. The mean-centered 720-edge information source has exact coefficients

```
rho_hat_(e0) = (719/720) ln120,
rho_hat_(other edges) = -(1/720) ln120.
```

All 720 terms are nonzero and sum to zero. Thus the constant-curvature identification would fail on all of them if these locally specified distributions are admissible field inputs. **This test does not assert that the historical physical model admits arbitrary independent edge distributions**; admissibility, coupling and lag must be derived rather than presumed.

Conversely, `curv_e := Λ+G_nat rho_hat_e` always makes the displayed equation true by definition. That identity **does not predict a source response** without a separately specified evolution/transport for `curv_e`, its initial conditions, and an observable comparison. This is a precise missing proof step, not a negation of the native F6 geometry.

## III. Exact identification of Hailo's RTL tick from its eight signed integer equations

The actual `ztick8.sv` output is `o=(Mhalf v)/2`, with all row sums even on the 120 legal vertices and signed 3-bit outputs. Independent reconstruction using only the source's eight literal row equations verifies the resulting map agrees with

```
C_RTL(q)=a_RTL q b_RTL,
a_RTL = [-φ,-1,φ-1,0]/2,
b_RTL = [1,-φ,0,φ-1]/2
```

where bracket entries are ordered quaternion coordinates `(w,x,y,z)` and every entry is an exact `Z[φ]` expression. Their orders are **5** and **6**. The full 120-vertex comparison is **120/120 equal**, with even-shift/3-bit correctness controls.

The older M157/Part IV source instead names

```
a_old=[-φ,0,1,φ-1]/2,
b_old=[1,1,1,1]/2.
```

On unchanged vertex coordinates this *other valid* two-sided map matches the compiled RTL on **0/120** inputs.

### The apparent mismatch has an exact frame-conjugacy resolution

Let

```
u=[φ-1,-1,0,φ]/2,   ord(u)=5,
Φ_u(q)=u q u^-1.
```

Exact calculation verifies

```
u a_old u^-1 = a_RTL,       u b_old u^-1=b_RTL.
```

Consequently for **every** `q∈2I`,

```
Φ_u(C_old(q)) = C_RTL(Φ_u(q)).
```

The only 2I conjugators satisfying both factor identities are `u` and `-u`, which induce the same inner automorphism. A coherent frame re-labeling therefore **does** reconcile the two maps, but simply using the same integer seat number on both sides does not.

This is an **isomorphism/intertwiner of the two exact finite transition laws**, not proof that either law supplies the unique physically selected h30/lag/ternary-axis interpretation. The historical Part IV family conjugates the left factor while keeping a right service factor fixed; that is not automatically the same operation as simultaneously conjugating both factors to change observer frame.

## IV. The genuine four-orbit RTL partition and a conditional shell-output defect

`zclock4.sv` stores **four specific seed states** with independent `adv[3:0]` enables. Applying the exact `ztick8` map to each produces four *disjoint* 30-vertex loops covering all 120 vertices, with `C^15(q)=-q` and `C^30(q)=q`. It is one shared tick operator with four separate orbit states, **not** four algebraically unrelated transition operators.

For all six pairs of loops, their equal-phase dot products remain fixed. In source order `(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)`, the doubled integer-golden dot products are

```
(0,2), (0,2), (2,0), (0,2), (0,2), (0,2)
```

and the exact 30×30 cross-loop orthogonal-pair counts are

```
180, 180, 420, 420, 180, 180.
```

The special 420-count pairs are `(0,3)` and `(1,2)`, as indicated in the RTL commentary.

**But the source has an independently clock-enableable interface:** it declares `adv[3:0]` and advances the state of each clock only if its own enable is true, while the exposed six `shell` outputs are permanently assigned `CONJ='{1,1,2,1,1,1}` at elaboration. The constant optimization is mathematically valid **only on a phase-locked subdomain**.

Exact counterexample: begin all four clocks at reset and apply `adv[0]=1`, `adv[1]=adv[2]=adv[3]=0`. For clock pair `(0,1)` the true doubled dot value becomes

```
dot(C(seed0),seed1)=(2,-2),    shell=5   [according to zdot.sv].
```

But the shipped constant output is still `shell[0]=1`, corresponding to `(0,2)`. This **cannot be the live pairwise shell** for that legal independent-enable input.

A complete sweep of all independently chosen 30×30 phase pairs finds distinct shell-class counts

```
7, 7, 5, 5, 7, 7
```

for the six clock pairs. The existing fixed six shells are correct **when all four clocks remain at identical phase**, and need no multiplier for that use case. For any legitimate asynchronous advance API, the design must either **constrain or assert lockstep** as an input contract, or compute dynamic pair-shell outputs whenever relative phases differ.

**This is an actual source-interface discrepancy in the Hailo RTL representation, not a defect of finite 2I quaternion algebra, and no silicon file was changed in this audit.** A real RTL simulation with unequal `adv` must be run independently before claiming operational hardware behavior; our calculation is exact reconstruction of the committed RTL equations.

## V. Explicit remaining proof chain for a force↔quantum bridge

The following mapping is required before one may compose the verified mathematical parts into a physical field or measurement model:

```
source-typed per-edge rho_e(t)
  -> named physical F3/temporal carrier evolution and lag
  -> separately derived per-edge curv_e(t) or observable
  -> local connection/phase readout
  -> explicitly defined representation operator on native Hilbert states
  -> squared geometric projection readout
  -> independently tested observed probability and force response.
```

Every arrow must specify its domain, range, inverse/adjoint or quotient when used, exact update, units, and lost information. The 2I carrier group closure, H24 projector, 4D coherent Hilbert frame, 23 free interface generators, and 75 tetrad contexts do **not** fill any missing arrow automatically.

### Independent Hailo mop gates

1. Independently recompute all 1,200 triangle and 720 link F5 proper returns and forward F6 products from separately regenerated vertices. Preserve distinct factor order.
2. Derive the F11 `curv_e` update from the primary field source; if a nonconstant `rho_hat_e` is asserted to couple, test the supplied law against a nonuniform edge state rather than rearranging the field equation.
3. Starting from literal 8×8 RTL `ztick8` matrix (not `plate.py`), find its two-sided quaternion factors and compare all 120 vertices. Confirm whether the common conjugator `u` is the intended frame change between the historical and emitted source conventions.
4. Simulate `zclock4.sv` after reset with `adv=4'b0001` for one tick. Compare `shell[0]` with an independent live `zdot` calculation on the two state arrays; the mathematical counterexample predicts **constant shell=1 versus actual shell=5**.
5. Decide whether independent advance is an intended supported mode or merely an unused test port. If supported, resolve the output semantics in the owning RTL repository; if not, enforce and document the lockstep contract and reject divergent advance inputs.
6. Never mark this document as a measured physics or silicon result based only on the exact host reference. Preserve source SHAs and return the smallest explicit counterexample.

**Certification boundary:** group/graph/F5/F6 arithmetic and the coherent frame transform are exact and CI-witnessed. The physical F11 imprint/coupling dynamics and relative-phase RTL output semantics are *not* fully validated by those facts.
