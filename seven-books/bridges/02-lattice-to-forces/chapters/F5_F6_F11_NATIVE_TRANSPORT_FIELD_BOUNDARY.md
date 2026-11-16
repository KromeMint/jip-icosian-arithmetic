# Native F5/F6 transport versus F11 variable-field coupling — exact boundary theorem

**Independent reconstruction:** 2026-11-16.  
**Domain:** 120 unit quaternion vertices of 2I, the exact nearest-neighbor graph of the 600-cell, all 1,200 triangular faces and all 720 pentagonal edge links.  
**Historical source:** `corpus/historical_transcriptions/C-PrimeFramework_FieldEquationsV_3.docx.md`, equations F5, F6 and F11. This historical transcript is retained byte-for-byte; its physical claims are **not** silently upgraded.  
**Verifier:** `verification/verify_f5_f6_f11_field_boundary_exact.py`.

## The two ordered products are not the same geometric operation

For a vertex `v` and an adjacent vertex `w`, define the unit quaternion relative transporter

```
q(v,w) = w ̅v = w v^{-1}.
```

For a closed ordered path `v_0,v_1,...,v_(n-1),v_n=v_0`, let `q_i=q(v_i,v_(i+1))`.

### F5: proper composed transport

A transporter acts by **left multiplication**, so successive transport of a state has product `q_(n-1)...q_1q_0`, in the reverse *written edge-index* order. Associativity and the inverse cancel exactly:

```
q_(n-1)...q_1q_0
 = (v_0 v_(n-1)^-1)(v_(n-1)v_(n-2)^-1)...(v_1v_0^-1)
 = 1.
```

**Theorem:** proper closed-loop holonomy of this pure-frame connection is exactly identity for every loop, regardless of shape, provided `q_i` are assigned consistently. The exact witness verifies this for all 1,200 triangular paths and all 720 pentagonal edge-link paths.

### F6: forward-index product

The separate historical development observable is

```
D(v_0,...,v_(n-1)) = q_0 q_1 ... q_(n-1).
```

Because 2I is noncommutative, this is generally **not** proper composed transport. It can be nontrivial even though F5 is flat. With the historical canonical loop ordering:

- All **1,200** 600-cell triangular faces yield `Re D=φ/2`, corresponding to a 72-degree principal adjoint SO(3) rotation.
- All **720** five-vertex edge-link cycles yield `Re D=-1/2`, corresponding to a 120-degree principal adjoint SO(3) rotation.

Both enumerations are exact in integer-golden arithmetic; zero floating tolerance. They certify that the F6 ordering encodes a different, uniform loop invariant, rather than showing curvature of the proper F5 connection.

**Guard:** merely changing an index order is not a gauge-independent *physical curvature tensor*. The forward-index product is a mathematically defined seat-index invariant in this corpus and must keep its explicitly chosen ordering. A later physical interpretation needs its own covariance and source-response construction.

## Conditional F11 field impossibility and what would resolve it

The historical F11 expression is

```
curv_e - Λ = G_nat rho_hat_e,
Λ = 2π/3,
G_nat = (2φ²π²)/9  ≠ 0.
```

The original transcript identifies the centered information-density field as `rho_hat_e=S(rho_e||Haar)-average_e S`. It also calls the 120-degree edge-link F6 development a curvature quantum. These are **distinct statements** that require a typed bridge.

**Conditional theorem:** If `curv_e` is taken to be literally the uniform F6 pentagon development `Λ=2π/3` at each of the 720 edges, then `curv_e-Λ=0` identically, so F11 forces `rho_hat_e=0` on every edge. This is incompatible with *arbitrary nonuniform source distributions* unless F11 is understood as a condition on allowed states or a new, variable source-dependent curvature map is given.

**Exact negative-control source:** on one edge choose a delta distribution over 120 carrier labels and on the other 719 edges choose Haar. Then the relative entropies in units of `log 120` are

```
S_e/log 120 = 1 on one edge; 0 on the other 719 edges.
average = 1/720.
rho_hat_e/log 120 = 719/720 on the first,
                    -1/720 on each remaining edge.
```

This centered source is nonzero at every edge, sums to zero, and does **not** satisfy constant-curvature F11 with nonzero `G_nat`. The exact rational coefficients were checked in the executing verifier.

**Therefore:** The combination of (i) *fixed* F6 development and (ii) an *unrestricted independent* F11 source field cannot be a universally valid identity. This is an **explicit conditional inconsistency**, not proof the intended broader physics is false. A more complete F11 could instead define a dynamical `curv_e` distinct from the constant F6 development, restrict its admissible `rho_e`, or treat the displayed relationship as a defining coupled equation. The historical document does not yet give a separately verified edge-source evolution for that variable curvature.

## Proof provenance and adversarial checks

[GitHub Actions run 43869282841](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43869282841) and [the current source](https://github.com/KromeMint/jip-icosian-arithmetic/blob/rebuild/clean-foundations-2026-11-16/verification/verify_f5_f6_f11_field_boundary_exact.py) execute:

1. Rebuild 120 exact unit quaternions and their 12-regular 600-cell nearest-neighbor graph independently of the historical F5/F6 prose.
2. Enumerate all 1,200 triangles and all 720 pentagonal edge links.
3. Confirm every reversed temporal-order product is identity, and the forward-index products yield their respective uniform traces.
4. Generate an explicit nonuniform edge-entropy source, retaining rational coefficients of `log 120`.
5. Check the conditional constant-field contradiction without silently claiming that F11's source can physically take all mathematically admissible values.

**Still open:** derive and verify a source-dependent curvature `curv_e`, explain whether it uses nonconstant quaternion-loop data or a different edge observable, show covariant behavior under carrier frame updates, and test time-lagged wave transport rather than static geometry. In particular, no cross-scale gravitational or cosmological result follows from this finite enumeration alone.
