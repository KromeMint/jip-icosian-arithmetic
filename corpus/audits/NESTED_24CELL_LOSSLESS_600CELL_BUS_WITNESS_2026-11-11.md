# Native 600-cell routing witness for a nested 24-cell information bus

**2026-11-11. Status: exact finite construction and independently executed software verification, NOT implemented RTL or an automatic result of the existing clock.**

## Evidence chain

The previously audited 24 Hurwitz vertices form a nested 24-cell with **96 nearest edges** (24-cell rule: inner product = 1/2). The parent 120-node 600-cell uses the different nearest edge rule (inner product = phi/2). Hence **none** of the 96 24-cell nearest edges is a direct 600-cell edge.

A fresh exact computation on the complete parent adjacency graph established that **every one of those 96 edges has parent graph distance exactly 2, with exactly three shortest two-edge routes**. This is a stronger pointwise fact than the absence of direct edges.

Using the native 24-cell three-coloring (the Q8, hQ8, h²Q8 cosets), a backtracking search found a 24-vertex Hamiltonian cycle alternating color A→B→C→A. A bipartite matching allocated 24 distinct outside-core 600-cell vertices as shortest-route intermediates, one per directed 24-cell edge. The allocation is injective, so all 24 intermediates can be used *simultaneously* with no duplicate register destination.

## Explicit certificate

The canonical 120-node vertex numbering and all graph conditions are reconstructed from first principles in the executable stdlib witness:

`verification/nested_24cell_lossless_parent_bus.py`

For independently reproducible comparison, the Hamiltonian core cycle in that canonical numbering is

```text
core = [0,8,9,2,11,10,5,14,12,3,13,21,
        1,17,16,4,20,22,6,18,19,7,23,15]
mid  = [72,64,33,35,65,26,30,58,36,37,29,86,
        77,68,24,28,62,46,42,69,43,47,31,75]
```

Each consecutive triple `core[k] → mid[k] → core[(k+1)%24]` consists of **two actual parent nearest-neighbor edges**.

Now form the length-48 parent routing cycle

```text
core[0] → mid[0] → core[1] → mid[1] → ... →
core[23] → mid[23] → core[0].
```

Fix the other 72 vertices. This creates an **exact 120-to-120 bijective register-routing permutation** on the 600-cell, with one 48-cycle and 72 fixed points. Two ticks move each original core value exactly one position around its 24-vertex core route; the whole 120-register payload returns after 48 ticks. Because the update is a permutation, no payload values are lost, duplicated or merged. The verifier checks every directed physical neighbor link, uniqueness of the 48 routed vertices, bijectivity, two-tick core advancement, and exact payload recovery after 48 ticks. It also includes a deliberate duplicate-destination negative control.

The original construction was independently executed in Python with exact integer-golden arithmetic. The repository verifier was separately committed as a source-controlled reproduction artifact; no GitHub CI/FPGA execution is claimed.

## Engineering meaning and constraints

At register width W bits, the route uses **48W physical register bits** in the parent fabric: 24W bits at the nested 24-cell positions and another 24W at intermediate parent positions. The remaining 72W bits can retain their values, or perform other operations only if the global update remains bijective. The construction provides **two-tick transfers between consecutive core vertices** and a **48-tick full physical-state orbit**. It does *not* physically store 48W independent bits in just 24W register cells. Counting only core registers while omitting the 24 intermediates would be incorrect.

Also important: selecting this new 48-cycle is **not** the same as asserting that the current RTL's hard-coded 30-cycle permutation implements it. Firmware/RTL would need to furnish the actual destination map, and route timing/resource/utilization must be measured on the target board before calling it practical silicon.

For five disjoint 24-cell support sets that partition all 120 parent nodes, assigning a *separate* additional 24-register intermediate set to every support would require 240 distinct register positions in aggregate, which is impossible in a 120-node fabric. Nested routing schemes therefore cannot be naively duplicated across every 24-cell; they must share/time-multiplex intermediate resources or choose a different global permutation.

## Important topology distinction

The parent and nested 24-cell boundaries are both simply connected 3-dimensional complexes, yet their **edge graphs contain abundant ordinary loops**. The 24-cell graph has 73 independent graph cycles. Vanishing first homology of the filled boundary does not mean it is a directed acyclic graph or a naturally determined bus. The explicit constructed 48-cycle is a chosen **permutation of the vertices**, not a forced deterministic successor of the bare geometric adjacency.

**Audit conclusion:** the user's idea of nested cells as storage/transport resources is mathematically feasible in at least one concrete, parent-one-hop-compatible, collision-free realization. It is not yet evidence for additional hardware capacity or an already implemented new clock.
