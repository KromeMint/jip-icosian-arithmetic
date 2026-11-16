# Book III — Rebuilt exact icosian carrier (foundation certificate v1)

**Reconstructed 2026-11-16 from the last pre-audit commit.**
**Scope:** group and adjacency geometry only. NO blanket recertification of later field, clock, representation or physical claims.

## Definitions

Let φ satisfy φ²=φ+1, with coefficients in ℚ[φ] represented as exact integer pairs `(a,b)`. The unit quaternion carrier is the 120-element 600-cell vertex set `V⊂ℝ⁴≅ℍ`:

1. Eight axes, `(±1,0,0,0)` and coordinate permutations.
2. Sixteen half-units, `(±1,±1,±1,±1)/2`.
3. Ninety-six even coordinate permutations of `(0,±1/2,±φ/2,±(φ-1)/2)`, independent nonzero signs.

The closed carrier operation is the ordinary Hamilton quaternion product. It is not the same operation as vector-space superposition, state projection, or a linear combination of representation matrices.

## Required algebraic orientation gate

In the basis `(1,i,j,k)`, demand `ij=k`, `jk=i`, `ki=j`, `ji=-k`, `i²=j²=k²=-1`.

For inputs `a=w+xi+yj+zk`, `b=W+Xi+Yj+Zk`, the j-component is exactly

```
wY - xZ + yW + zX
```

Any purported group verifier changing that row must first pass the basis, norm, associativity, and 120×120 closure gates. The retired verifier fails this standard.

## Reconstructed exact facts

The new independent code `verification/verify_foundation_clean.py` checks:

- 120 distinct vertices, all norm one; conjugate inverse is in `V`.
- All 64 basis associativity triples and the explicit basis multiplication orientation.
- All 14,400 ordered products in `V`; group orders: `1:1, 2:1, 3:20, 4:30, 5:24, 6:20, 10:24`.
- Exactly 12 nearest neighbors per vertex (`Re(conj(a)b)=φ/2`), 720 undirected edges, and 30 orthogonal vertices per carrier vertex.
- Every basepoint has graph shells `(1,12,32,42,32,1)`, diameter five.
- Every 600-cell edge has a five-vertex link inducing a pentagonal cycle.
- Golden directed-edge recursion `(u,v)→(v,φv-u)` permutes 1,440 directed nearest-neighbor edges in 144 ten-step cycles, with five-step antipodal map.

**Gate status:** a separate exact local implementation of these checks has passed; the branch SHA-bound GitHub workflow is the acceptance gate for the committed verifier. See `REBUILD_EVIDENCE_AND_STATUS.md`.

## Intentionally NOT stamped PASS in this edition

Order-character representation tables, R29a arbiter elements, index-ordered triangle and edge holonomy, H12/H24 subgroup conjugacy, shadow and inverse transforms, 5+3/15/30 clocks, the seven-book bridges, and Hilbert/Born/field identifications. These are in the retained archived main history and will be reconstructed with independently executed evidence rather than copied PASS captions.

## Linear/higher-dimensional boundary

The finite subgroup `V=2I` is closed under Hamilton multiplication. The real span, complex regular representation and Hilbert amplitude spaces obtained from its action are **not** constrained to contain only the original 120 discrete basis labels. The carrier group and its representation algebra have distinct closure questions. Neither the historical bad j-row nor a finite-group membership test defines an intentional projection.

## Reproduction

```bash
python3 -B verification/verify_foundation_clean.py
python3 -B verification/test_mutated_j_row.py
```

An accepted run must be tied to the exact source commit and Python version. Printed PASS text unaccompanied by an actual successful exit-0 run is not evidence.
