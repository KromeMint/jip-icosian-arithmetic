# The 18 shadow-clock disagreements resolve into three more H6 agreement classes

**2026-11-11 — exact independent algebraic audit.** This is a correction to the *classification granularity* of the earlier six-versus-eighteen seam result. There is no contradiction: six vertices have equal clock outputs, while the other eighteen have three distinct **constant** output-to-output transport relationships.

## Primary sources and provenance

Original clock constants: `KromeMint/prime-framework/Compute Model/Architecture/Emulation/rtl/golden_tick.sv`; the two-sided right-relative clock is `C(q)=g5 q g6`. Golden conjugation is `sigma(phi)=1-phi` and `C^sigma(q)=sigma(g5) q sigma(g6)` for rational Hurwitz core vertices. Previous experiment: `corpus/audits/GALOIS_RECURSION_CLOCK_AND_SIX_VERTEX_SEAM_2026-11-11.md`. Exact executable witness: `verification/galois_alternating_clock_seam_exact.py` (extended to classify all 24 by relative quaternion). An independent stdlib/Fraction model was executed locally and reproduced all listed identities.

## Four full H6 classes, not one agreement and eighteen unrelated failures

Let `K=2T=2I cap sigma(2I)` be the 24 Hurwitz units. Let

\[
h=\frac{1+i+j+k}{2},\qquad H_6=\langle h\rangle,\qquad h^3=-1,\quad h^6=1.
\]

There are **four disjoint right H6 cosets** in the core:
\[
K=H_6\ \sqcup\ iH_6\ \sqcup\ jH_6\ \sqcup\ kH_6.
\]

For each `q in K`, calculate the *left-acting relative output quaternion*:
\[
\boxed{R(q)=C^\sigma(q)\,\overline{C(q)}.}
\]
Both outputs are unit quaternions, so this is an exact unit-quaternion transport and
\[
C^\sigma(q)=R(q)\,C(q).
\]

**Result:** `R(q)` is constant on each of the four H6 cosets, and the four constants are all distinct.

| Input class | Size | Relative transport | Scalar part | Shadow/original output location |
|---|---:|---|---:|---|
| `H6` | 6 | `R_1` | `-1/4` | distinct, outside shared core |
| `iH6` | 6 | `R_i` | `-1/4` | distinct, outside shared core |
| `jH6` | 6 | `R_j=1` | `1` | equal, within shared core |
| `kH6` | 6 | `R_k` | `-1/4` | distinct, outside shared core |

In exact golden coordinates `(w,x,y,z)`, the three nontrivial transports are:
\[
\begin{aligned}
R_1&=\tfrac14\bigl(-1+(1-2\varphi)i+(1-2\varphi)j+(2\varphi-1)k\bigr),\\
R_i&=\tfrac14\bigl(-1+(2\varphi-1)i+(2\varphi-1)j+(2\varphi-1)k\bigr),\\
R_k&=\tfrac14\bigl(-1+(1-2\varphi)i+(2\varphi-1)j+(1-2\varphi)k\bigr).
\end{aligned}
\]
These are exactly the values of `Cs(q)*conj(C(q))` for the respective six-element cosets. They are independent of which member of each coset is selected.

### Proof that the four classes *must* have constant relative transport

