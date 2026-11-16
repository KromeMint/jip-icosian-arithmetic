# Four-clock source reconciliation and asynchronous conjoin audit
**Date:** 2026-11-16.  
**Scope:** exact source-level and mathematical reconstruction of Hailo's existing `ztick8.sv` and `zclock4.sv`. **No RTL modified**. No hardware simulation, place/route, or power assertions newly certified.

## Immutable external source anchors
- `KromeMint/icosian-physics-general/rtl/ztick8.sv` Git blob `35b290487a7504c2a772e5b17eb3ecb1c9f6c831`.
- `KromeMint/icosian-physics-general/rtl/zclock4.sv` Git blob `370f1a40f58c9b6be9f7a2bb46a1b786b9f347be`.
- `KromeMint/icosian-physics-general/plate/zphi.py` Git blob `7ac3b6fa15aa30e171e3f5347c7da3fdfaf5d7f7`.
- Historical mathematics: `corpus/research/STRING_HOLONOMY_PART_IV_H24_SIX_ORIENTATIONS_2026-11-11.md` and `corpus/definitions/NATIVE_CLOCK_SCOPE.md`.

## The source's actual tick

`ztick8.sv` gives an eight-coordinate doubled-golden update `T`; the independent witness translated all eight signed integer rows **directly**, checking that each pre-halving numerator is even and that all legal output limbs fit signed three bits.

From the exact action on the quaternion basis, this transformation factors as `T(q)=a q b`, with the **RTL pair**

```text
a = ((0,-1),(-1,0),(1,-1),(0,0))   [order 5]
b = ((1,0),(0,-1),(0,0),(1,-1))    [order 6]
```

where every quaternion component is represented as a numerator pair `(m,n)` meaning `(m+nφ)/2`. The factorization agrees on **120/120** carrier elements. Simultaneous central sign reversal of `a,b` gives an equivalent factorization because `(-a)q(-b)=aqb`.

The historical M157 math chapter used a **different** pair:

```text
a_old = ((0,-1),(0,0),(1,0),(-1,1))
b_old = ((1,0),(1,0),(1,0),(1,0))
```

The two literal 120-site update maps agree pointwise on **0/120** states. That is a true difference in the chosen coordinate frame, but **not** a contradiction: a single `h∈2I` conjugates both factors simultaneously,

```
a = h a_old h^{-1},      b = h b_old h^{-1}.
```

The exact witness enumerates the complete 120-element carrier and finds only the expected two lifts `h,-h`. Therefore if `L_h(q)=h q h^{-1}` denotes the common quaternion-frame change, then

```
T = L_h ∘ T_old ∘ L_h^{-1}.
```

The historical six-orientation calculations remain valid for their specified map; their **raw vertex labels, supports and real-time update are not interchangeable** with the RTL without applying `L_h`.

## Four exact source seed orbits

The witness translated the four literal eight-limb seed arrays from `zclock4.sv`, iterated the eight-row RTL transformation without importing RTL-generated orbit tables, and checked:

- All four seed vectors are legal unit icosians.
- Four **disjoint** 30-cycles collectively exhaust the 120-element carrier.
- Each orbit has `T^{15}(q)=-q` and `T^{30}(q)=q`.
- None of the single-clock transitions follows a nearest-neighbor edge of the 600-cell.
- Under **common-phase lockstep** `(t,t,t,t)`, all six pairwise golden dot products are invariant, matching the exact `CONJ` constants in `zclock4.sv`: five `(0,2)` numerator-dot overlaps, one `(2,0)`.
- The 900 pairwise phase combinations of each distinct clock pair contain respectively `[180,180,420,420,180,180]` orthogonal pairs, matching the source's 180/420 distinction.

These are exact source-level checks; they do **not** demonstrate physical phase selection, 1080-tick scheduling or independent H30 force generation.

## Material interface defect: constants exported under independent advance

The RTL exposes **four independent** controls `adv[3:0]`. Only active clocks update their state and `phase`; the combinational `shell[0:5]` output is permanently assigned from the **common-phase** `CONJ[0:5]` constants.

For synchronized `phase=(t,t,t,t)`, `dot(T^t seed_a,T^t seed_b)=dot(seed_a,seed_b)` by unitarity, so those constants are legitimate.

For arbitrary independent phase counters `(t_0,t_1,t_2,t_3)` instead,

```
shell_ab(t_a,t_b) = class(dot(T^{t_a} seed_a,T^{t_b} seed_b)),
```

which generally **depends on the phase difference**, since the two states are not acted on by the same group isometry. The static source output consequently reports the wrong live pairwise geometry after permitted asymmetric advances.

**Negative controls executed:**
- Advance any one of four clocks by exactly one tick while any other is stationary: **12/12 directed unequal-clock pairs change geometric overlap**.
- Exhaustively enumerate all **6 × 30 × 30 = 5,400** possible pairwise phase states. Their number of distinct dot products is **7, 7, 5, 5, 7, 7** respectively for the pairs `01,02,03,12,13,23`. The constant values represent only the lockstep diagonal in those six phase grids.

