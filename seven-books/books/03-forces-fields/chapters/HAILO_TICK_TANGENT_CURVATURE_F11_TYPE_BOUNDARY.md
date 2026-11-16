# Exact tick-tangent curvature census — why it is not the later F11 field

**Reconstructed 2026-11-16**, with correct 600-cell 120-vertex Hamilton arithmetic and source-exact Hailo RTL tick. Independent test `verification/verify_hailo_tangent_curvature_f11_exact.py`.

## Versioned sources and a key warning

The current host research file `KromeMint/icosian-physics-general/host/tg_curvature.py` (Git blob `953fb1181264ccf6ead076e5ad7d38a9724e702e`) already contains a candid negative finding: its tick-tangent commutator produces a native curvature-like scalar, but **that scalar is not the variable `curv_e` in the later F11**. The host script needs a separate user-local `machine_init.hex`; the clean reconstruction instead independently generates 2I exactly and uses the source `ztick8` integer rows, so it does not pretend that user-local artifact was read.

The later F11 here is from `C-PrimeFramework_FieldEquationsV_3`, not the earlier `DensityCurvatureBridgedV_0` document whose F11 denotes a different frustration structure.

## Derivation of the candidate

Let `C(q)=a q b` be the source-verified native RTL tick. Define at each carrier vertex

```
X_q = Im(conj(q) C(q)),         Y_q = X_(C(q)).
```

Both `X_q,Y_q` are imaginary quaternions. Let `[X,Y]=XY−YX` and define the normalized source candidate

```
K(q)=|[X_q,Y_q]|²/(4 |X_q|² |Y_q|²).
```

For imaginary quaternions `X,Y`, the quaternion identities give

```
[X,Y]=2 X×Y,
|X×Y|²=|X|²|Y|²−(X·Y)²,
K(q)=1−(X_q·Y_q)²/(|X_q|²|Y_q|²).
```

By the Gram/Cauchy inequality, **`0≤K(q)≤1`**, independent of the source distribution or any numerical approximation. This is a dimensionless normalized commutator geometry, **not** the principal SO(3) angle `θ_dev` used as `Λ=2π/3` in the later field equation.

## Entire 120-vertex exact census

The independent `Q(φ)` verifier reconstructs the source tick and evaluates the Lagrange equality exactly at each of the 120 carrier vertices. It finds **three** curvature classes:

| `K(q)` | Number of carrier states |
| --- | ---: |
| `(3−φ)/4` | 30 |
| `4/5` | 60 |
| `8/9` | 30 |

The exact mean is

```
<K> = [30(3−φ)/4 + 60·(4/5) + 30·(8/9)]/120
    = (583−45φ)/720.
```

No external physical constant, normalization, or floating-point rounding was used in these exact results. The signed golden-pair inverse uses `σ(a+bφ)=a+b−bφ` and `N(a+bφ)=a²+ab−b²`.

## Why later F11 cannot use this `K` unchanged

The source's later F11 states

```
curv_e−Λ = G_nat rho_hat_e,
Λ=2π/3,      G_nat≠0,
rho_hat_e = S(p_e||Haar)−average_f S(p_f||Haar).
```

The centered source obeys `average_e rho_hat_e=0`. Hence the field law requires

```
average_e curv_e=Λ=2π/3 > 2.
```

But any normalized imaginary-tangent commutator `K` is at most **1**. Therefore **no source distribution can make `curv_e=K` satisfy this F11 mean condition**, provided the averaging domain is consistently defined (120 tick sites versus 720 carrier graph edges must not be silently interchanged).

This is a mathematical no-go for **that particular identification**. It does not invalidate Milnor's distinct sectional-curvature formula, the torsion-development angle, the source exact `K` spectrum, or a differently typed variable F11 curvature.

The mean numerical mismatch was already recognized by Hailo's host script. The clean reconstruction strengthens it to a structural interval contradiction that does not depend on any floating-point sample or on the exact frequency counts.

## Explicit remaining source-to-connection task

A physically useful F11 construction must choose `curv_e` as an explicitly defined **edge-indexed** observable on the 720 nearest-neighbor carrier edges (not automatically a normalized commutator along the 120-site two-sided tick), show its relationship to the 1,200 triangle faces and 600 tetrahedral Bianchi constraints, and derive a source/temporal evolution law.

If `curv_e` is instead a principal rotation angle, it must meet the source bound and 720-edge mean condition in [F3/F11 variable-curvature source-domain chapter](F3_F11_VARIABLE_CURVATURE_SOURCE_DOMAIN_THEOREMS.md). If it is a distinct scalar curvature, that object needs its own definition and valid comparison to `Λ`. Neither route is certified by matching a suggestive numerical value.

## Reproducibility

```sh
python3 -B verification/verify_hailo_four_clock_rtl_source_exact.py
python3 -B verification/verify_hailo_tangent_curvature_f11_exact.py
```

[GitHub Actions run 43874448280](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43874448280) executed the exact tangent-commutator identity and bounded-curvature no-go successfully; the follow-up fixed-value census is now a mandatory assertion. This is **source-code mathematics**, not proof of gravitational physics or measured silicon behavior.
