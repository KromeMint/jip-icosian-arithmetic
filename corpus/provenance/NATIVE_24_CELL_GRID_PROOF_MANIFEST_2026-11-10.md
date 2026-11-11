# Provenance — 24-cell double-coset native incidence (2026-11-10)

**Native theorem:** `corpus/audits/NATIVE_24_CELL_DOUBLE_COSET_INCIDENCE_2026-11-10.md`. Standalone identical mathematical editions in Book I, Book II, and Bridge I.

**Original exact executable package:** `native_24cell_double_coset_grid_2026-11-10.zip`; SHA-256 `496f9da303e11d210d45e61a16ef207600bce7b981ea6a4061d8fb9d47d36f9f`. The ZIP was tested with `unzip -t` (no errors), and all seven nonmanifest payloads passed the embedded `SHA256SUMS.txt`.

## Independent execution routes

1. `verify_24cell_grid.py` — SHA-256 `9d7ad38338a3e308a0d5371658aad2e610c59f482465b52f60bf93357a72a441`; exact integer-golden 120-vertex quaternion reconstruction, all products, rational 2T, its five conjugates, full 25-cell and 10-tiling incidence, double-covered 60 even permutation addresses, all 200 six-hexagon intersections, all 25 × 96 cell edges, pair-gram counts and 216/49 Galois shadow. Full stdout SHA-256 `574698267074e923c8a8c7df6a800989fb703b966b486f91ad1fc47dcf2be7ca`. Exit 0, all tests passed.
2. `verify_permutation_grid_independent.py` — SHA-256 `5fe16dd0d1cd588eb8eb4844554bb1bcc9b3ba56cd6aa4a4f555f7641f7ec472`; independent from golden quaternion code, constructs all 120 pairs (60 even permutations ×2 antipodal labels), derives the 25-cell incidence, every overlap, and cubic annihilator. Optional SymPy independently confirms exact rank 17 and eigenvalues {120:1,30:16,0:8}. Full stdout SHA-256 `96c40417157f5b575897affe99ef1407b91d641ca2375bab00cc7a13458b1804`. Exit 0, all tests passed.

Original proof manuscript in the source archive: SHA-256 `6f751b58fe8f2b79f3f1e9678074a5b0d201e5a9108a9f147fa744295b07ff74`. The in-repo Markdown was ingested from the author's generated file; static checksum fingerprints here pertain to original archive bytes.

**Proof domains:** The exact carrier 2I; 2T conjugate subgroups and their left/right cosets; signed central quotient A5; the 25×120 incidence matrix; golden-shadow 216-set. The 25-cell/5×5 arrangement is *classical pre-existing geometry* established by Denney et al., *The Geometry of H4 Polytopes* (arXiv:1912.06156). Our independently derived native operator and Galois-union application are new work within this corpus, not claims to historical priority.

**Explicit negative results:** no proper 2I subgroup in 2I, only five 24-cell supports are subgroups, antipodes are indistinguishable under the 5×5 address, 24-cell internal edges differ from 600-cell nearest edges, the 25-register map has rank only 17, and no identification with the author's four-clock h30 architecture or any physical field is established.

**No historical or hardware source modified.**