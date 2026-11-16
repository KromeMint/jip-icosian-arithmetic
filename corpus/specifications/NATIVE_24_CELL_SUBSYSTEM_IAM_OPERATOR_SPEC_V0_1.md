# IAM research operator specification: 24-cell subsystem layer v0.1

**Status:** exact mathematical operators and a deterministic Python reference only. **No HDL synthesis, power, area, clock-frequency or latency claims.** Preserve existing IAM signals, physical field equations, h30 clocks, and user node ordering. Do not substitute this design for a live carrier without an independent regression.

## State and representation

- Core state: 216 distinct icosian addresses, with fields `block9 (0..8)`, `gate4 (0..3)`, `trit3 (0..2)`, `lift2 (0..1)`.
- Representation: mixed-radix *coset sections*, not arithmetic moduli and not a direct product; one address resolves to one exact doubled-golden quaternion via `subsystem_addresses_216.csv`.
- Storage: 9 disjoint 24-vertex groups; block 0 shared core; blocks 1..4 original-only, blocks 5..8 Galois-only.
- A payload type is separate from its address (golden coefficient pair, golden quaternion, sign, user-defined vectors, etc.). Do not silently Galois-transform a payload when transporting only an address.

## Required deterministic operators

| Operator | Input | Exact output / contract | Reconstruction boundary |
|---|---|---|---|
| `decode_address` | `block9,gate4,trit3,lift2` | Exact native quaternion ID, bijective on 216 | Preserve selected coset sections |
| `antipode` | one address | Toggle only `lift2` | Does not apply scalar negation to an unrelated payload |
| `shadow` | one address | Core unchanged; 1..4 swaps with 5..8; remaining lanes identical | Payload Galois operation separate |
| `inverse_quaternion` | one address | Core stays core; each outer source block splits as four 6-vertex gates across its four same-side outer blocks | Inverse is **not** a single destination-block permutation |
| `cell_membership` | one address | Exactly 5 readout IDs for outer, 9 IDs for core | Readouts cannot recover sign-odd payload components |
| `cell_aggregate` | 216-node additive payload | 49 sums of 24 input values, `B x` | Rank 33 of 216 for each scalar lane |
| `gate_aggregate` | 216-node additive payload | 144 six-node sums; four cover each cell support | 144 caches optional, not mandated |
| `delta_update` | address, additive delta | Update exactly its 5 or 9 readout sums | Multiple deltas commute for additive modules only |
| `local_product` | 24-cell support, chosen basepoint u, x,y ∈ cell | ordered `x u^-1 y` remains in selected cell | Require frame/basepoint; do not assume global identity |
| `overlap_port` | two original/shadow 24-cell support IDs | empty / antipodal2 / hexagonal6 / shared core24 | Shared vertex count is not a coupling constant |
| `H49_advance` | 49 readout vector | `H49 s`, exact integer matrix | Do not assume minimum polynomial order for arbitrary input |

## Alternative exact arithmetic schedules

- `DIRECT_49`: 49 independent 24-input reductions, 1127 abstract additions per scalar lane.
- `GATE_144`: 144 independent 6-input reductions followed by 49 four-input reductions, 867 abstract additions per scalar lane; intermediate gate caching and routing must be counted in any actual hardware.
- `DELTA_5_9`: if 49 readouts are resident, update exactly five or nine aggregate registers per modified node; this is a different amortization regime, and costs depends on injection locality and available fanout.

**Reference outputs:** `cell_49_supports.csv`, `cross_bridge_24x24.csv`, `gram_49.csv`, `gram_gate16.csv`, `subsystem_addresses_216.csv`. The `gram_49` polynomial is `X*(X-22)*(X-30)*(X-38)*(X-102)*(X*X-174*X+4752)`. The `gram_gate16` polynomial is `X*(X-8)*(X-24)`.

## Acceptance gates before any RTL promotion

1. Map all 216 mathematical quaternions to Hailo's physical node labels by full exact coordinate value; reject if any missing/duplicate.
2. Verify address decode/encode and antipode, inverse and Galois maps over all 216 states.
3. Verify source-array readout sums against direct exact Python oracle for all 49 readouts under negative, positive, zero, and overflow-edge payloads.
4. Verify 144-gate cached reads and direct reads are bit-identical across every supported payload lane and after every delta/corruption injection.
5. Preserve antisymmetric/central sign data separately if required for reconstruction; add a dedicated odd-channel test. Do not mistake kernel directions for lost data that physics cannot use.
6. Compare `DIRECT_49`, `GATE_144` and `DELTA_5_9` with equivalent payload widths, FF/LUT/BRAM/DSP, WNS, routing, power, heat and read/inject cycles on the same KV260 target.
7. Separately test the *actual* historical four clocks and 1080-step phase for transport across 6-port hexagons. This research does not define those successors.

## Prohibitions / scope

Do not overwrite original Golden Arithmetic, Prime/String Mathematics definitions, natural 600-cell quaternion group, h30 clock source, or field equations. No new physical charge, no universal arithmetic completeness, no zero-DSP claim, and no unmeasured silicon advantage follows from this specification.