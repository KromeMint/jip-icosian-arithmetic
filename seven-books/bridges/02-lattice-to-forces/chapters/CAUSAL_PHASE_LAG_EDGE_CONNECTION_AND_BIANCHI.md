# Temporal phase lag, dynamic edge observability, and native nonabelian curvature

**Rebuilt mathematical bridge — 2026-11-16.** Exact results on the 120-vertex, 720-edge, 1,200-face, 600-tetrahedron carrier. This chapter is a **new conditional construction**, not a claim that F11's physical source law has been uniquely derived.

## 1. Three structures that must have different names

**Vertex state** `q_v(t)∈2I`: the local quaternion at vertex `v` after a globally orthogonal carrier tick or a locally delayed update.

**Oriented relative edge transport** `U_{uv}(t)=q_v(t)q_u(t)^{-1}`: a unit quaternion taking the local frame at `u` to the frame at `v`. Its scalar summary `Re(U_{uv})=g(q_u,q_v)` forgets orientation information.

**Independent edge connection** `A_{uv}(t)`: a freely evolving or source-coupled edge variable with `A_{vu}=A_{uv}^{-1}`. This is **not automatically equal** to the vertex-frame difference above. A nonflat local field requires something beyond the pure-frame condition.

The original F5 uses a pure-frame connection; the original F6 forward-index product is an algebraic torsion-development readout; the later F11 proposes an information-density/curvature coupling. No equation is allowed to exchange these three types without an explicitly proved map.

## 2. Exact stationary-lag theorem

Let `T` be the source-exact `ztick8` update, which is a norm-preserving order-30 group action on the 120 vertices. It satisfies `T^15=-I`.

For a *static* integer lag `d(v)`, define

```
q_v(t)=T^{t-d(v)}q_v(0).
```

Then for all vertex pairs, in particular all 720 600-cell edges,

```
g(q_u(t),q_v(t))
 =g(T^{-d(u)}q_u(0),T^{-d(v)}q_v(0)),
```

because the common factor `T^t` is orthogonal. **Static, spatially nonuniform lag can create a nonuniform overlap field, but not a continuously changing one.**

The exact witness uses the BFS depth from one vertex, with depth census `(1,12,32,42,32,1)` and maximal depth five. It confirms that all 720 scalar edge values remain unchanged over an entire 30-tick circulation after the lags are fixed.

The more physically causal startup rule `q_v(t)=T^{max(0,t-d(v))}q_v(0)` does produce a transient: some edges change during ticks 0–4. For every tick `t≥5`, it reduces to the static-lag rule and **becomes stationary** again.

## 3. Source injection is observable but scalar overlaps are lossy

Select a vertex `v`, and at some time `t_0` add one extra tick only to that vertex. At the injection instant, certain neighboring scalar overlaps change, but not necessarily all: a scalar dot product is the real part of a quaternion product and loses orientation.

Exhausting **all 120 possible injected vertices**, each with **12 incident directed observations** at the reference phase, gives the exact census:

| Injected vertices | Changed scalar readouts of 12 possible |
| ---: | ---: |
| 94 | 12 |
| 16 | 11 |
| 10 | 10 |

Thus scalar-only readout can fail to register one or two local incidence changes despite the exact source tick actually changing the quaternion state.

The **full oriented relative quaternion** catches all **1,440/1,440** directed comparisons. Algebraically, for any unit neighbor `q_w`, if `q_v'≠q_v` then

```
(q_v')^{-1} q_w ≠ q_v^{-1} q_w,
```

because multiplying by the invertible `q_w^{-1}` cancels the common right factor. This is a general group-cancellation theorem, not a numerically fitted improvement. No FPGA saving or cost is inferred.

A one-off local injection gives a **step** in the observable edge field. Afterward, with lags held fixed, the pairwise field is stationary again. An ongoing temporal response requires a changing source, evolving link connection, or another specified nonstationary degree of freedom.

## 4. Critical no-go: temporal phase injection alone does not produce proper curvature

At every time, if the full edge transporter is **defined solely** by frame differences,

```
U_{uv}(t)=q_v(t)q_u(t)^{-1},
```

then for every closed spatial loop `v_0→...→v_n=v_0`, chronological transport is

```
U_{v_(n-1)v_n}...U_{v_0v_1}=1.
```

This remains true for arbitrary time-varying, locally injected vertex states. The F5 connection stays flat **instantaneously**.

There is an exact spacetime counterpart. If the time link at site `v` is defined by the same vertex-frame rule `U^t_v=q_v(t+1)q_v(t)^{-1}`, then the four-link proper holonomy of every spacetime square also telescopes to identity, even at a local phase-injection event.

**Executed:** all 720 proper five-vertex edge-link loops before and after an injection remain identity; all 720 spacetime squares across that injected tick also remain identity.

This closes an important logical gap: **a nonzero signal in the oriented transporter, or a propagating lagged change, does not by itself establish nonzero gauge curvature.** A physical fifth/force channel cannot be declared proved solely from a time-varying pure-frame register. To obtain proper nonflat curvature one must add an independent edge-connection/defect rule, or specify a different observable such as the historical torsion development and prove its dynamics separately.

