# Fibonacci-coordinate / Golden String experiment — exact witness manifest

**Date:** 2026-11-10. **Status:** exact mathematical derivations plus executed exhaustive finite corroboration. **Original user formula:** S_n(a,b)=a F_(n−1) φ + b F_(n−2), n≥2. Its coefficientwise seed normalization is φ^(n−1) on nonzero integer seeds; the raw string is not generally a φ-multiplication orbit.

## Executed witnesses and byte fingerprints

The complete scripts, saved stdout, mathematical manuscript and reproduction material are packaged in the conversation artifact `native_fibonacci_coordinates_string_calculus_2026-11-10.zip`. ZIP integrity check: **No errors detected**.

- `test_native_fib_coordinates.py`, SHA-256 `b1353516e6bbca8ec609a3c6b944a8c9d4e92089fcc8577da812eef3fd5417d2`
- Exact stdout `test_log.txt`, SHA-256 `2fad55aab868a19082657b4d41b5ad58a824bfd1eccde488e09ea3a6e0ea6146`
- `test_product_lineages.py`, SHA-256 `b0314057083cdf53dd6e7bbd7aaecdbb8fd60978d39b7314ab37ac1cd53586cd`
- Exact stdout `product_log.txt`, SHA-256 `79201e623586b83b3cda40d25074fcbfc757ff2f0d6180573473576a4ef48bd`
- `test_quaternion_product_lineages.py`, SHA-256 `348609464e971dcd840ab1bb3b2f25a52601d0db42fde2f1b4a834b55032066a`
- Exact stdout `quaternion_product_log.txt`, SHA-256 `d1f55934b73ba8ba794aaea2e53dc37d9e9aa6b84cf7affc782a9af8952c7af3`
- Exact theorem manuscript, SHA-256 `b9243d318a3d242e78935cea90d5982c303ebf7c5c87dbd80298972670f0d8ac`
- Complete ZIP archive SHA-256 `99ce1c9f18eb2f0f67d1789c95cb18f6e506ecdf1e575c10cb63b137af2a13b3`

## What was checked

Program 1: 7,220 arbitrary signed-seed recurrence cases, 6,480 nonzero integer seed-normalization cases, 83,521 golden-pair norm/φ-movement/multiplication checks, 14,641 separate matrix-multiplication equivalence checks, and 1,507 positive coprime pairs with unique L/R reversal path. Explicit counterexamples prove that a raw seeded string is not generally a φ-power orbit, and that the positive primitive tree is not closed under arbitrary golden multiplication. Exact golden polynomial evaluation against its coefficient pair was checked.

Program 3: a separate ordered noncommutative quaternion test builds 100 seeded trials each of two-, three-, and four-factor Fibonacci String products, verifying 900, 800, and 700 respective recurrence-state placements (2,400 checks). Quaternion multiplication order is retained, with explicit noncommuting inputs as a control.

Program 2: the exact coefficients of the k-factor product-string recurrence were derived by multiplying all k+1 Galois-paired golden roots for k=1,…,6, checked for purely integer coefficients and tested at 45 independently varied k-tuples for each k. Total 4,185 recurrence-state tests. The general two-factor cubic was checked independently on **6,561 scalar seed quadruples**, and the named author's two-seed golden example was checked exactly.

All test programs exited successfully. Every operation was over Python integers representing golden coefficients; no floating-point approximation, tolerance, fitted normalization or imported physical law enters.

## Proof obligations and mathematical limits

The manuscript contains an explicit coefficient-induction proof of φ^(n−1), a ring-homomorphism / determinant proof of the golden multiplication matrix, a strictly descending Euclidean parent proof of uniqueness in the positive primitive binary tree, and a direct no-eigenvalue expansion proof of the two-factor product cubic. The k-factor theorem is derived algebraically using only φ and ψ=1−φ, a two-initial-value recurrence solution, central golden scalars, and an exact Galois invariance proof that all recurrence coefficients are ordinary integers.

**Does not establish:** an exact φ-step for every unnormalized seed string; a bijective tree address for signed or zero coordinate pairs under the *positive-only* tree rules; arbitrary multiplication without variable products; arbitrary exact real arithmetic; native h30 physical clock dynamics; hardware latency or resource gains without synthesis and measurement. The k-factor recurrence order is a proven **upper bound**: degenerate initial seeds may satisfy a smaller recurrence.

A computational demonstration is evidence supporting a stated theorem, not a replacement for its proof.
