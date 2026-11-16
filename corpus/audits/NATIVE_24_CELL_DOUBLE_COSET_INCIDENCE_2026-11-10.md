# A 24-cell inside every 600-cell: five 2T subgroups, 25 inscribed cells, and a native double-coset String top

**General Icosian Compute / Mathematics research, 2026-11-10.** Status: **proved algebraically and independently checked by exhaustive exact integer-golden quaternion computation**. This chapter adds a specific exact incidence/String operator to an established classical 600-cell/24-cell configuration. **The basic geometry (25 inscribed 24-cells and ten five-cell partitions) is known**; see Denney et al., *The Geometry of H4 Polytopes* (arXiv:1912.06156), and historical work discussed by Coxeter. It is not newly discovered geometry. No physical field or native four-clock law is asserted.

## 1. Which subgroups can themselves be 2I?

Let \(G=2I\) be the 120-element group of unit golden quaternions constituting the 600-cell's vertices. By subgroup cardinality, an inclusion \(2I\le G\) of order 120 can only be equality. There is **no distinct proper 2I subgroup** of a single 2I.

There are, however, five order-24 subgroups \(T_0,\ldots,T_4\) each isomorphic to the binary tetrahedral group \(2T\). Each of these is an inscribed **24-cell**. They are subgroups closed under quaternion multiplication; do not confuse them with *all* the inscribed 24-cell cosets.

The native carrier is constructed using \(\varphi^2=\varphi+1\) with doubled exact integer-golden coefficients for each quaternion component. The rational-coordinate subgroup

\[
K=\{(\pm1,0,0,0)\text{ and coordinate permutations}\}\cup
\{(\pm\tfrac12,\pm\tfrac12,\pm\tfrac12,\pm\tfrac12)\}
\]

has \(8+16=24\) elements. Exact multiplication closes in \(K\), and its order-four subgroup \(Q_8\), together with an order-three generator, gives \(K\cong Q_8\rtimes C_3\cong2T\). Its complete conjugation orbit under \(G\) consists of five order-24 subgroups; the earlier complete subgroup-lattice audit independently excluded additional order-24 subgroups. For distinct \(i,k\), each \(T_i\cap T_k\) is cyclic of order six; the ten intersections are distinct and correspond to our H12 incidence edges.

## 2. A canonical 5 × 5 set of 24-cell supports

Define the **actual vertex subset**

\[
\boxed{C_{ij}=\{g\in G:gT_ig^{-1}=T_j\}},\quad i,j\in\{0,1,2,3,4\}.
\]

Because the conjugation action is transitive and \(N_G(T_i)=T_i\), a chosen representative \(g_{ij}\) satisfying \(g_{ij}T_ig_{ij}^{-1}=T_j\) gives

\[
C_{ij}=g_{ij}T_i=T_jg_{ij},\qquad |C_{ij}|=24.
\]

**Derivation of both coset equalities.** If \(g\) has the same conjugation image as \(g_{ij}\), then \(g_{ij}^{-1}g\in N_G(T_i)=T_i\), so \(g\in g_{ij}T_i\). Equivalently \(gg_{ij}^{-1}\in N_G(T_j)=T_j\), giving \(g\in T_jg_{ij}\). A translate of any 2T vertex set by a unit quaternion is a congruent regular 24-cell. Hence every \(C_{ij}\) is an inscribed 24-cell.

Holding \(i\) fixed, the five left cosets \(C_{i0},\dots,C_{i4}\) partition all 120 vertices. Holding \(j\) fixed, the five right cosets \(C_{0j},\dots,C_{4j}\) partition all 120 vertices. All 25 subsets are distinct. These are five **left** and five **right** partitions, not 25 subgroups or 25 different 600-cells.

The array has exactly **ten** ways to select five mutually disjoint cells covering all 120 vertices: its five rows and five columns. For completeness, if five different array positions are pairwise in the same row or column, once two lie in one row any further position disjoint from both must lie in that row, or all five lie in one column. Thus no other five-position partition exists within these 25 supports. Exhaustive inspection of all \(\binom{25}{5}=53{,}130\) five-subset candidates independently returns exactly ten.

## 3. The 600-cell as antipodal lifts of even permutation addresses

For each native vertex \(g\in2I\), conjugation permutes the five 2T subgroups:

\[
\pi_g(i)=j\quad\Longleftrightarrow\quad g\in C_{ij}.
\]

