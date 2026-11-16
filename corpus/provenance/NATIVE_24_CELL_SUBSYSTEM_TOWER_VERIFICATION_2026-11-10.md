# Verification manifest — 24-cell subsystem tower, 49-support and 16 core-gate incidence

**Research date:** 2026-11-10. **Full mathematical chapter:** `corpus/research/NATIVE_24_CELL_SUBSYSTEM_TOWER_2026-11-10.md`. Complete standalone copies in Book I, Book II and Bridge I.

## Source and reproducibility

An exact source package with original baseline, four additional scripts, five immutable test logs, five exported CSVs, operator specification, claim/status ledger and SHA-256 checksum manifest is available as the conversation artifact `native_subsystems_9x4x3x2_2026-11-10.zip`.

**Archive SHA-256**: `27a0af400b25116e56318848774f00f8b8829fe8650db0314a28afb71776a128`. Archive integrity check passed; 21 file entries. A completely new extracted directory ran `bash RUN_ALL.sh` successfully; **all five logs and all five generated CSVs matched byte-for-byte** against the initial run.

Script source fingerprints:
- Baseline doubled-golden 24-cell exact generator, `verify_24cell_grid.py`: `9d7ad38338a3e308a0d5371658aad2e610c59f482465b52f60bf93357a72a441`.
- `subsystems_verify.py`: `15208525402f17100e62edfff17a3bc8700fd15bd1e4de6d515fd9a77567c900`.
- `closed_form_verify.py`: `f3f9a52c73c1edb084253440ece2a81e7b5491a3378ccfbcbf3c131fbbf74bda`.
- `schedule_verify.py`: `fcadbbaee475b255babc1002724166586f152bdddde0bcaa6ff0dc910d4e1d56`.
- `transport_verify.py`: `c079be23ed281666ebf9801bc92066e28943a731beb54ea07f68873a2006a6ce`.

## Tests, derivations and scope

1. Exact 120-element 2I multiplication and 25 24-cell supports reused from the previously reviewed reference baseline; the new work does *not* claim a separate rewritten quaternion source generator.
2. A chosen nested subgroup tower \(2I\supset2T\supset C_6\supset C_2\supset1\) yields **all 216 unique original/shadow addresses** \((9,4,3,2)\), with no collision, under exact quaternion multiplication and Galois shadow.
3. All 16 core six-gates satisfy a 4×4 overlapping-coset law; independently generated 16×16 Gram has spectrum \(24^{(1)},8^{(9)},0^{(6)}\).
4. All 625 original/shadow cell comparisons: \(432\) disjoint, \(144\) antipodal-two intersections, \(48\) six intersections (including the 32 core/outer incidences), and one exact shared core24. Excluding the core support leaves \(416\) disjoint, \(144\) two and \(16\) six pairings across 24×24 outer supports.
5. Exactly 49 distinct overlapping cell supports and 216 unique vertices, with 192 original/shadow-only sites of multiplicity five, 24 shared-core sites of multiplicity nine.
6. Exact 49×49 integer Gram rank 33, nullity 16 and characteristic \(X^{16}(X-22)^9(X-30)^{12}(X-38)^9(X-102)(X^2-174X+4752)\). The degree-seven annihilator \(X(X-22)(X-30)(X-38)(X-102)(X^2-174X+4752)\) was checked at all 2,401 matrix entries.
7. Independently constructed 49×49 and 16×16 Gram matrices **purely from 5×5/4×4 combinatorial laws** agree entry for entry with the native quaternion enumeration. This is an independent matrix construction, not a fully independent source generator.
8. 345,600 ordered triple checks validate local basepoint-relative coset multiplication; 200 distinct original 24-cell hexagonal overlaps are cyclic-six torsors.
9. All 216 antipode, Galois and inverse addresses checked; antipode flips final sign; Galois block-swaps with internal coordinates fixed; quaternion inversion distributes each outer block into 4×6 sites in same-side outer blocks.
10. 144 reusable six-gates, 8 distinct four-gate partitions per storage block. Two exact aggregate schedules (1127 direct vs 867 cached scalar additions) compared over **25 deterministically seeded golden-pair fields**, and **500 single-node delta injections** were validated. This is a mathematical operation-count contrast, not a routed silicon estimate.

## Audit boundaries

The 49 aggregate rows cannot recover arbitrary 216-element scalar states (rank33), including 108 antipodally odd degrees of freedom. A 24-cell coset is not a global subgroup unless basepoint-relative multiplication is chosen. Distinct original/shadow groups share one 24-cell; 49 overlapping supports are *not* 49 storage banks. 1080-tick clocks, physics/charge law, arbitrary-operator completeness, and quantified FPGA resource/performance improvement remain OPEN. The user's historical Golden Arithmetic, field equations and physical IAM RTL were not modified. The generated vertex ordering is canonical sorted doubled-golden quaternion order, and requires full-coordinate matching to the hardware labels.

Full data exports in `corpus/data/native_subsystems/`: `subsystem_addresses_216.csv`, `cell_49_supports.csv`, `cross_bridge_24x24.csv`, `gram_49.csv`, `gram_gate16.csv`. The downloadable archive retains exact original CSV byte fingerprints; the GitHub textual copies can have normalized line endings.
