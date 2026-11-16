# Native 24-cell subsystems: a 9 × 4 × 3 × 2 coordinate tower, 49 overlapping tops, and 160 original/shadow bridges

**Research extension — 2026-11-10.** **Scope:** exact golden-quaternion group incidence, finite String operators, and an arithmetic schedule suitable for later IAM benchmarking. This supplements, rather than redefines, the 600-cell mathematics and existing icosian hardware.

## 1. Historical input versus new derivations

The accepted foundation is the unit icosian group \(G=2I\) of cardinality 120, rational binary tetrahedral subgroup \(K=2T\) of cardinality 24, five conjugate 2T subgroups, 25 inscribed 24-cell *supports*, ten disjoint five-cell partitions, and \(G\cap\sigma(G)=K\) in the golden-shadow embedding. The classical 25-cell/ten-partition geometry is not claimed as a discovery. All vertices use the original doubled golden-quaternion integer coefficients \(a+b\varphi\), \(\varphi^2=\varphi+1\). \(\sigma\) acts coefficientwise as \(\varphi\mapsto1-\varphi\). Never collapse Galois, quaternion inverse, antipode, and plate transport into one operation.

The extension derives: an explicit reversible 216-state mixed-radix coset address; a four-by-four incidence of core hexagonal gates; exact cross-carrier original/shadow bridge counts; the whole 49-support integer spectrum and annihilator; a constructive six-gate arithmetic schedule; and exact address maps for Galois, antipode, and quaternion inversion.

## 2. Coset address / physical storage versus observable overlaps

Choose any cyclic order-six subgroup \(H\cong C_6\subset K\) and its central order-two subgroup \(Z=\{1,-1\}\subset H\). The subgroup tower is

\[
G=2I\supset K=2T\supset H=C_6\supset Z=C_2\supset\{1\},\qquad
120=5\cdot4\cdot3\cdot2.
\]

Choose a fixed *left* coset section at each level. Every \(g\in G\) has a unique expression
\[
g=r_b\,s_j\,t_k\,z_\epsilon,
\qquad b\in\{0,\ldots,4\},\ j\in\{0,\ldots,3\},\ k\in\{0,1,2\},\ \epsilon\in\{0,1\},
\]
with chosen \(r_b\) representing \(G/K\), \(s_j\) representing \(K/H\), \(t_k\) representing \(H/Z\), and \(z_0=1,z_1=-1\). This is a *unique transversal coordinate*, **not** a direct-product group law. Carries and noncommuting multiplications cannot be removed by relabeling.

For \(G\cup\sigma(G)\), take the shared core \(K\), four other original left \(K\)-cosets and four golden-shadow left \(K\)-cosets. These are **nine disjoint 24-vertex blocks**, not nine copies of the full group:
\[
216=\underbrace{9}_{\mathrm{K\ block\ /original\ /shadow}}
\underbrace{\cdot4}_{K/C_6}
\underbrace{\cdot3}_{C_6/C_2}
\underbrace{\cdot2}_{C_2/\{1\}}.
\]

The attached `subsystem_addresses_216.csv` gives every bijective address and exact eight integer coordinates of its doubled golden quaternion. The 49 inscribed 24-cell supports are *overlapping readout or computational views*, not 49 independent memory banks. The above 216 addresses are full-state faithful; any 49 aggregate readouts alone are not.

## 3. The shared core is a second, nested 4 × 4 geometry

Let the original 25 24-cell supports be \(C_{ij}\) for \(i,j\in\{0,\ldots,4\}\). Relabel the shared core as \(C_{00}=K\). Then its 16 nonempty six-vertex intersections with other 24-cells are
\[
U_{ij}=K\cap C_{ij},\qquad 1\le i,j\le4,\qquad |U_{ij}|=6.
\]
Each is a coset of a cyclic order-six group inside \(K\), hence has a closed basepoint-relative torsor structure. The overlap is **exactly**
\[
|U_{ij}\cap U_{k\ell}|=
\begin{cases}6&(i,j)=(k,\ell),\\0&i=k\text{ or }j=\ell\text{, but not both},\\2&i\ne k,\ j\ne\ell.
\end{cases}
\]
Each of the 24 core vertices is in exactly four of the 16 gates. Every two-vertex nonempty gate intersection is an antipodal pair \(\{q,-q\}\). The sixteen gates admit eight partitions of the core into four disjoint hexagons (four rows and four columns).

Define \(U\in\{0,1\}^{16\times24}\) as hexagon/core incidence, and \(H_6=UU^{\mathsf T}\). Then, with \(D_4=J_4-I_4\),
\[
H_6=6I_{16}+2(D_4\otimes D_4).
\]
The eigenvalues of \(D_4\) are \(3\) (once) and \(-1\) (three times); therefore
\[
\boxed{\operatorname{spec}(H_6)=\{24^{(1)},8^{(9)},0^{(6)}\}},\qquad
\boxed{H_6(H_6-8I)(H_6-24I)=0}.
\]
This is an exact three-stage comparative annihilator for Strings advanced by \(H_6\); it is not the minimal recurrence of every initial String.