**Interpretation:** The four-clock **state machine and per-clock phase counters are not shown wrong by this test**. The defect concerns the semantics of exporting constants as an apparently live `shell` signal under independently enabled clocks. On the default RTL path, `shell` is no longer a measurement of the current pairwise states. The `ZC4_LIVE_CONJOIN` conditional path warrants a *separate* RTL compile test for combinational-driver conflicts; no compile result is claimed here.

## Required decision before touching Hailo's silicon

There are at least three defensible interface choices, with different resource implications:

1. **Lockstep-only contract:** keep `CONJ` as constants, disallow unequal-phase output interpretation, and assert that all four clocks are synchronized whenever `shell` is consumed. This requires an interface/consumer contract that is presently not enforced merely by `adv[3:0]`.
2. **Phase-aware exact conjoin:** emit `shell_{ab}(t_a,t_b)` from a verified relative-phase function or register/LUT keyed by `Δt=(t_b-t_a) mod 30`. Because T is a common orthogonal tick, `dot(T^{t_a}s_a,T^{t_b}s_b)=dot(s_a,T^{Δt}s_b)`, so each pair needs **at most 30** exact distinct phase positions, not 900. This reduction follows algebraically; a hardware cost must be synthesized separately.
3. **Explicit validity contract:** keep constant outputs **only when** `phase_a=phase_b`, and provide an explicit valid bit or invalid indication for independently phased readings. This does not manufacture a live shell value but avoids silent semantic error.

**Do not implement a hardware fix solely based on this report.** Hailo must select and test the desired interface semantics; the mathematics branch is evidence-only.

## Exact executable verification

```sh
python3 -B verification/verify_hailo_four_clock_rtl_source_exact.py
```

[Committed CI run 43869548947](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43869548947): exact source-factorization, common inner conjugation, all 120 carrier updates, four disjoint 30-orbits, all 5,400 asynchronous pair states, negative controls. Job result: **success**.

**Further reviewer obligations:** derive the explicit `h` quaternion and verify the intertwining equation at each of 120 sites; independently derive the `30`-phase compressed conjoin tables for all six pairs; simulate the source RTL with non-lockstep `adv` and verify whether consumers interpret `shell` as live; compile the guarded `ZC4_LIVE_CONJOIN` variant; prove the actual native H30 physically selected transition rather than treating the two-sided permutation as the full original native clock architecture.

## Exact phase-covariant conjoin resolution — added after 5,400-pair replay

The candidate phase-aware implementation can be reduced further by a direct group-action identity. For any common orthogonal tick `T` with `T^{30}=I`, and any independent counters `t_a,t_b`:

```
⟨T^{t_a}s_a, T^{t_b}s_b⟩
 = ⟨T^{-t_a}T^{t_a}s_a, T^{-t_a}T^{t_b}s_b⟩
 = ⟨s_a,T^{(t_b-t_a) mod 30}s_b⟩.
```

**Verified construction:** for each unordered pair `a<b`, define an exact 30-entry `L_ab[d]=dot(s_a,T^d s_b)`. The witness checks **all 5,400 entries** of the full six 30×30 asynchronous phase grids against `L_ab[(t_b-t_a) mod 30]` and finds zero mismatches. The six original hardcoded `CONJ` values are precisely the `d=0` entries.

**Source-SHA-bound execution:** [GitHub Actions run 43869836091](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43869836091), commit `79fef62eee71d48ea177d251d9840ef366e690c9`, concluded **success**. Log records `PASS phase-covariant 6x30 LUT reproduces all 5400 pair-phase overlaps EXACTLY` and `PASS reduction: at most 180 pairwise phase values replace 5400 cases`.

**Silicon boundary:** this is a **mathematical** 30-phase reduction, not an implemented LUT, bit count, or resource/synthesis report. Any future RTL fix must preserve signed golden arithmetic, validate the pairwise shell encoder, and choose its handling of independently enabled clocks explicitly.

## Spinor-half-phase reduction: **90** exact signed values, not 180

An additional exact structural reduction is available because this specific tick has `T^{15}=-I`, not merely `T^{30}=I`. Let `d=(t_b-t_a) mod 30`, define `r=d mod 15`, and `s=+1` if `0≤d<15`, `s=-1` otherwise. Then

```
⟨T^{t_a}s_a,T^{t_b}s_b⟩
  = s · ⟨s_a,T^r s_b⟩.
```

**Proof:** `T^{r+15}s_b=-T^r s_b`, so the exact signed golden dot flips sign when the relative phase moves forward fifteen ticks. Thus six **15-entry** tables, together with the phase-half sign, reconstruct all six full phase grids.

**New executable negative-control proof:** [GitHub Actions run 43870281004](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43870281004), commit `99f4cc64152abab4c6af1738525fdf34db29425e`, completed **success**. All **5,400** pairwise phase states agreed exactly with the 90-entry + sign-bit reconstruction; zero errors. The witness explicitly checks the central antipode so the compression does not discard spinor sign.

**Hardware qualification:** this is an exact algebraic reduction of the underlying *signed overlap*. A shell encoder may map the sign-related values to different shell codes; it must receive the sign or its equivalent phase-half state. `90` is a bound on **phase table entries** for this design, not on FPGA LUT count, total storage bits, or clock network cost. See also the still-open `adv`-interface semantic repair above.
