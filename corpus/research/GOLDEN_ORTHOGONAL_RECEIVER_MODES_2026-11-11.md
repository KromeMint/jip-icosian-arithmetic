# Golden orthogonal sum/difference modes at every adjacent-pair receiver
**Research addition, 2026-11-11; exact geometry, proposed field interpretation kept distinct**

## Theorem: the local symmetric/antisymmetric receiver split is golden

Let `q,r,x` be any three mutually adjacent vertices in the 600-cell; interpret `q` and `r` as two source vertices, `x` as one common receiver. Their unit quaternion coordinates regarded as real unit 4-vectors satisfy `q·r=q·x=r·x=c=φ/2`.

Define the unit arrival tangents at receiver `x`:
```text
u=(cx-q)/sqrt(1-c²),   v=(cx-r)/sqrt(1-c²).
```
Then `u·v=c/(1+c)=1/√5`. Let `S=u+v` and `D=u-v`.

1. `S·D=||u||²-||v||²=0`: the symmetric and antisymmetric arrival modes are **exactly orthogonal**.
2. `||S||²=2+2/√5`, `||D||²=2-2/√5`.
3. `||S||/||D||=sqrt((√5+1)/(√5-1))=φ`. This is *amplitude* golden proportionality.
4. `||S||²+||D||²=4`; the normalized squared magnitude shares are `p+=(1+1/√5)/2=φ²/(φ+2)` and `p-=(1-1/√5)/2=1/(φ+2)`. Thus `p++p-=1` and `p+/p-=φ²`.
5. The exact radicals can be written `||S||=2φ/sqrt(φ+2)`, `||D||=2/sqrt(φ+2)`. Consequently `||S||||D||=4/√5`.
6. The decimal the investigator noticed, `1.752763840942...`, equals `||S||+||D||-1` numerically; the natural intrinsic quantity here is `||S||+||D||=2.752763840942...`, with the extra subtraction of 1 requiring independent physical justification.

**Derivation:** direct expansion of dot products followed by `φ²=φ+1`. In particular the normalized mode ratio squared is `(1+1/√5)/(1-1/√5)=(3+√5)/2=φ²`. Orthogonality follows from `(u+v)·(u-v)=u·u-v·v=0`, with no appeal to a material field equation.

## Exhaustive computational witness
Reconstructed the 120 vertices from four coordinate families (8 axes; 16 half-vertices; 96 golden even permutations), formed all adjacency pairs at `q·r=φ/2`, and iterated each common receiver:
- All **720** undirected nearest-neighbor edges.
- Exactly five common receiving vertices per edge, i.e. **3,600** receiver incidences.
- All 3,600 computed tangent dot products differ from `1/√5` by less than `1e-10`; **zero exceptions**.
This is a floating-coordinate numerical regression of an independently provided exact algebraic theorem, not a claim of symbolic floating-point arithmetic.

## Interpretation boundary
These statements describe unit tangent vectors at *the same receiver* on the standard round 3-sphere realization of the 600-cell. They do not prove actual native frustration, a power/energy observable, a propagating force, the five-hop folding law, or a physical up/down cancellation. Those require a specified native vector/connection transport law. Orthogonal decomposition is available geometrically; calling it an actual even/odd dynamical eigenmode requires that the field operator preserves it.

For equal magnitude scalar share `w=ε/10`, the hypothetical received vectors are `wS` and `wD`, and their amplitude ratio remains `φ`. If energy is quadratic and identically normalized in these modes, the energy ratio is `φ²`. Neither assumption is imposed here.

## Connection with earlier five-nest offset experiment
The `S,D` decomposition at shared triangle receivers is independent of the co-moving ternary clock sample exchange `J(k,j)=U_kD_j-U_jD_k`, whose phase cancellation follows from order-3 conjugation. They can be compared once the native causal/scale transport law explicitly maps received field values to temporal registration. Do not equate the two different definitions of `U/D` solely on similar naming.
