# Native 600-cell operator toolbox — reproducibility/provenance manifest

**Date:** 2026-11-11. Historical golden arithmetic, native clocks, physical field equations and IAM RTL are unmodified.

## Publication boundary

The mathematics has been derived, externally cross-compared where previous exact sources exist, and checked in standalone integer/golden/rational programs. This is **not** an FPGA implementation or power/latency validation. The original-versus-shadow core has 23 1-cycles **only for the exact no-extra-edge abstract gluing specified**. The candidate 30-step clock is not promoted to the complete historical four-clock/1080-tick transport.

## Reproduction gate

A clean copy containing only the standalone manuscript, prior verified exact 2I source scripts, 9×9×9 class structure tensor, new test scripts and IAM operator spec was executed twice using `bash RUN_ALL.sh` with Python standard library. The canonical initial and clean-copy **eight logs, six exact summary JSON files and ten exported CSVs** matched byte for byte (24 generated files). The two clean-copy runs had identical console output and all verdict tokens present. Every test returned rc=0. The positive and negative controls are separate executable gates.

**Programs:** `verify_chain_clock.py`, `verify_edge_hodge.py`, `verify_class_operator_grammar.py`, `verify_subsystem_edge.py`, `verify_shadow_gluing.py`, `verify_string_reconstruction.py`, `verify_negative_controls.py`, `export_native_tables.py`.

**Exact certificate types:** orientation-sign boundary composition, modular rank lower bounds with integer exact upper bounds, adjacency/conjugacy projectors, 720-edge transitive isometry and integer polynomial annihilation, modular degree28 and degree84 scalar sequences, exact moment Newton sums and 17×17 rational solve, 25 cut eigenvalue15 identities, 23×23 original/shadow seam cycle/cochain pairing.

### Reused native source identities

- `native_icosian_exact.py` SHA-256 `884e9706a3000f23095c4957bf9c6de373dbe66acb6dcfb1a196187aa30074f9`.
- `reference_24cell.py` SHA-256 `9d7ad38338a3e308a0d5371658aad2e610c59f482465b52f60bf93357a72a441`.
- `class_algebra.json` SHA-256 `6a3387b15c2d348970812110f11e3405efb9538d3386f99fd37683f499307a68`.

## Claim-status separation

- **Proved:** the typed simplicial algebra, Hodge 720-state operator and complete spectrum, rational recurrence/inverse, complete central selectors, 24-cell edge eigenmode, and 23-cycle *abstract* shadow union under stated assumptions.
- **Exact finite observation:** enumerated cell counts, clock/coset return cycles, full table count, and concrete integer witnesses. Each has an executable recomputation path.
- **Open:** full historic 1080-tick four-clock identification, physical edge source `rho_e`, real seam graph and connection, silicon cost, injection-aware latency and scale handling.
- **Disproved:** order+fold uniquely identify C; Galois preserves original nearest edges; 9 scalar center modes encode arbitrary vertex state; topological cycle forces physical holonomy; one-carrier Hodge inverse applies without kernel treatment to glued 216 carrier.

The stable payload SHA-256 list is provided in `SHA256SUMS.txt` (the list excludes itself and the enclosing ZIP archive to avoid self-hashing).