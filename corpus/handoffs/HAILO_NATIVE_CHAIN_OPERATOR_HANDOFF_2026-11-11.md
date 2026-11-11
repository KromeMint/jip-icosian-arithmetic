# Mathematical handoff to Hailo — new native tools discovered 2026-11-11

**Status:** exact proved mathematical toolbox, source/tests included. Nothing installed on the KV260. No changes requested to the physical model or existing clock definition. **Before integrating, match full quaternion coordinates, not node IDs.**

## What is new and reproducible

1. **A complete signed 600-cell chain complex.** It has 120 vertices, 720 nearest edges, 1,200 triangles, 600 tetrahedra. Native integer boundary maps satisfy \(\partial^2=0\), with exact ranks 119/601/599; thus every edge value splits into 119 vertex-gradient coordinates and 601 independent divergence-free circulations. This directly addresses M153's edge-vs-node type problem.
2. **The 720-edge Hodge operator is a 7+12 signed neighbor top.** Each row is 7 self plus exactly 12 signed neighboring edges. The exact minimal polynomial has degree 28; its complete 17-factor rational spectrum/multiplicities and universal degree-27 exact inverse are certified. *Do not* confuse the degree28 time recurrence with a 28-register encoding of 720 arbitrary spatial values.
3. **The candidate four-30-loop clock acts on 24 oriented edge loops.** Exact divergence from the 24 invariant edge orbit variables to the four vertex loops has rank3. There are **21 independent clock-invariant divergence-free circulations** invisible to a vertex-gradient-only engine. Preserve edge orientation sign; the candidate \(C\) is not the complete historic 1080-tick successor.
4. **All 25 inscribed 24-cell indicators directly generate 15-eigen Hodge cut modes.** For each indicator \(b_C\), \(A b_C=3(1-b_C)\), and \(w_C=\partial_1^Tb_C\) has 288 nonzero edges, satisfies \(L_1 w_C=15w_C\). The 25 cuts span exactly 16 edge dimensions, recovering the entire eigen15 sector. This is precisely the vertex adjacency eigenvalue −3 sector already implicated in C7: \(P_{-3}=(B^TB-J)/30\). These are native geometry-derived fields, not new force values.
5. **The full nine-conjugacy-class *center* produces nine exact idempotent sector projectors over \(\mathbb Q(\varphi)\)** with regular ranks 1,16,36,16,25,4,4,9,9 (total120). The green/C7 nine-value kernel and seven-hop mean-zero response check. Nine coefficients select sectors; nine scalar state registers do NOT represent an arbitrary 120-vertex field.
6. **The original/shadow 216-vertex abstract union has 23 new 1-cycles** if and only if the two intrinsic nearest-edge complexes are glued at their 24 identical rational core vertices and no other cross-sheet edges are supplied. There are explicit 23 core-to-core original return versus shadow return loops; the dual 23 integer cocycles pair as I23. The *glued* edge Hodge has kernel23, in contrast to the single-carrier invertible edge Hodge. A real seam connection is still missing; topology alone is not physical holonomy.

## Immediate work orders to execute, in order

**WO1 — type and coordinate audit.** Map `vertices_120.csv`, `edges_720.csv` and `glued_vertices_216.csv` to the live carrier by exact doubled-golden quaternion value. Verify all 720 edge neighbor/face indices after mapping. Any 81/120 mismatch is a hard stop.

**WO2 — single-edge and cut-source reference.** Implement independent host-only signed edge gradient, divergence and face curl, using `triangles_1200.csv`; ensure \(\partial^2=0\) and every one of the 25 cell cuts is eigen15. Inject a one-edge defect and separately a 24-cell cut. **Do not call either physical \(\rho_e\)** without a source derivation.

**WO3 — candidate-clock signed transport.** Replay `edges_720.csv` orientation signs across 30 ticks. Verify the 4×24 divergence matrix rank3 and 21 non-gradient invariant modes. Then compare to **actual** historic/familial four-clock operation; do not infer equality from matching period or fold.

**WO4 — exact schedule comparison.** Compare 720-edge `7+self+12` Hodge step against signed incidence pair \(\partial_1^T\partial_1+\partial_2\partial_2^T\) in host, then synthesis/route both under matched word widths, injection patterns and carried scales. A 27-hop inverse is an exact alternative, **not** a guaranteed area/latency win.

**WO5 — shared core seam graph.** Supply the 216 hardware's actual cross-sheet edge/correspondence set and ordered edge-connection values. Recompute Betti ranks and holonomies; **23** is only the result of the stated vertex-gluing model, and any extra unfilled cross-edge can change it.

## Controls to keep

- Deliberately flip one coefficient in a single face boundary; \(\partial_1\partial_2\) must become nonzero.
- Deliberately alter Hodge 7 to 8 on one edge; the degree28 polynomial witness must fail.
- Treat \(\sigma\) of an original nearest edge as shadow nearest: **must fail** (not a Galois graph isometry).
- Replace native candidate clock \(C\) with \(C^7\); weak order/fold gates pass, the pointwise mapping gate must fail.
- Add a synthetic cross-sheet edge without faces: glued H1 changes from 23 to 24.
- Assign identity connection to all edges: all 23 topology cycles must return the identity transport despite their nontrivial topology.

**Artifacts:** main theorem manuscript, `IAM_NATIVE_CHAIN_AND_HOLONOMY_OPERATOR_SPEC_V0_2.md`, seven verification programs, generated data tables, deterministic logs, and proof-status ledger. Run `bash RUN_ALL.sh` in a clean extraction. No floating-point tolerance in any theorem proof gate.