Thus every \(g\) selects **exactly five cells**, with one selected in each row and each column: a five-by-five permutation matrix. The complete 120-element conjugation action has image \(A_5\) of order 60 and kernel \(\{1,-1\}\) of order two. The explicit exact finite check confirms all 60 even permutations occur, each precisely twice, and that antipodal \(g,-g\) have identical addresses.

\[
\boxed{2I/\{\pm1\}\cong A_5,\qquad 120=60\times2.}
\]

**Information boundary:** a five-position incidence address labels the quotient state; it **does not** recover whether the quaternion is \(g\) or \(-g\). A faithful full-carrier address requires retaining a central spinor-lift bit or equivalent information. The address labels may be chosen so that their permutations are even; a different relabeling of rows or columns can exchange parity convention without changing the group.

## 4. Full overlaps, hexagons, and native adjacency distinction

The five-position constraint has an exact overlap law:

\[
\boxed{|C_{ij}\cap C_{kl}|=\begin{cases}
24,&i=k\text{ and }j=l,\\
0,&\text{exactly one of }i=k,\ j=l\text{ holds},\\
6,&i\ne k\text{ and }j\ne l.
\end{cases}}
\]

**Independent combinatorial proof.** One condition \(\pi(i)=j\) has \(4!/2=12\) even permutations and therefore 24 icosian lifts. Two conditions on the same input with different outputs, or on different inputs with the same output, are impossible. For distinct inputs and outputs, the remaining three input/output labels can be bijected in \(3!=6\) ways, of which three have the required parity. Their two antipodal lifts yield six common quaternion vertices.

There are exactly 100 disjoint unordered pairs of 24-cells (50 sharing a row and 50 sharing a column) and 200 unordered pairs sharing six vertices. Every six-vertex intersection is a left coset of an order-six subgroup and its 24-cell adjacency graph forms a six-edge regular hexagon. This was checked directly for all 200 intersecting pairs with exact golden dot products.

A unit 24-cell has **eight** nearest neighbors per vertex, those whose real inner product is \(1/2\), giving 96 edges per 24-cell. In the enclosing unit 600-cell, nearest neighbors instead have inner product \(\varphi/2\). Hence a 24-cell edge is **not** a 600-cell edge. The exhaustive 600-cell shortest-path census identifies each such pair as a two-hop connection with exactly three shortest routes. The 25 cells contribute \(25\cdot96=2{,}400\) cell-edge incidences; these cover exactly 1,200 different two-hop pairs, **each belonging to exactly two 24-cells**. All pairwise results passed the exact full enumeration.

The graph of **disjointness between 24-cells** is the 5×5 rook graph: 25 vertices, degree eight, each adjacent pair has three common disjointness-neighbors and each nonadjacent pair has two. Its exact parameters are \((25,8,3,2)\).

## 5. A division-free 25-register 24-cell comparative top

Define the native incidence operator \(B\) by

\[
B\in\{0,1\}^{25\times120},\qquad
B_{(i,j),g}=[g\in C_{ij}],
\]

with the indicator bracket equal to 1 when true and 0 otherwise. For a 120-entry String \(x\) over the golden ring or compatible additive module, \(Bx\) is its 25-entry String of 24-cell aggregate sums. **This definition is arithmetic over the already chosen carrier geometry, not a physical energy or magnitude law.** Every column has exactly five ones and every row exactly 24 ones.

Its 25-register two-step operator is \(H=BB^{\mathsf T}\). From the overlap theorem,

\[
\boxed{H=24I_{25}+6\bigl((J_5-I_5)\otimes(J_5-I_5)\bigr).}
\]

Let \(D=J_5-I_5\). On the one-dimensional constant strings, \(D\) has eigenvalue 4. On the four-dimensional zero-sum strings, \(D\) has eigenvalue \(-1\). Therefore \(D\otimes D\) has eigenvalues \(16\) (once), \(-4\) (eight times), \(1\) (sixteen times). We conclude the exact spectrum

| Eigenvalue of \(H\) | Multiplicity |
|---|---:|
| \(120=24+6(16)\) | 1 |
| \(0=24+6(-4)\) | 8 |
| \(30=24+6(1)\) | 16 |

Thus \(\operatorname{rank}_{\mathbb Q(\varphi)}H=17\) and its kernel dimension is eight. The null directions include the exact zero-sum row and column partition contrasts: the total aggregate of any complete row or column is the same all-carrier sum. (These give eight independent rational/golden directions; no assertion about a particular integral-kernel basis is needed.)

Since \(H\) is diagonalizable with these three eigenvalues, we have the universally valid exact matrix identity

\[
\boxed{H(H-30I)(H-120I)=0.}
\]

