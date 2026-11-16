# Verification manifest — native Fibonacci trace-fiber holonomy and transported clock top

**Research date:** 2026-11-10. **Canonical theorem:** `corpus/audits/NATIVE_FIBONACCI_TRACE_FIBER_HOLONOMY_2026-11-10.md`, with fully standalone identical mathematics in Book I, Book II and Bridge I.

## Independent execution

Eight test programs were run successfully from the complete original source package, using Python 3 standard library only. Then the `.py` files alone were copied to a **clean directory** and all eight programs rerun. All eight stdout logs were compared **byte for byte** to the source runs and matched; five machine-readable generated CSVs were likewise compared **byte for byte** and matched. There were no floating-point tolerances.

- Original native group/pair generator: `derive_fib_word.py`.
- First trace-top oracle: `trace_top_exact.py`, SHA-256 `948a122466e6f626b3c10becefbd958a99a495c2a76aff0280cc7ace5657e675`.
- **Independent** icosian construction and trace/conjugacy/twisted-product oracle: `native_icosian_exact.py` with `trace_independent.py`, SHA-256 of the latter `5fbee94d344b5fe8c3ec87c757ae949ac6af0934e12fe0ff97f89083c159cd46`.
- Focused shadow and monodromy checks: `trace_shadow_phase.py`, `trace_holonomy.py`, `trace_group_sector.py`.
- All 480 candidate clock maps and noncommuting subgroup-transport checks: `twisted_word_transport.py`, SHA-256 `11273c93c1f343449c2517ffa413eb2feb3b068c9496ecc08d047eb295e470b6`.
- Half/full tick transported-product return checks: `twisted_half_tick.py`, SHA-256 `db6dc768f7774947dd8d132bb316c325c6b3474a913f2081b0709a7ebaf370bd`.
- Tables/export control: `make_tables.py`.

## Concrete exact results checked in both implementations

1. 120 exact icosian vertices and 14,400 ordered Fibonacci-word states.
2. 261 distinct doubled-golden scalar trace states and their polynomial update \(\tau(A,B,C)=(B,C,BC-A)\).
3. Exact invariant \(\mathcal J=A^2+B^2+C^2-ABC=2+2\operatorname{Re}([x,y])\) on all 14,400 pairs.
4. 25 trace cycles and the full 261-state polynomial permutation.
5. 296 simultaneous conjugacy orbits via direct enumeration, independently corroborated by centralizer/Burnside counting; 226 single-class trace fibers and 35 double-class trace fibers.
6. Complete trace-fiber return permutations, cover factors \(1,2,3,4,5\), reconstructing all 784 original ordered pair-word circuits and their established full period census.
7. Galois action on all 261 trace states: 49 fixed points; 25 trace loops divided into nine pointwise-fixed, six half-shift and five exchanged pairs.
8. All 480 restricted order5/order6 two-sided carrier maps fail to intertwine the ordinary Fibonacci word product; their transported products pass the defining identity. They induce exactly 98 distinct transported product identities.
9. Every candidate has 30 distinct identity images \(e_t=a^tb^t\), with exact \(e_{15}=-1,e_{30}=1\), and therefore the transported half-tick product is \(u\star_{15}v=-uv\).

**Explicit negative controls:** naive ordinary product fails; the 35 double-class trace fibers block simple inversion; Galois does not act as a within-original-vertex permutation; the antipodal half-tick gives the opposite multiplication sign from naive negated-factor multiplication. The finite 261/25/98 enumerations do not, by themselves, establish a physical holonomy or a compute-resource advantage.

## Bytes and archive

- Canonical proof manuscript SHA-256: `d8f82ce6733ee1db044ff44a6d88a72100269c87056406cb880943818be46f33`.
- `trace_states_261.csv` SHA-256: `6acdb5e72bfcf402bfbe1bd988b0a8ae080911884c33e05f0de2f471050f9049`.
- `trace_cycles_25.csv` SHA-256: `cc5f05eff932a0d6222dedbc0b37b258988f884f7afdb53a9de02366ef0a8499`.
- `twist_identities_98.csv` SHA-256: `ddff88d5cea28a6ff320fd2c032eb6c683331bdafaf07e5490d16994e53fa156`.
- Complete research ZIP: `native_fibonacci_trace_holonomy_2026-11-10.zip`; SHA-256 `6498404ba5f87c1db47878ea0c0e3c5649af3588b650c4e224b54cf7a0a3a378`. ZIP integrity test passed; 29 source/report/data/log payload hashes in `SHA256SUMS.txt` all checked.
- Generated vertex indexing is **sorted doubled-golden quaternion order**, not the Hailo hardware 1–120 indexing.

## Publication boundaries

No historical source documents, field equations, 600-cell clock definitions, physical-model input data, or RTL were modified. The new proof and its status register stand alone. These are mathematical findings for the explicit Fibonacci-word and two-sided test operators; they do not prove the user's four-clock/1080-tick native orientation architecture or a physical force/charge law.
