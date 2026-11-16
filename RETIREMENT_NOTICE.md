# RETIRED — HISTORICAL / UNVERIFIED LINE

**Effective 2026-11-16. This `main` line is frozen for research provenance and MUST NOT be used as an executable verification authority or continued as the active mathematical corpus.**

## Active replacement

**[Rebuilt from last clean pre-audit commit — `rebuild/clean-foundations-2026-11-16`](https://github.com/KromeMint/jip-icosian-arithmetic/tree/rebuild/clean-foundations-2026-11-16)**

- Clean ancestor: [`c4e179d307bfdbb0f53ebc42e159976bfd9f76fb`](https://github.com/KromeMint/jip-icosian-arithmetic/commit/c4e179d307bfdbb0f53ebc42e159976bfd9f76fb), preceding the foundation audit and the faulty verifier.
- Frozen snapshot preserving this original research line BEFORE this notice: [`archive/retired-uncertified-main-2026-11-16`](https://github.com/KromeMint/jip-icosian-arithmetic/tree/archive/retired-uncertified-main-2026-11-16), at `0f4b63576db0d16ed7f73124ff1788bb801b40a1`.
- Rebuild's [evidence ledger](https://github.com/KromeMint/jip-icosian-arithmetic/tree/rebuild/clean-foundations-2026-11-16/REBUILD_EVIDENCE_AND_STATUS.md) and [208-file replay inventory](https://github.com/KromeMint/jip-icosian-arithmetic/tree/rebuild/clean-foundations-2026-11-16/REPLAY_INVENTORY_FROM_RETIRED_MAIN.md).

## Why this line is retired

On 2026-11-10, `verification/foundation_exact.py` was first introduced at commit `6df179c78928158532c73bfeebbfab988d1be069` with the quaternion j-component written as

```text
wY + xZ + yW - zX
```

instead of the ordinary Hamilton j-component

```text
wY - xZ + yW + zX
```

All five committed versions preserve this mistake. As committed, the file fails its own 120-element closure assertion (4,352/14,400 products remain in the carrier) BEFORE printing any PASS banner. Its source is identical in the November 12 local clean clone. The November 10 audit and Book III attributed successful mathematical verifications to this executable without a matching successful execution record.

**The validity of the 120-element 2I carrier under standard Hamilton multiplication is NOT in question:** independent correct implementations give 14,400/14,400 closure. Neither is this a blanket repudiation of later mathematical research, higher-dimensional representations, or physical proposals. The failure is in the particular implementation and the provenance of its claimed PASS results. Later claims are preserved, but require source-SHA-bound independent recertification before transfer.

## Safety boundaries

1. Do not modify or rewrite this archived mathematical history to make the old PASS statements appear valid.
2. Do not build further on this `main` line. Continue on the rebuild branch.
3. Do not cherry-pick numerical claims or claim global verification merely because later sources compiled, printed PASS, or cited one another.
4. Preserve all historical files, commit SHAs, and independently valid results for staged, audited recovery.
5. Use exact basis multiplication, associativity, norm, and closure regression gates with explicit negative controls. Distinguish the closed finite carrier from its larger representation and amplitude spaces.

**Status: DEAD DEVELOPMENT LINE — READ-ONLY ARCHIVE BY POLICY.** GitHub branch protection/archival permissions have not been changed by this notice.
