# PXD007186: blocked, two failed review rounds

A draft SDRF (72 rows: 24 runs x 3 dimethyl channels) is here with its evidence manifest and provenance record.
`parse_sdrf`, `sdrf-tools rules` and the repository review gate pass. It is not approved.

## Review rounds
1. FAIL: runs `...2104` and `...2105` were assigned to HP_R4 instead of CR_R4. Repaired.
2. FAIL: `characteristics[enrichment process]` is `no enrichment` on 24 rows (runs 2060, 2062, 2064, 2103, 2106,
   2075, 2104, 2105) only because the file names say "preTAILS". The acquisition `SampleInfo.xml` calls them
   "TAILS", the PRIDE protocol describes N-terminal enrichment, and the search output shows no unenriched profile.

## Open questions
- Enrichment of the eight "preTAILS" runs: set `sample enrichment`, or `not available` if neither reading can be
  supported; update the claim, conflict and uncertainties; then a new independent review.
- Runs 2060, 2062 and 2064: file names and `mqpar.xml` say HP_R3, the acquisition `SampleInfo.xml` says CR3.
  The draft follows `mqpar.xml` and records an unresolved conflict. Only the submitter can settle this.
- Minor: `alkylation reagent` is `not available`, but PRIDE lists an iodoacetamide-derivatized residue
  (MOD:00397), which the manifest does not mention.