The subgroup tower ends in a **three-way quotient** \(C_6/C_2\cong C_3\) and a binary central lift, but the 4×4 gate grid does *not* automatically extend to a nondegenerate 3×3 double-coset grid: \(C_6\) is abelian, so its left/right coset partitions coincide. This is a meaningful non-extension, not a missing orientation.

## 4. Exact original/shadow bridge topology

Write \(D_{ij}=\sigma(C_{ij})\). Because \(\sigma\) fixes all 24 rational core vertices pointwise, \(D_{00}=K\) and \(D_{ij}\cap K=U_{ij}\) for \(i,j>0\). No original-only vertex equals a shadow-only vertex, so all cross-sheet shared vertices are in \(K\).

For the 24 original-only supports and 24 shadow-only supports, their pairwise intersections have census

| Intersection | Pairs | Structure |
|---:|---:|---|
| 0 | 416 | no shared core node |
| 2 | 144 | central antipodal pair |
| 6 | 16 | matched six-vertex \(C_6\) gate |
| **total** | **576** | \(24\times24\) cross-support comparisons |

The 16 intersections of size six pair corresponding original and shadow \(U_{ij}\) gates. For both off-core indices \((i,j),(k,\ell)>0\), the cross intersection is size six if the indices match, zero if they share exactly one row/column coordinate, and two if both coordinates differ. The eight original cells with zero core intersection cannot directly share vertices with *any* shadow support (and conversely for the eight shadow cells).

Including the core support, all 49 distinct 24-cells have 1,176 unordered pairs: 616 disjoint, 144 of size two, and 416 of size six. Each outer vertex belongs to five supports, each core vertex to nine:
\[
192\cdot5+24\cdot9=49\cdot24=1176.
\]
There are exactly **160 nonempty cross-original/shadow pairs between the 24+24 outer supports**. They are incidence connections, not a physical energy coupling or a claim of edge-adjacency in the original 600-cell.

## 5. Every 24-cell is a closed local arithmetic *torsor*

A translated 24-cell \(C=gK\) is generally not a subgroup with global identity 1. But choose any \(u\in C\) and define
\[
\boxed{x\star_u y=xu^{-1}y\quad(x,y\in C)}.
\]
If \(x=gh_x,u=gh_u,y=gh_y\) with \(h_i\in K\), then \(x\star_u y=g(h_xh_u^{-1}h_y)\in C\). So \(\star_u\) is associative on \(C\), with identity \(u\) and inverse \(x^{(-1,u)}=ux^{-1}u\). The same calculation works on a right coset. It is the exact local 2T group law in a chosen frame.

At six-vertex overlaps the same construction closes as a local \(C_6\) torsor; at antipodal-pair overlaps it closes as \(C_2\). **Cross-support composition requires an explicit basepoint/transport map**: the operation \(\star_u\) for one cell is not automatically the operation for another cell. Nontrivial loop holonomy cannot be asserted without a specified composition of those transitions.

The full closure witness checked 25×24³=345,600 translated 24-cell triples; the 200 ordinary 600-cell six-vertex overlap supports were separately verified to be cyclic-six cosets.

## 6. Full 49-configuration comparative String operator

Let \(B\in\{0,1\}^{49\times216}\) indicate 24-cell membership, one row per distinct original/shadow 24-cell and one column per unique 216 vertex. Define
\[
H_{49}=BB^{\mathsf T},\quad (H_{49})_{cd}=|C_c\cap C_d|.
\]
Its block values are determined **entirely** by the 5×5 24-cell and 4×4 shared-hexagon overlap laws; the separate `closed_form_verify.py` builds all 2,401 entries from these formulas and matches the direct exact-quaternion enumeration.

The exact characteristic polynomial is
\[
\boxed{
\chi_{H_{49}}(X)=X^{16}(X-22)^9(X-30)^{12}(X-38)^9(X-102)(X^2-174X+4752).
}
\]
The two quadratic roots \(87\pm3\sqrt{313}\) are real and distinct. The nonzero eigenvalues are \(22\) (nine), \(30\) (twelve), \(38\) (nine), \(102\) (one), and the two quadratic roots (one each). The rank is 33; nullity 16. The eight 5×5 row/column contrasts of the original sheet and the eight corresponding contrasts of the shadow sheet give all sixteen independent kernel directions.

Since the matrix is real symmetric, its minimal annihilator has each distinct factor only once:
\[
\boxed{p(X)=X(X-22)(X-30)(X-38)(X-102)(X^2-174X+4752)}.
\]
Every entry of \(p(H_{49})\) was checked exactly zero. Therefore for an *explicitly defined* String \(s_{n+1}=H_{49}s_n\),
\[
\boxed{p(E)s=0}.
\]
This provides a degree-seven, integer-coefficient update relation for this particular 49-channel aggregate operator; it does **not** lower every 216-node dynamic field to seven stages.

