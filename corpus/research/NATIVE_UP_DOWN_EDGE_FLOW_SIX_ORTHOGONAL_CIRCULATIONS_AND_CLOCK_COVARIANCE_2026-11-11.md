# Native icosian U/D edge-flow: conservation, circulation, six orthogonal modes and C3 clock covariance
**2026-11-11 — typed native edge field research result.**
**Read before physical interpretation:** this constructs a natural *candidate* field using a right-uniform pole selector. The historical IAM physical field equations have NOT been shown to select it, and the selected two-sided clock generators are representative, not validated RTL ROM IDs.

## 1. Field domain, definitions and selection rule
Work on the 600-cell 1-skeleton with V=2I (120 unit quaternions), 720 unoriented nearest-neighbor edges, 1,200 triangular faces and 600 tetrahedra. Let phi=(1+sqrt5)/2, c=phi/2, and adjacency q~r iff Re(q^-1 r)=c.

Select **one** h in the nearest-neighbor class N(1) of 12 order-ten group elements. At each q set the local polar neighbor to qh. Define the directed tangent dot, for q~r, by
    d_h(q,r)=[Re(h^-1 q^-1 r)-c²]/(1-c²).
Because the link is an icosahedron, d_h takes values +1, -1 (the two poles) or +1/sqrt5, -1/sqrt5 (the two five-member rings). Define the **typed edge 1-cochain**
    f_h(q,r)=0 for either polar value,
               +1 when d_h(q,r)=+1/sqrt5,
               -1 when d_h(q,r)=-1/sqrt5.

This assignment is natural relative to the explicitly chosen right-uniform h, not a claim of a unique physical observer axis. It is covariant under left 2I action.

## 2. Theorem: reverse-edge antisymmetry (analytic proof)
Put g=q^-1 r. Then Re(g)=Re(h)=c. For any unit quaternions a,b, Re(ab)+Re(ab^-1)=2Re(a)Re(b), as follows from b+b^-1=2Re(b) and linearity of Re. Thus
    Re(h^-1 g)+Re(h^-1 g^-1)=2c²
and hence
    d_h(r,q)=-d_h(q,r).
Because the ring-sign map is odd and the poles map to zero,
    f_h(r,q)=-f_h(q,r).
In particular the local independently generated labels already glue into a valid signed 720-edge 1-cochain; no ad hoc endpoint averaging is required.

## 3. Conservation: five out, five in, two polar
At each q the link gives exactly five edges with f_h=+1, five with f_h=-1 and two with zero. Hence the signed vertex divergence vanishes:
    (partial_1 f_h)(q)=sum_{r~q} f_h(q,r)=0
with a consistent outgoing sign convention. All 12 choices h pass across all 120 vertices.

If the historical/proposed local positive frustration share is *subsequently attached* as w=epsilon/10, then the unsigned ring-channel sum is 10w=epsilon and the signed net is (5-5)w=0 at every vertex. This is an interpretation of a specified scalar/vector allocation, NOT a physical field equation derived from the group alone.

## 4. Nonzero face curl: exact integer census
For an oriented triangle (q,r,s), let
    curl_f(q,r,s)=f_h(q,r)+f_h(r,s)+f_h(s,q).
Across the canonically sorted 1,200 triangular faces, every choice h gives
    curl = -2: 300 faces; -1: 300; +1: 300; +2: 300.
No triangle has zero circulation in this constructed field. Consequently f_h is divergence-free but not a gradient, and it is not the zero cochain. This demonstrates an explicit native circulation sector distinct from the physically as-yet-unspecified curvature_e.

## 5. Adjacent-source receiving pentagon: signed cancellation
For each of the 720 adjacent source pairs q~r, let P(q,r)=N(q)∩N(r), with exactly five receiving vertices. The finite census finds
    sum_{x in P(q,r)} [f_h(q,x)+f_h(r,x)]=0.
This is an *aggregate signed cancellation* across the shared pentagon, not pointwise cancellation in all cases. The patterns are determined by the oriented label f_h(q,r) of their connecting edge:
- If f_h(q,r)=-1 (300 undirected edges under this fixed vertex ordering), the five receiver-pair values are (-1,-1),(-1,+1),(0,-1),(+1,0),(+1,+1).
- If f_h(q,r)=+1 (300 edges), they are (-1,-1),(-1,0),(0,+1),(+1,-1),(+1,+1).
- If f_h(q,r)=0 (120 edges), all five pairs are either (-1,+1) or (+1,-1); 60 edges each.

All 12 pole choices satisfy the same census. The positive unsigned scalar contributions do not cancel merely because their signed/odd counterparts do. At a nonpolar source edge some receiving vertices retain nonzero local signed arrival.

## 6. Six-dimensional orthogonal flow subspace, exact integer Gram certificate
For each h in the twelve pole choices, collect the values f_h over the 720 undirected edges (ordered q<r) into one 720-dimensional integer row vector. Let B be the resulting 12x720 integer matrix. The complete computed Gram matrix G=BB^T obeys:
    G_hh=600;
    of the 66 distinct off-diagonal entries, six are -600 and 60 are 0;
    G²=1200 G.
