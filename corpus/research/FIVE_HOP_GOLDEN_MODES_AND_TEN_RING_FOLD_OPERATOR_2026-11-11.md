# Five-hop fold: golden receiver modes, 3–4–5 holonomy, and ten-ring operator

Research addition — 2026-11-11. Round-three-sphere Levi-Civita parallel transport is an explicit **geometric control**, NOT a verified IAM physical or arbiter connection.

## Native adjacent receiving geometry
Let q and r be adjacent 600-cell vertices, x one of their five common neighbors, and c = phi/2 = cos(pi/5). The unit inward tangent vectors at x are u=(c*x-q)/sqrt(1-c²) and v=(c*x-r)/sqrt(1-c²). Their dot product is exactly 1/sqrt(5). The normalized even and odd modes S=(u+v)/||u+v|| and D=(u-v)/||u-v|| are orthogonal, and their unnormalized amplitude ratio is phi.

## Antipodal fold map, and its scope
Choose a nearest-neighbor unit tangent axis a at x. Following its great semicircle for five edges to -x, Levi-Civita parallel transport, followed by identification through the derivative of the antipodal map (-Id), yields the linear tangent map

    F_a(w)=2(a·w)a-w = (2aa^T-I_3)w.

It is a half-turn about a, isometric, determinant +1, and an involution F_a²=I. It does not imply IAM field dynamics.

## Three families of four fold axes
Each adjacent edge q-r has five receivers x, and each receiver has twelve possible five-hop axes. The exhaustive 720*5*12=43,200 case census shows exactly three equally sized groups (14,400 cases each).

1. Four IN-PLANE axes: (a·S)²=(5+sqrt5)/10 and (a·D)²=(5-sqrt5)/10. The S,D block is [[1, +/-2],[+/-2,-1]]/sqrt5. No leakage out of the S,D plane.
2. Four D-REVERSED axes: a·D=0 and (a·S)²=(5-sqrt5)/10. D maps to -D, S has self coefficient -1/sqrt5 and complementary third-direction magnitude 2/sqrt5.
3. Four S-REVERSED axes: a·S=0 and (a·D)²=(5+sqrt5)/10. S maps to -S, D has self coefficient +1/sqrt5 and complementary third-direction magnitude 2/sqrt5.

The total tangent norm and mutual orthogonality are preserved in all three categories. An apparent two-mode leakage is mixing with the third tangent direction, not information loss.

## Two source-aligned folds: rational 3–4–5 composite
For axes a=u and b=v, the consecutive geometric folds give, in the oriented S,D basis,

    F_v F_u = [[-3/5,+4/5],[-4/5,-3/5]].

Thus cos(theta)=-3/5, sin(theta)=4/5 and theta=126.86989765... degrees. Reverse the fold order to reverse the sine.

IMPORTANT negative theorem: this ideal continuous planar rotation has **infinite order**. If its eigenvalue z were a root of unity, then z+1/z=2cos(theta)=-6/5 would be both an algebraic integer and a rational number, hence an integer, contradiction. Therefore its repeated application cannot be identified with the finite 10-, 15- or 30-period clocks without another operation or quotient. Each individual F has order two.

## The exact ten-channel collective operator
At a node x the twelve nearest-neighbor unit tangent directions form a regular icosahedral link and obey

    sum_over_12_axes (a a^T) = 4 I_3.

Remove the chosen polar pair +/-p to leave the two five-member rings, i.e. ten tangent axes R. Thus sum_R(aa^T)=4I_3-2pp^T. Under an explicitly defined simultaneous equal-weight 1/10 *geometric fold average*,

    T_R = (1/10) sum_R F_a
        = -(1/5)(I_3+2pp^T).

The signed response along p is -3/5 and along either transverse direction is -1/5. This was checked for all 120 nodes and all 12 pole choices (1,440 cases), with numerical discrepancy below 1e-14.

For comparison, including all twelve directions with equal 1/12 weight gives the isotropic operator T_12=-(1/3)I_3.

The ten-channel geometry therefore has a native anisotropic projection absent from the full twelve-channel shell. This *does not establish* a physical up/down cascade or an inter-nest attenuation of 1/10. If one additionally assumes identical polar axes and repeated averaging across nests, the operator eigenmultipliers are (-3/5)^n and (-1/5)^n, not (1/10)^n.

## Reproducibility and next experimental gate
Run: python3 verification/verify_fold_golden_modes_2026_11_11.py . Requires NumPy and the colocated 600-cell generator verification/iam_offset_verification.py. The script checks 43,200 folds, all 3,600 source-pair composites, 1,440 ten-ring averages, five common receivers per edge, round-sphere fold involutions, and the isotropic 12-axis control.

Next, derive the actual native IAM/arbiter edge and scale transport, rather than substituting the smooth-sphere connection. Compare the physical field transport's 4+4+4 eigen/mixing classification, its receiver-mode registration, and its clock offset against the above rigorous geometric control. Actual five-edge graph propagation and five applications of the independent two-sided 30-tick clock are distinct operations.


## Exact invertibility: the ten-way fold average retains all three vector degrees of freedom
Let P=pp^T be the rank-one projection onto the polar axis. Since P²=P,

    T_R = -(I+2P)/5,
    T_R^(-1) = -5(I-(2/3)P) = -5I+(10/3)P.

The eigenvalues are (-3/5,-1/5,-1/5), so det(T_R)=-3/125, rank(T_R)=3 and its Euclidean spectral condition number is exactly 3. Thus this precisely defined collective linear fold **has no mathematical nullspace**: it is information-preserving in the sense of an invertible exact map, despite attenuation of its Euclidean amplitudes. It is not an energy-preserving orthogonal map; inversion amplifies transverse measurement/roundoff errors by 5. The claim does not extend automatically to physical retention through finite precision, noise, nonlinear gating, or unmodeled projection.
