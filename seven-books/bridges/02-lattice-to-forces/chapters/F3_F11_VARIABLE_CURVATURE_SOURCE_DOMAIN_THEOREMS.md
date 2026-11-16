# F3 / F11 unresolved dynamics: source domains, finite-angle obstruction, and a variable native link

**Status:** new mathematical necessity results and a constructive exact candidate, **not a derived gravitational evolution law**. Reconstructed 2026-11-16.  
**Primary version:** `corpus/historical_transcriptions/C-PrimeFramework_FieldEquationsV_3.docx.md`, with F3 = relative entropy/walk and F11 = `curv_e−Λ=G_nat rho_hat_e`.  
**Independent witness:** `verification/verify_f3_f11_source_typed_necessity_exact.py`, required in the clean foundation workflow.

## 0. Source-version warning: F3 and F11 do NOT have stable meanings across manuscripts

The older `PrimeFrameworkFieldEquationsCurrent(DensityCurvatureBridged)V_0.docx` (source at `KromeMint/prime-framework-physics/The Seven Books/The Work/Old Data For Reference/CurrentSpatialDocumentsV_0/`) uses **F3 for Dirac-square curvature** `D²=Δ+κ`, **F4 for a dispersive transport**, **F5 for an entropy gradient**, and **F11 for internal/global frustration**. Its definitions are materially different from the later `CurrentNewTheoryV_9/C-PrimeFramework_FieldEquationsV_3.docx` numbering, which labels entropy as F3, pure transport as F5, two torsion developments as F6, and density/curvature coupling as F11. The former includes an explicit warning that an assigned nonflat spin connection had *not* been constructed.

Accordingly every proof, test or physics claim below is tied to the **later** F3/F5/F6/F11 definitions. An earlier F11 theorem cannot be used as evidence for the later F11 merely because it shares a number.

## 1. The finite-angle theorem

Let the carrier be the finite binary icosahedral subgroup `2I⊂SU(2)` with 120 elements. If **every edge connection** `U_e` takes values in this finite subgroup and a loop's proper holonomy is the ordered product of those links, its holonomy remains in `2I` by group closure.

For an SU(2) quaternion holonomy `H`, define the **principal** tangent SO(3) rotation magnitude

```
θ(H)=2 arccos |Re H| ∈ [0,π].
```

The 120-member carrier has precisely nine signed scalar traces, which collapse under `H↦−H` to five principal magnitudes:

```
θ(H) ∈ {0, 2π/5, 2π/3, 4π/5, π}.
```

This is a theorem about **2I-valued proper link holonomies**; it does not constrain general quaternion amplitudes or the historical F6 forward-index product to be static after source-dependent link deformations.

## 2. The continuous-source obstruction for the later F11

For the *later* F11 definitions,

```
curv_e−Λ=G_nat rho_hat_e,
Λ=2π/3,    G_nat=2φ²π²/9 ≠ 0,
rho_hat_e=S(p_e||Haar)−(1/720)Σ_f S(p_f||Haar).
```

The natural mathematical source domain is continuous: choose all but one of the 720 edge distributions to be Haar, while on the selected edge put

```
p_t = (t, (1−t)/119,...,(1−t)/119),
1/120 < t < 1.
```

Then the KL divergence from uniform Haar is

```
D(t)=t ln(120t)+(1−t) ln(120(1−t)/119),
D'(t)=ln(119t/(1−t))>0.
```

Hence the distinguished edge's centered source `(719/720)D(t)` takes **continuously infinitely many** distinct values, while any `2I`-valued proper link holonomy offers only **five** principal-angle values.

**No-go theorem, conditional and exact:** with `curv_e=θ(H_e)` determined only by a `2I`-valued proper link holonomy and with the centered KL density allowed to vary over this continuous family, the later F11 equation cannot hold for every input. The reason is a cardinality/injectivity mismatch, not a sign convention or a numerical tolerance. The executable witness independently constructs eight ordered rational `t` inputs, checks exact monotonicity criteria, and verifies the finite five-angle alphabet.

The native mathematical resolution must specify at least one of: a **restricted/quantized admissible source domain**, a connection in a **larger continuous quaternionic domain**, or a curvature scalar depending on additional continuous data beyond the five discrete loop-angle classes. This theorem does **not** say which is physically selected.

## 3. Bounded principal-angle F11: stronger necessary inequalities

Even if one permits a continuous SU(2) link connection, the interpretation `curv_e=θ_e∈[0,π]` forces

```
0 ≤ Λ+G_nat rho_hat_e ≤ π
 -3/(φ²π) ≤ rho_hat_e ≤ 3/(2φ²π).
```

This is a **necessary** admissible-source constraint independent of how a dynamic connection is generated.

Because `rho_hat_e` is centered, `Σ_e rho_hat_e=0` and consequently the F11 field law also demands

```
Σ_(all 720 edges) θ_e = 720·(2π/3)=480π.
```

If the loop holonomy is still restricted to `2I`, the only possible `rho_hat_e` are the **five discrete bins**

```
rho_hat_e ∈ {−3, −6/5, 0, 3/5, 3/2}/(φ²π).
```