The six negative pairings come from the six antipodal pole pairs h and h^-1: f_(h^-1)=-f_h. Thus choosing one from each pair gives six mutually orthogonal integer edge-flow vectors, each squared norm 600. Rank(B)=6 exactly.

It follows that
    Pi_flow=(B^T B)/1200
is an exact rational symmetric idempotent projector of rank six onto this native circulation subspace. The independent Gram integer identity provides a useful regeneration/consistency certificate. This is six degrees of freedom **within** the full 601-dimensional divergence-free edge space, not a new assertion that all 601 circulations are encoded by six flows.

Because each f_h is divergence free, it is orthogonal to any graph-gradient edge cochain partial_1^T b. In particular, it is orthogonal to the separately reconstructed 16-dimensional cut/gradient space from the 25 overlapping 24-cell supports (Book III, P-H.6). This follows by discrete integration by parts and does not assume a physical detector response.

## 7. Native clock intertwiner: the actual three-phase bridge
Let C(q)=a q b where a has order five and b has order six, with b³=-1. Apply the same map to both endpoints of a directed edge. The local pole transforms as
    C(qh)=a q h b=C(q)(b^-1 h b).
Therefore the edge-flow family is C-covariant:
    f_h(q,r)=f_(b^-1 h b)(C(q),C(r)).
The right clock factor b cyclically conjugates the twelve h choices into exactly FOUR 3-cycles. The six-dimensional signed flow space consequently carries TWO 3-cycle modules (opposite axes are negatives), with complex eigenphase multiplicities 1:2, omega:2, omega²:2. Its characteristic polynomial is
    (X³-1)².
This is a **proved algebraic intertwiner**, not just an observed coincidence of zero offsets. The conjugation quotient is order three because b³=-1 is central.

The experiment verifies all 12*120*12=17,280 directed-edge comparisons for the clock intertwining. Under the central antipodal map, f_h(-q,-r)=f_h(q,r); hence spinor antipodal identification is even for this edge-field construction. The order-ten geodesic h^5=-1, the three-phase *clock conjugation*, and the independently proposed epsilon/10 *scale nesting* still remain separate operations; covariance alone does not equate one physical scale to five clock ticks.

## 8. Direct physical proof gate from the user's field-equation corpus
Relevant recovered source sections: R7 (12-neighbor transport/5-hop reach), R9 (lag/frustration), R21 (two five-member rings), F3 (relaxation and time), F6 (ordered transport), F10/F11 (curvature/density coupling), and R40 (representation channels). The existing Foundation Audit A-08 explicitly records that the constitutive map from registered density to curv_e and a source-response equation has not yet been derived. The typed edge-field chapter warns that vertex registrations and edge densities must not be silently equated.

To promote this candidate flow to the native IAM physical connection, we still require: (i) the field's actual typed source and units; (ii) its edge transport law and gauge/observer convention; (iii) how epsilon attaches to edge orientations and changes between scale nests; (iv) how temporal quintet registration reads f_h; (v) a nontrivial field prediction beyond the identities used to build f_h. No Standard Model constants are imported.

## Independent reproduction
Run `python3 verification/verify_native_ud_edge_flow.py`. NumPy is required. It constructs 120 H4 unit vertices, computes every direction classification and triangle curl, every shared-pentagon receiving cancellation, integer 12x12 Gram and projector polynomial, and all 17,280 clock covariance comparisons. The starting coordinates are double-precision representations of algebraic golden numbers; all edge-flow coefficient, Gram and incidence assertions are integer after classification. A future purely Z[phi] selector would upgrade the coordinate-based classification to a fully algebraic machine certificate.

**Status:** complete native mathematical candidate with nontrivial divergence/curl and representation behavior; physical field selection and dynamics **open**.


## 9. Canonical 2+4 temporal splitting of the six signed edge-flow modes
The exact six-dimensional clock action has order three, is orthogonal, and has minimal polynomial dividing X³−1. Therefore the **clock-invariant projector** on the flow sector is
    P_still=(I+C_flow+C_flow²)/3.
The complementary projector is P_turn=I-P_still. Direct test of the 6x6 signed permutation implementation confirms rank(P_still)=2 and rank(P_turn)=4, with no overlap and sum I. Thus the native edge-flow family has **two stationary real modes and four real rotating modes** (two conjugate complex-frequency pairs) under this representative clock.

The two stationary modes are averages over the two independent C3 orbits of three signed flows. The four rotating modes retain phase-odd information. Equal-phase cancellation is automatic because C_flow³=I, but the stationary subspace need not vanish when a phase-exchange discrepancy vanishes. This is not a physical energy decomposition; the normalization of an IAM energy or density readout has not been derived.

Importantly, this is a *six-dimensional subspace of signed edge circulations*. It does not replace the full 25-dimensional temporal quintet on vertex-register distributions: their dimensions, carrier representations and input types are different, and a physical map between them must be specified.
