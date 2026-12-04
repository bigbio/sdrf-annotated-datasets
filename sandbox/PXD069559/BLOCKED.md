# PXD069559 — BLOCKED

**Status:** author / depositor needed — cannot be recovered from public evidence. Do not re-queue for another public re-screen until a sample/fraction key appears. This file is the campaign source of truth.

## Dataset

- **Title:** Patients antibodies recognized two isoenzymes of glyceraldehyde-3P-deshydrogenase of Echinococcus granulosus
- **PRIDE:** [PXD069559](https://www.ebi.ac.uk/pride/archive/projects/PXD069559)

## Checked (2026-12-03, argentina-15)

- Two RAW (`AM18Filtro`, `AM23Filtro`) + matching MSF; RAW headers verify Top15 DDA (protocol says top-12).
- Full MSF SQLite: empty Factors; both result files contain both paper isoforms — cannot assign intracellular vs extracellular fraction.
- Two independent review rounds failed on source-level drafts (`review.sandbox.json`, `review.revised.json`).

## Why blocked

MSF sample labels (`AM18_Filtro` / `AM23_Filtro`) are run names, not biological fraction or replicate topology. PRIDE disease dropdown (cystic fibrosis) conflicts with title/protocol and must not be used.

## Exact unblock requirement

Authoritative map of each RAW/MSF sample to EGPE fraction (intra- vs extracellular / supernatant) and biological replicate structure (or deposited SDRF).
