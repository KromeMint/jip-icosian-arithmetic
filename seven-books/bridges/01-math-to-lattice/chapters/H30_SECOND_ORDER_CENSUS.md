Bridge I reading: full independent mathematics of passing from the carrier to transported orthogonal neighborhoods, and the explicit missing step to define a nontrivial registered holonomy.

> **Clock-definition correction (2026-11-10).** The two-sided map `C_{a,b}(q)=a q b`, `ord(a)=5`, `ord(b)=6`, is a **specific test family / candidate realization** of 30-step carrier permutations. **It is not the definition of the Prime Framework's native clock architecture.** The author's clock model concerns an h30 equatorial band coordinating four distinct clocks, with inverse/orthogonal-shadow relations and nested servicing holonomies; its complete native transition/transport rule remains under reconstruction. All enumerations below are conditional on the explicit `C_{a,b}` construction, never asserted to exhaust the author's clocks. A 30-cycle orbit in `Sym(V)` must also not be confused with an element of order 30 in `2I` or with a particular H12/H24 subgroup. Do not transfer the parameterized census to the four-clock architecture without deriving an exact correspondence.

# Native h30 second-order holonomy census — exact sweep 01

**Date:** 2026-11-10  
**Domain:** Book I (exact icosian mathematics), Book II (orthogonal-neighborhood transport) and Bridge I (mathematics → registration).  
**Arithmetic:** `Z[φ]` coefficient pairs and native 120 unit icosian quaternions; no numeric fitting, physical normalization, imported physical equation or SM premise.  
**Reproduction:** companion Python 3 stdlib-only scripts; a complete exact sweep was executed in the working environment. Historical h30/h6/h5 sources are comparison documents, not assumed to enumerate the whole structure.

## Definitions and full first-order scope

Take `V=2I` in its explicit 120 unit-icosian realization, and `O(q)={w∈V:Re(conj(q)w)=0}`. **Every q has exactly 30 orthogonal partners.**

For every pair `a,b∈V` with `ord(a)=5` and `ord(b)=6`, the tested two-sided h30 permutation map `C(q)=a q b` is a permutation of V with **four disjoint cycles of 30**. There are `24·20=480` such generator pairs, hence `480·4=1920` primary h30 circuits in this parameterized census (not necessarily 1920 *distinct vertex-cycle sets*). Each circuit was included in the sweep; all 120 vertex states and all 30 orthogonal partners at each state can be inspected.

Because `a^15=1` and `b^15=-1`, `C^15(q)=-q` and `C^30(q)=q` exactly. These are left/right group identities, not approximated angular velocities.

## H2-01. Exact transport of all 30 orthogonal partners

The intrinsic carrier isometry transports `w∈O(q)` to `w'=a w b ∈ O(q')`, where `q'=a q b`. This is an exact bijection of the 30-element orthogonal neighborhoods for every primary step.

Two natural local frames are available:

```
x = conj(q)w        (left-relative),
y = w conj(q)        (right-relative).
```

Their changes are distinct and calculable without arbitrary partner labels:

```
x' = b^-1 x b,
y' = a y a^-1.
```

The 30 possible local relative elements are precisely the 30 pure-imaginary/order-four elements `E={e∈2I:Re(e)=0}`.

**Exhaustive census over all 480 clock maps:**

- On E, `x→b^-1xb` is **ten disjoint 3-cycles**.
- On E, `y→aya^-1` is **six disjoint 5-cycles**.
- In both frames the canonical 30-step return is the identity: `Ad(b)^30=Ad(a)^30=1`. Thus the currently specified natural whole-loop secondary monodromy is **flat/trivial**.

This last distinction is essential. The intermediate second-order permutations are nontrivial, but nontrivial *closed-loop* holonomy needs a separate, mathematically selected transport rule; neither a change of labels nor a mixture of two coordinate frames proves it.

## H2-02. Mixed relative-frame actions: 60-element group

Act on the same finite 30-element E with the two permutations

```
L(x)=b^-1 x b,        R(x)=a x a^-1.
```

All 480 generator pairs generate a **60-element permutation group**, transitive on E. Abstractly it realizes the icosahedral rotation group `A5=2I/{±1}`: conjugation eliminates the central sign, and the order-three and order-five images cannot lie together in a proper subgroup of A5.

The ordered mixed product `L∘R` has these exact cycle signatures over all 480 pairs:

| Type on E | Generator pairs |
|---|---:|
| six 5-cycles (order 5) | 240 |
| ten 3-cycles (order 3) | 120 |
| two fixed elements + fourteen 2-cycles (order 2) | 120 |

The commutator `L R L^-1 R^-1` has:
- ten 3-cycles for 240 pairs;
- six 5-cycles for 240 pairs;
- **no identity commutator** among the 480 pairs.

These are **real noncommuting mathematical operators on E**. A dynamical interpretation of interleaved L/R actions requires specifying how the two frames are compared; without that rule, treat the commutators as a candidate second-order interaction algebra rather than a measured perturbation.

## H3-01. Ordered pair scope: 900 secondary configurations, 16 orbitals

The action of the 60-element generated group on `E×E` (30×30=900 ordered pairs) gives exactly **16 orbit classes**:

- two orbits of size 30: identical elements, and antipodal elements;
- fourteen orbits of size 60.

The pair inner product distinguishes only **nine exact values**. The two 30-element classes have distinct extreme overlaps; each of the seven remaining overlap values comprises **two different 60-element orbits**. Therefore pairwise scalar/Gram overlap does **not** distinguish the full ordered relative configuration under proper icosahedral conjugation.

