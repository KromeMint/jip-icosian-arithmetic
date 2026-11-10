# Native shadow Phase II — exact proof and execution manifest

**Date:** 2026-11-10.
**Manuscript SHA-256:** `87200771607ff1addde2e94629868a5e3ea475d0bd63843d05763fa13781e0a0`.
**Full session archive:** `native_shadow_holonomy_phase2_2026-11-10.zip`, containing all source dependencies, nine complete stdout captures, and `SHA256SUMS.txt` (22 static file hashes; entire package checksum passed).

## What was actually run

The following nine programs ran to completion **from a clean copied source package**, with exit code zero:

| Test | Source SHA-256 | Result |
|---|---|---|
| H12/H24 star driver and coset selection | `2aed15659339fae2397d978f227aa926956ae14c7134c6614830cea351dcdbef` | PASS |
| Complete h5/h6 support-image census | `1e66f6f1cbaf9c5df9153cc829d6acaec093708a422a6a3af1ca0a8da12921bb` | PASS |
| Six-order-five-subgroup reduction and K-equivariance | `7185427f0e24f4d30770ffc046918504254d99a480a95bd03d394501272e662f` | PASS |
| All trit gate words and exact hop qualifiers | `3a5b1e32e9fc77dc56ec02900799db44b1e127e9bd01c86848256f9cfe342084` | PASS |
| Exact ranks, both quartics, all one-hot Strings, gate-tamper negative control | `634d41d6a042e972254ba0f4f97510468dae3d36cdf886e90ff5c3eeece5584c` | PASS |
| Five-class central/order-relation multiplication census | `9036d3b6db5ceba4386c27d4fd05bc737137e124615deac50826f04268b871fe` | PASS |
| Five-class polynomial derivation by integer coefficients | `030727ee6bf1fb728d228605e17dae98219674f7e7f5bc2a4900bf2052ea4a28` | PASS |
| Separate icosian implementation: h5/h6 and trit-word overlap | `4f83cce5437ee6b56d22e35aad0d4723adb013a41f5da0de8794a4de0a518c9c` | PASS |
| Separate icosian implementation: core quartic and 4 independent modular ranks | `9f102415088073fe47f09925e6c53ef43f4b598bc29a6d464264294321379418` | PASS |

The original native quaternion implementation `native_incidence.py` has hash `cccfde99689fcfd19c608b7ee879fc6384614b160c3876f5a8e74bdb05b5ae67`; the separately written native implementation `native_icosian_exact.py` has hash `884e9706a3000f23095c4957bf9c6de373dbe66acb6dcfb1a196187aa30074f9`. Both use exact integer golden-pair arithmetic, not approximate floats.

The tests certify particular finite group and incidence identities. The equations `H^4-130H^3+2448H^2-7776H=0` and `Z^4-130Z^3+2448Z^2-7776Z=0` were checked entrywise for both independently constructed matrices. Exact rational elimination gave rank 18; modular elimination independently gave rank 18 at primes 101, 103, 257 and 1009. One altered gate-incidence bit invalidates the quartic, providing a negative control.

## Scope and limitations

1. These proofs concern `G=Jσ` on the original and golden-shadow icosian carriers, *not* an identification of the author's complete four-clock h30 architecture.
2. An h5/h6 coset set being transported to another coset set is different from preservation of a chosen ordered cycle or its own transport law.
3. The core/history operator's rank-18 and nullspaces are specific to that observation map. They do not establish physically invisible degrees of freedom, a field equation or a hardware implementation.
4. The independent alternative symbolic-eigensystem experiment was run earlier, but was **not needed for the clean-package verification**; the published package contains only the nine completed exact tests, with all captured outputs.
5. The historical corpus remains unchanged. The book chapters duplicate the full new mathematical derivation verbatim rather than pointing to a separate summary.

**Primary mathematical statement:** [Full theorem](../../seven-books/books/01-mathematics/chapters/NATIVE_SHADOW_H12_H24_GATE_STRINGS_PHASE2.md).