Write `a=g5`, `b=g6`, `a'=sigma(a)`, `b'=sigma(b)`. Since `q in K` has rational coordinates, `sigma(q)=q` and
\[
\boxed{R(q)=a'\,q\,D\,q^{-1}\,a^{-1},\qquad
D=b'b^{-1}.}
\]

Direct exact multiplication gives
\[
\boxed{D=-\frac14+\frac{2\varphi-1}{4}(i+j+k).}
\]

Its imaginary axis is precisely `i+j+k`, the axis of `h=(1+i+j+k)/2`. Therefore `Dh=hD`. For any `u in H6`,
\[
R(qu)=a'quDu^{-1}q^{-1}a^{-1}=a'qDq^{-1}a^{-1}=R(q).
\]

This proves *analytically* that each right H6 coset is an exact agreement class **up to constant relative transport**, without needing to enumerate all six members. Exhaustive 24-element verification then shows that the four cosets have different transports.

The six strict equalities previously found are precisely the `jH6` class with `R_j=1`.

## A new five-point simplex structure in the relative transport values

All four class transports are unit quaternions, and exact multiplication yields
\[
\boxed{\operatorname{Re}(\overline{R_a}R_b)=-\frac14\qquad(a\ne b).}
\]

Thus the four values are four equally spaced points on `S^3`, completing uniquely to a **five-vertex regular 4-simplex** by setting
\[
\boxed{R_5=-(R_1+R_i+R_j+R_k).}
\]

The fifth value is also a unit quaternion and satisfies
\[
\operatorname{Re}(\overline{R_5}R_a)=-\frac14\quad\text{for each original class }a.
\]
It is the **unique completion** of that regular simplex, not a fifth transport detected on the 24 vertices.

The complete simplex has equal pairwise squared Euclidean distances `5/2`, with zero centroid. Its five-point Gram matrix has diagonal 1, off-diagonal `-1/4`, rank 4, and one zero eigenvalue.

## Second comparison direction: a transverse 3×3×2 decomposition of the disagreements

The original relative map acts on the **left** of the output:
\[
R_L(q)=C^\sigma(q)\overline{C(q)}.
\]
The equally legitimate **right-acting** relative map is
\[
R_R(q)=\overline{C(q)}C^\sigma(q),
\qquad C^\sigma(q)=C(q)R_R(q).
\]

Writing \`a=g5\`, \`b=g6\`, \`a'=sigma(a)\`, \`b'=sigma(b)\`, one has
\[
R_R(q)=b^{-1}q^{-1}E q b',\qquad E=a^{-1}a'.
\]
Exact golden multiplication gives
\[
\boxed{E=-\tfrac14+\tfrac{2\varphi-1}{4}(-i+j-k).}
\]
Thus \`E\` commutes with
\[
h'=\tfrac12(1-i+j-k)=j h j^{-1},\qquad H'_6=\langle h'\rangle.
\]
Consequently \`R_R(uq)=R_R(q)\` for every \`u in H'_6\`: it is constant on the **four left cosets** \`H6' , H6'i, H6'j, H6'k\`. Exhaustive 24-point evaluation finds four distinct values, each on six points, with \`R_R=1\` precisely on \`H6'j=jH6\`. The four right-acting relative quaternions separately have equal pairwise overlaps \`-1/4\`.

**Intersect the two classifications**. The following table is exact, with rows \`H6,iH6,jH6,kH6\` of constant \`R_L\` and columns \`H6',H6'i,H6'j,H6'k\` of constant \`R_R\`:

| | \`H6'\` | \`H6'i\` | \`H6'j\` | \`H6'k\` |
|---|---:|---:|---:|---:|
| \`H6\` | 2 | 2 | 0 | 2 |
| \`iH6\` | 2 | 2 | 0 | 2 |
| \`jH6\` | 0 | 0 | 6 | 0 |
| \`kH6\` | 2 | 2 | 0 | 2 |

Every nonzero size-two intersection is exactly an **antipodal pair** \`{q,-q}\`. Thus the eighteen strict non-agreements have nine completely classified intersections, \`18=3×3×2\`, while the six strict agreements are their own central intersection, comprising three antipodal pairs.

This provides two exact equivalence relations on the same 24 shared vertices rather than labelling the eighteen as unrelated failures. **It is not** a statement that these nine antipodal pairs are dynamical two-tick cycles. Nor is the central six assumed to be a global fixed set of the clock.

The two classifying H6 groups are conjugate, and their different imaginary axes arise directly from the opposite order of the left/right relative transport products. This is a native algebraic explanation of the transverse structure.

## Infinite-order relative quaternions: boundary of the result

For each of the three nonidentity relative quaternions, `Re(R)=-1/4`. In the usual complex 2D representation of a unit quaternion, its trace is `2Re(R)=-1/2`. If it were finite order, that trace would be an algebraic integer; a rational algebraic integer must be an integer. Contradiction. Hence each nontrivial `R_1,R_i,R_k` has **infinite multiplicative order**.

That does **not** imply that the actual 120-node or 216-node finite carrier has a dynamically admissible infinite-order clock. These relative quaternions are comparisons of distinct output maps, not yet an applied new update law. In fact for these three cosets neither output stays in the 24-coordinate shared core, while on `jH6` both outputs coincide inside it.

## Audit disposition

- Original verdict `6 agree,18 disagree` is correct **for strict output equality**.
- More refined verdict: `6+6+6+6` under **constant relative output transform**, exactly aligned with four native right-H6 cosets.
- The H6 classification follows from a centralizer identity involving the two right clock generators, not a fitted grouping.
- Relative transform values reveal an exact regular-4-simplex completion and three infinite-order ambient rotations.
- **Open physical question:** whether the current machine's actual service-fiber/clock/seam transfer implements, selects, or measures these same relative transport classes. Do not identify them with actual clock-family names until the source maps have been checked.