The map \(B\) has rank33, not216. It has an **183-dimensional kernel** on arbitrary 216-node scalar data. In particular all 108 antipodally odd directions lie in its kernel because every 24-cell support contains \(q\) and \(-q\) together. A quotient or aggregate-only readout cannot reconstruct the original signed carrier state. Store the full native residues/sign-lifts or demonstrate a constraint that makes them unnecessary.

## 7. A measured mathematical schedule — not yet measured silicon

One full read of all 49 subsystem sums can be computed two exact ways:

1. **Direct:** independently sum 24 scalar values for each 24-cell: \(49\times23=1127\) binary scalar additions.
2. **Gate-cache:** there are sixteen distinct six-vertex gates per each of nine storage blocks (144 total). Compute their sums with \(144\times5=720\) additions. Every one of the 49 24-cell supports is then the disjoint union of **four** cached six-vertex supports, hence add those four partial sums with \(49\times3=147\) additions: **867 total**.

The fully decomposed schedule saves \(1127-867=260\) additions (approximately 23.1% of this *specific* scalar-add count). For golden-pair payloads this counts one pair-wise addition as a logical operation; physical lane additions, width growth, pipeline registers, fanout and routing are **not** included.

A delta update at one vertex touches five aggregates for an outer vertex, nine for a shared-core vertex. The scripts verify direct versus cached golden-pair sums across 25 deterministic fields and 500 single-node injection deltas. Cached gates cost intermediate storage, and an update-to-all-caches schedule can be different from a direct aggregate delta schedule. The arithmetic count alone is not evidence of a routed performance or area win.

## 8. Exact transport rules on the new address

Write the 216 native state address as \((b,j,k,\epsilon)\), where \(b=0\) denotes the 24-node shared core, \(b=1,\ldots,4\) the four original outer blocks and \(b=5,\ldots,8\) their Galois shadows. Section representatives for shadow blocks are \(\sigma(r_b)\) and all internal \(K\) factors are rational.

- **Antipode:** \((b,j,k,\epsilon)\mapsto(b,j,k,\epsilon\oplus1)\); all 216 exact comparisons pass.
- **Golden shadow:** \((0,j,k,\epsilon)\mapsto(0,j,k,\epsilon)\), and \((b,j,k,\epsilon)\mapsto(b\pm4,j,k,\epsilon)\) for four corresponding original/shadow outer blocks. This is an address map; how payload values are transformed must be explicitly specified. All 216 tests pass.
- **Quaternion inversion:** the core stays in the core. Every outer source block maps into **four** six-node sets in the four outer destination blocks of the **same side**, because inversion changes a left \(K\)-coset to a right \(K\)-coset, and \(K\) is not normal in \(G\). No simple one-block inverse swap exists. All 216 inverse addresses pass.

Inversion and Galois commute as maps; neither equals the antipodal operation. A specific 1080-tick clock successor, angular orientation, or H12/H24 phase lift has not been derived by these tests.

## 9. Status ledger

**Proved (finite group identities plus complete integer checks):** coset tower and address bijection; original/shadow 49 overlaps; 16 core hexagonal gates and their 4×4 law; translated 2T/C6/C2 torsors; 49×49 spectral polynomial; antipode/Galois/inverse address transforms; exact gate-cache arithmetic equivalence.

**Independently checked by a second combinatorial implementation:** the 49×49 overlap matrix, degree-seven annihilator, and 16×16 gate polynomial. The exact vertex generator comes from the previous 24-cell research package; the new test scripts are not claimed to be a second independently written quaternion generator.

**Architectural proposals, not benchmarks:** nine block-native storage units, 144 optional gate caches, fanout-limited delta injection, and selectable full/aggregate/odd-sign readouts. Compare these against the existing RTL with identical payloads, bit widths, clock and mapping constraints before asserting an optimization.

**Open:** identifying the actual historical four h30 clocks, 1080-tick ordered transport, genuine physical field equation, cross-gate nontrivial loop monodromy, storage/speed/power savings, and whether selected 49 aggregate operations suffice for real model workloads.

**Disproved naive shortcuts:** each 24-cell support is not a global subgroup; 49 reads cannot reconstruct 216 unconstrained states; Galois ≠ quaternion inverse; inversion is not a simple block swap; a 3×3 hexagon coset grid does not follow from an abelian C6 subgroup; and a count of shared vertices is not automatically a physical interaction.

## 10. Reproduction

Run under Python 3, with SymPy for independent exact characteristic-polynomial evaluation:

```bash
python icosian_24cell_grid_2026-11-10/verify_24cell_grid.py
python subsystems_verify.py
python closed_form_verify.py
python schedule_verify.py
python transport_verify.py
```

All arithmetic on the carrier is exact integer-golden coefficients; no approximation to \(\varphi\) or imported physical constants. The output CSVs give the full 216-coordinate address table, 49 cell memberships, cross-sheet bridge table, and exact two incidence Grams. **The CSV node indexing is the canonical sorted doubled-quaternion indexing used by these scripts, not Hailo's historical 1–120 label map.** Align them by complete quaternion value before applying to carrier RTL.