This is also independently verified by exact integer matrix multiplication across every entry. For a specifically defined native comparative String \(s_{n+1}=Hs_n\), the **third-order terminator relation** is

\[
\boxed{s_{n+3}-150s_{n+2}+3600s_{n+1}=0.}
\]

The stated relation is an annihilator, not a claim of minimum recurrence order for every possible initial state. For instance, kernel data immediately map to zero, and constant-mode data require only the one-stage rule \(s_{n+1}=120s_n\).

### The complementary 120-register pair observation

\((B^{\mathsf T}B)_{g,h}\) counts the number of inscribed 24-cells containing both \(g,h\). Exactly:

\[
(B^{\mathsf T}B)_{g,h}=\begin{cases}
5,&\langle g,h\rangle\in\{1,-1\},\\
2,&\langle g,h\rangle\in\{1/2,-1/2\},\\
1,&\langle g,h\rangle=0,\\
0,&\text{otherwise}.
\end{cases}
\]

This follows from the 24-cell scalar inner-product census and the fact that each 600-cell vertex is in five 24-cells. All \(120^2=14{,}400\) ordered pairs were checked, including the four irrational golden classes where the result is zero. Consequently this native incidence Gram operator is a class function and is expressible inside our previously verified nine-class central operator algebra. There is no need to guess a new physical coupling parameter.

## 6. Original and golden-shadow 600-cells: the 49-cell union

Let \(G^\sigma=\sigma(G)\) be the golden-conjugate 120-element icosian group. This is a **different 2I realization in the ambient quaternion algebra**, not a proper 2I subgroup of the original \(G\). Because rational quaternion coordinates are fixed by \(\sigma\),

\[
G\cap G^\sigma=K\cong2T,
\qquad|G\cup G^\sigma|=120+120-24=216.
\]

Each copy contains 25 inscribed 24-cell supports. Since any 24-cell common to both would lie entirely within the 24-vertex intersection \(K\), and all 24-cell supports have 24 vertices, the **only common 24-cell is \(K\)**. Thus the union has

\[
\boxed{25+25-1=49\text{ distinct inscribed 24-cell supports}.}
\]

An original-only or shadow-only vertex lies in five supports; each of the 24 shared core vertices lies in nine (five original plus five shadow minus their common \(K\)). The exact incidence double count checks:

\[
\boxed{192\cdot5+24\cdot9=49\cdot24=1176.}
\]

This is different from a **disjoint nine-part, 216=9×24 partition** using left cosets of the shared \(K\) in both 120-groups. The 49 supports are overlapping; the nine-part partition is disjoint.

Quaternion inversion is also a different matter: \(G^{-1}=G\) as a vertex *set*, so an inverse-labelled original plate does not constitute a third distinct embedded group just by inversion. Golden conjugation, antipodal negation and quaternion inversion remain separately defined.

## 7. Provenance, negative controls, and limits

- The classical 25-cell/ten-tiling/5×5 geometry is documented externally in Denney et al. (2019/2020), *The Geometry of H4 Polytopes*, https://arxiv.org/abs/1912.06156. The present computation is a **native exact reconstruction** and a specific comparative-String/operator treatment, not a priority claim.
- A complete standard-library verification script and deterministic stdout are attached to this chapter's proof package. It generates the 120 exact doubled-golden vertices, multiplication table, rational \(K\), five conjugates, all 25 left/right coset supports, all ten partitions, all 60 double-lifted even permutation addresses, all 300 cell pair intersections, and all 1,200 inscribed cell edges. It verifies both 25-register and 120-register incidence matrix identities, plus the 216/49 Galois-shadow construction.
- **Negative control 1:** five different conjugate \(2T\) subgroups all contain identity and do **not** partition the carrier; five cosets of one fixed subgroup do.
- **Negative control 2:** the 25 inscribed 24-cells are **not** all subgroups. Exactly five contain identity as subgroups; the other 20 are coset translates without a shared identity or an intrinsic group law based at 1.
- **Negative control 3:** the 25-register matrix has eight exact null directions, so the 25 aggregate values do not reconstruct arbitrary 120-node carrier data; nor does the 60-position permutation address distinguish \(g\) from \(-g\).
- **Negative control 4:** 24-cell internal edges are not 600-cell nearest-neighbor edges.
- **Research boundary:** this does **not** define the user's complete four native h30 clocks, identify a physical charge or field, or demonstrate a resource/power win on silicon. The next admissible task is to transport these actual coset partitions under a separately defined native clock and compare full-state returns, aggregate returns and central-sign-lift returns.