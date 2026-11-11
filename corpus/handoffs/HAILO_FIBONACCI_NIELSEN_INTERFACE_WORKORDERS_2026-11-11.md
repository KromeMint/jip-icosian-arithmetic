# Hailo read-in — 23-generator Fibonacci String Holonomy and exact native tests

**Scope:** Hailo's actual 120-site clock/silicon and 720-edge information model are NOT redefined. This is a mathematical integration read-in, with exact new tests and an explicit not-yet-built boundary. References to actual clock equations require their own source from Hailo's repository.

## Mathematical objects available now

- Interface graph topology (specified abstract two-600-cell gluing): `F23`, with explicit core-site loops and integer dual cocycles.
- `2I` group-valued flat transport on those loops, 23 independently chosen labels and global gauge conjugation.
- Fibonacci Nielsen operator `N(x,y)=(y,yx)`, inverse `(u,v)=(u^-1 v,u)`; its provenance is a **free-group change of generators**; actual hardware clock action remains to be compared.
- Native doubled-golden trace `T(A,B,C)=(B,C,BC−A)`, invariant `A²+B²+C²−ABC=2+tr([x,y])`; exact without division, but 35 of 261 trace fibers collapse two distinct group-conjugacy orbits.
- Relative central-lift signs: `(r,s)→(s,r+s mod2)` on the two active interface loops; other 21 unaffected; these are *relative spinor choices*, not physical charge.
- **Time recurrence boundaries:** pair-state permutation order 8,400, universal annihilator degree 252; trace top order 420, universal annihilator degree 54. They are finite-state mathematical identities, not a 54-register physical compression.
- Ordered injection comparative register: `d_n^L=h_(n+2)(h_(n+1)h_n)^-1`; exact reconstructibility needs initial anchors and each `d_n^L`.

## Proposed test gates (mathematical first, RTL later)

1. **WO-01: Real clock action on the interface fundamental group.** Export full original/shadow 216-site vertex mapping and all four actual clock edge permutations in exact coordinates; express each generator loop image as an ordered word in the 23 interface generators. Check actual image is a well-defined loop and whether induced endomorphism is invertible. Do not infer it from a 30-cycle length alone.
2. **WO-02: Adversarial order gate.** Test source `x=i,y=j`; compare `S∘N` and `N∘S` in the lifted model and verify they differ; separately check `σ(yx)=σ(y)σ(x)` for all 14,400 pair inputs. Use distinct names `sigma_golden` and `S_interface_swap`.
3. **WO-03: Trace sufficiency negative gate.** Use `explicit_trace_ambiguity.json`: two inequivalent conjugacy orbits have exactly the same `(A,B,C)`. Require any trace-only pipeline to report “ambiguous lift” rather than reconstructing a unique quaternion pair.
4. **WO-04: Ordered injection and scale.** Store left residual *side* and position alongside the complete icosian group state. Gate the Q8 example where `j² clean_n4` is WRONG. Test a changing local gauge frame and verify loop returns by basepoint conjugation only.
5. **WO-05: Compare exact recurrence kernels, not slogans.** The 54- and 252-order minimal universal annihilators are exact integer coefficients. For each proposed hardware use, benchmark the actual shorter per-sector/per-orbit recurrence against direct word progression and trace polynomial update. Report FF/LUT/CARRY/DSP/BRAM, timing and energy after routing. No claim that these universal polynomials are cheap.
6. **WO-06: Edge physics connection, not an imported identification.** Hailo's `rho_hat_e` lives on *edges*. Provide a typed edge-to-loop/coset/24-cell readout map and check it preserves exact transport under injection and clock evolution. Vacuum zero does not determine the defect-bearing edge state.

## Exact tests delivered

`verify_nielsen_icosian.py` (native 2I + all 14,400 cases + Burnside + Fricke + sign + injection), `verify_interface_flatness_independent.py` (independent quaternion generator + 2,400 flat triangles and 23 interface gauge returns), and `verify_universal_string_annihilators.py` (independent cyclotomic integer-polynomial generator). `RUN_ALL.sh` executes all three with reproducible logs. Research sources, data and hashes are in the same download.

**Publication policy:** This research belongs in the mathematics corpus and read-in; do not modify the actual clock RTL, historical definitions or current physics claims based on the present evidence alone.