This is a concrete orientation-sensitive refinement of the 30-neighborhood's pair geometry. It is *not* a new measurement variable until a native registration/readout map is defined.

Under component-wise quaternion inversion of both pure imaginary elements `(x,y)→(-x,-y)`, 12 of the 16 orbit classes are exchanged and four are fixed. Exchanging pair order `(x,y)→(y,x)` exchanges eight classes and fixes eight. This demonstrates that inverse and pair reversal act differently on the higher-order classes.

## H2-03. H5/H6 ring inventory at each secondary vertex

Inside 2I are 24 elements of order five, generating **six distinct order-five cyclic subgroups**, and 20 elements of order six, generating **ten distinct order-six cyclic subgroups**.

Hence **every vertex belongs to six distinct 5-rings and ten distinct 6-rings on each coset side**; fixing the subgroup and allowing all cosets yields:

| Native cyclic family | Subgroups | Distinct left cosets | Distinct right cosets | Rings through each vertex, per side |
|---|---:|---:|---:|---:|
| h5 | 6 | 144 | 144 | 6 |
| h6 | 10 | 200 | 200 | 10 |

Thus it is mathematically restrictive to designate a unique h6 service and h5 pentagonal circuit for an orthogonal partner without a further orientation/selector. This census alone considerably expands the catalog of possible second-order loop interactions.

## H2-04. Orthogonal neighborhood overlap on primary steps

For every generator pair, the 120 primary tick transitions exhibit exactly this distribution of intersections:

| `|O(q)∩O(C(q))|` | Primary transitions |
|---:|---:|
| 4 | 30 |
| 6 | 30 |
| 10 | 60 |

This exact signature was unchanged in all **480** generator-pair sweeps. Along the four primary h30 loops it describes nonuniform overlap of the secondary neighborhoods; it is a directly observable combinatorial change, independent of how the 30 partners are numbered. The size changes do not, by themselves, supply a canonical matching for the shared partners.

## HS-01. Golden Galois shadow: exact 216-element union

Define the coefficient-field involution `σ(φ)=1−φ` and apply it separately to all four coordinates of each quaternion `q∈V`. This is **not** quaternion inversion or pair reversal; it preserves multiplication as a field automorphism.

Put `V^σ={σ(q):q∈V}`. Exact enumeration gives

```
|V|=120, |V^σ|=120,
|V ∩ V^σ|=24, |V ∪ V^σ|=216.
```

The intersection is a 24-element subgroup (the binary tetrahedral group in this coordinate embedding), with order census `1:1, 2:1, 3:8, 4:6, 6:8`. The two 30-element pure imaginary/orthogonal sets intersect in **six** elements; 54 are present in their union.

Each of the **1920 h30 loops** of the original carrier contains exactly **six** members of the shared 24-element subgroup, for *every* of the 480 generator choices. At each shared vertex, the original and shadow orthogonal neighborhoods have 30 elements each and exactly six in common.

**Important finer result:** six shared seats need not be equally spaced. Across the 1920 loops their sorted circular gap patterns are:

| Cyclic gap multiset | Loop count |
|---|---:|
| (5,5,5,5,5,5) | 768 |
| (2,2,2,2,11,11) | 288 |
| (1,1,1,1,13,13) | 288 |
| (4,4,4,4,7,7) | 288 |
| (1,1,7,7,7,7) | 288 |

All 480 clock choices and 1920 loops were enumerated; the counts add to 1920. The 216-element union is a mathematical fact, **not an identification with any physical 216-plate implementation**.

## Important distinctions before higher-order claims

1. **Whole-loop canonical monodromy:** identity for both naturally transported local frames after 30 steps.
2. **Intermediate relative permutations:** nonidentity order-three and order-five actions, with noncommuting mixed compositions.
3. **Second-order overlap geometry:** changes through the exact 4/6/10 common-partner distribution, even while transported frames are periodic.
4. **Higher-order ordered-pair orbitals:** 16 classes versus nine Gram values.
5. **Inverse vs Galois shadow:** separate involutions; their composition and action on shared and nonshared h5/h6 rings require further work.
6. **Loop-family completeness:** this census exhausts the order-5 × order-6 h30 family and its 30 orthogonal partners; it does **not** exhaust every closed path, longer nested word, alternative admissible transport, or all third- and higher-order loop operators.

## Next mathematically precise tests

- Rebuild *induced h5/h6 ring transport* as an operator on full loop objects, not just their nodes; classify return, intersection, stabilizer and word action.
- Test Galois-shadow mapping on each h30, h6 and h5 cycle and on the 24 shared subgroup, with orientation-preserving and inversion choices separated.
- Enumerate higher-order words in the generators and return maps modulo the exact 60-element group; classify primitive loops, commutators, inverse pairs and conjugacy.
- Investigate third-order triples of E (27,000 configurations) by orbit/stabilizer analysis; test whether the 16 pair orbitals determine triple structure.
- Treat a nontrivial *closed primary-loop secondary holonomy* as unproven until a transport criterion yields a return map not gauge-equivalent to identity.

## Reproduction witness

The accompanying standard-library Python files `native_icosian_exact.py`, `test_h30_second_order.py`, `test_higher_order_pair_orbits.py` and `test_galois_shadow.py` and their actual execution logs reside in the session archive `holonomy_second_order_2026-11-10.zip`. Exact coefficients are integer pairs with `φ²=φ+1`; the /2 in the coordinate recipe is the original 600-cell definition, never an imposed fit. No claim is based on visual interpretation.