Counts of occupied classes therefore must obey an exact Diophantine condition. If `n_0,n_72,n_120,n_144,n_180` denote numbers of edges at the five angles, respectively,

```
n_0+n_72+n_120+n_144+n_180=720,
−10 n_0−4 n_72+2 n_144+5 n_180=0.
```

The count condition is **necessary but not sufficient**: independent edge-label assignments do not prove that a globally shared connection exists. As a formal count witness, two `π` edges and one zero-angle edge plus 717 baseline `2π/3` edges satisfy the mean requirement.

**New source-domain exclusion:** the specific exact delta-versus-Haar 720-edge negative control gives `rho_hat_first=(719/720)ln120`. Under raw natural-log KL scaling this **exceeds** the principal-angle upper bound, even allowing a continuous connection. Proof requires no floating-point fit: `φ²>2`, `π>3` imply `3/(2φ²π)<1/4`, while `ln120>1` implies `(719/720)ln120>719/720>1/4`. Thus arbitrary source inputs cannot all be admitted if curvature is restricted to a principal SO(3) angle. This is a genuine constraint; the corpus may choose to restrict the admissible source family or define a different variable curvature, but must state the choice.

## 4. Constructive mathematical progress: nonflat proper holonomy on a true 600-cell link

The early F5 canonical pure-frame connection is `q(v,w)=w v^{-1}`. Its proper closed-loop holonomy is identity, so it cannot itself produce variable curvature. We can construct a **nonflat** quaternionic extension without changing the 120 native vertices or the correct carrier group multiplication:

1. Choose an actual five-vertex pentagonal edge link `(v_0,...,v_4)` in the exact 600-cell, and its proper edge links `q_i=v_(i+1) v_i^-1`.
2. Extend the connection coefficients to exact quaternions over `Q(φ)`. This uses the *existing quaternion algebra*, not extra dimensions or an imported physical constant.
3. Introduce one **declared free link deformation**, the unit quaternion `R_t=((1−t²)/(1+t²)) + i (2t/(1+t²))` for rational `t`, by replacing `q_0` with `R_t q_0`.
4. The proper holonomy of the deformed 5-edge circuit is now a conjugate of `R_t`, with `Re H_t=Re R_t`; it varies continuously under real `t`, and has infinitely many exact rational examples.
5. Under arbitrary local quaternion frame changes `q_i↦h_(i+1)q_i h_i^-1`, the complete based loop obeys `H↦h_0 H h_0^-1`. Consequently `Re H` and its SO(3) angle are gauge-invariant.

**Executed checks:** a genuine nearest-neighbor five-cycle, six exact rational `t` values, norm-one deformation, proper nonflat holonomy, and distinct nontrivial local gauge-frame changes. This is a constructive existence result and it rules out the claim that a variable holonomy is mathematically impossible within the native quaternionic algebra.

**Not proved:** a source-to-connection map `p_e↦R_e`, uniqueness of that map, a temporal update rule, coupling to measured gravitational observables, or any F11 equation for all admissible inputs. Two alternative legal rotors can give different curvatures for the same source unless a further law selects one. Merely defining the rotor from the desired right-hand side would turn F11 into a tautology, not a dynamical prediction.

## 5. F3 collision: an invertible h30 permutation is not a dissipative walk

For uniform Haar `u` on 120 sites, an invertible carrier permutation `T` obeys

```
D(T_*p || u)=D(p||u).
```

**Proof:** `T` simply relabels probabilities; the KL sum and uniform Haar are invariant. Thus the exact four-clock invertible 30-cycle alone **cannot** produce strict entropy decay. It may carry history, phase and registration without information loss.

The separate nearest-neighbor walk `P=A/12` is a genuine mixing map on the 12-regular 600-cell graph. For `p_0=δ_v`, one application makes `p_1` uniform on its twelve neighbors:

```
D(p_0||u)=ln120,   D(Pp_0||u)=ln10.
```

The strict decrease is exactly `ln12`. At Haar equilibrium the entropy difference is zero, so `strictly decreasing for every input` is also incorrect even for the walk. The **type of dynamics**—permutation, mixing walk, injected process—must therefore be part of any F3 arrow statement.

## 6. Versioned unresolved dependencies requiring actual derivation

- A specified **phase- and lag-dependent edge field** on the 720 600-cell edges, not just the four pairwise 30-clock shell readouts.
- A **source-to-connection dynamic rule** compatible with the exact clock, oriented edge transport, H24/H12 subsystem sewing and possible orthogonal-shadow frames.
- A precise curvature/torsion observable whose gauge and path-ordering properties are checked, including the choice between principal SO(3) angle, noncompact scalar and other channel.
- F11 admissible-source specification resolving the continuous-source and principal-angle constraints above.
- A falsifiable dynamical law for evolution rather than defining `curv_e:=Λ+G_nat rho_hat_e` after the fact.
- An independent Hailo check of edge-link deformation, source-domain constraints, spinor sign and a genuine RTL `adv[3:0]` asynchronous simulation.

**Acceptance rule:** label the F3/F11 no-go and exact quaternionic existence proof as mathematical theorems. Label the missing field-selection rule as **OPEN**. Do not classify this independent native candidate as the user's established physical field equations until its map is supplied and tested.