## 5. Globally consistent 600-cell edge defect in exact native quaternion arithmetic

Let the real quaternion coefficients extend from the finite subgroup `2I` into the ambient quaternion algebra over `Q(φ)`. Choose a single directed 600-cell graph edge `(u,v)` and keep every other edge pure-frame.

Define a rational-parametrized **unit rotor**

```
R_t = (1-t²)/(1+t²) + i·(2t)/(1+t²),
t∈Q.
```

Replace the transport on that edge by

```
A_{uv}=R_t U_{uv},       A_{vu}=A_{uv}^{-1},
A_{xy}=U_{xy} otherwise.
```

This is a **complete** reversible connection on 720 undirected/1,440 directed graph edges, not just a formula on one isolated plaquette. It respects quaternion unit norm and consistent reversal.

For `t=0`, every face holonomy is flat. For nonzero checked values `t=1/7,1/3,1/2`:

- Precisely **five** of the **1,200** triangular faces have nonidentity proper holonomy: the five faces containing the modified edge.
- The other **1,195** triangular faces remain flat.
- Each affected triangle's based loop is conjugate to `R_t` or its inverse, so its real trace is `Re R_t`.
- Under arbitrary vertex-dependent `h_v∈2I`, the connection transforms `A_{uv}↦h_v A_{uv}h_u^{-1}`, and each loop transforms by conjugation at its starting vertex. The real trace is therefore exactly gauge invariant.
- For `t=1/3`, `Re R_t=4/5`, a value **not** present in the finite 2I holonomy trace alphabet. This confirms an actual ambient-quaternion connection extension rather than a relabeling of a finite carrier element.

**Executed:** all four rational settings, 1,200 faces each, all reversal checks and a nonconstant frame gauge on all 120 vertices, with exact `Q(φ)` coefficients and no numerical tolerances.

## 6. Nonabelian Bianchi consistency across the 600 tetrahedral cells

A globally assigned reversible connection does not permit arbitrary independent face curvature. For any tetrahedron with ordered vertices `a,b,c,d`, let

```
H_abc = A_ca A_bc A_ab
```

be its oriented triangular proper holonomy based at `a`, and similarly define `H_acd`, `H_adb`, and `H_bcd` (the last based at `b`).

Exact associativity and reversibility imply the transported **nonabelian discrete Bianchi identity**

```
H_adb · H_acd · H_abc = A_ba · H_bcd · A_ab.
```

**Proof:** expand the left-hand side:

```
(A_ba A_db A_ad)(A_da A_cd A_ac)(A_ca A_bc A_ab)
= A_ba A_db A_cd A_bc A_ab
= A_ba H_bcd A_ab,
```

using `A_ad A_da=A_ac A_ca=1`. No commutative reordering is used.

The exact 600-cell has **600 tetrahedral 3-cells** and exactly **five tetrahedra** containing the modified edge. The checker exhausts all **600 tetrahedra × four rotor settings** and verifies the full transported identity without an approximate calculation.

**Implication:** a future F11 construction cannot arbitrarily prescribe independent curvature values to its 720 edges or 1,200 faces and assume they form a valid quaternionic connection. Its field-to-loop mapping must satisfy the incidence and transported nonabelian consistency conditions. These are mathematical, source-independent necessary constraints.

## 7. What has genuinely been resolved—and what remains physically open

| Question | Resolution |
| --- | --- |
| Does static native clock lag cause persistent evolution of pairwise overlap? | **No.** Exact isometry yields a stationary field after causal startup |
| Can a local injected tick be detected on neighboring edges? | **Yes**, in the full oriented transporter; scalar dot has explicit false negatives |
| Does temporal variation in pure-frame edge transport generate proper holonomy? | **No.** All spatial loops and spacetime squares remain flat under pure-frame coboundaries |
| Can the native ambient quaternion algebra admit a nonflat, local, gauge-consistent edge connection? | **Yes.** A one-edge rotor defect induces exactly five nonflat triangles |
| Do independent face variables satisfy a conservation/compatibility law? | **Yes.** Transported nonabelian tetrahedral Bianchi identity, checked on all 600 cells |
| Is the *physical* source-to-defect map uniquely selected by the carrier, clock, or F11? | **Not yet.** Must be derived with specified source, lag, coupling and independent predictions |
| Can later F11 accept arbitrary centered KL density if `curv_e` is a principal angle? | **No.** Source magnitude is bounded; see the separate F3/F11 domain theorem |

**Executable witnesses, exact branch CI:**

```sh
python3 -B verification/verify_causal_lag_dynamic_field_exact.py
python3 -B verification/verify_global_variable_edge_connection_exact.py
python3 -B verification/verify_f3_f11_source_typed_necessity_exact.py
```

[All-edge causal/spacetime PASS, GitHub Actions 43872697478](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43872697478).  
[Global edge connection and tetrahedral Bianchi PASS, GitHub Actions 43873252154](https://github.com/KromeMint/jip-icosian-arithmetic/actions/runs/43873252154).

This chapter is intentionally **not** a claim of experimentally observed gravity, native charge, mass, a unique temporal force law, or FPGA hardware utilization. It supplies the exact mathematical objects and constraints needed for their next independent derivation.
