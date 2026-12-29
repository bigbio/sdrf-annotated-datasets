# PXD021338 — STILL BLOCKED (2026-12-03 re-screen)

**Status:** author / depositor needed — cannot be recovered from public evidence. Do not re-queue for another public re-screen until a sample sheet appears on PRIDE or the corresponding author provides one. This file is the campaign source of truth.

- **Title:** Proteome of fluid from human ovarian small antral follicles (Pla et al., *Hum Reprod* 2021; DOI [10.1093/humrep/deaa335](https://doi.org/10.1093/humrep/deaa335); PMC7891813).
- **Exact blocker:** Deposited `FF_M_##_DDA.raw` files are not linkable to donor woman or MII vs immature IVM outcome without inventing values.

## Checked this pass (2026-12-03)

- **`sdrf-tools fetch PXD021338`** → `scratchpad/PXD021338/{pride.json,files.json,manuscript.txt}`.
- **PRIDE deposit:** 16 RAW (13 `FF_M_*_DDA` + 3 `FF_Dep_small_R*`) and 2 other files only: `Output_MRMquantification_Vimentin_2020.csv`, `20200305_FF_Dep_small_R3.msf` (~61 GB). No sample sheet, no `.pdStudy`, no additional `.msf` for HF-X runs.
- **MRM CSV:** `Replicate Name` uses `2020208_Foll_M_F43_R1` … `F83` (aligns with follicle IDs in filenames) but **Condition** and **BioReplicate** columns are empty throughout.
- **Deposited PD `.msf` (sparse HTTP SQLite read):** `WorkflowInputFiles` lists 26 `FF_M_*` paths plus 3 `FF_Dep_small_*` with internal `StudyFileID` **F4–F29** only. Schema has **no** `StudyFactor` / sample-group tables; workflow XML has no maturation or donor labels. Confirms Q Exactive HF-X instrument string on maturation-arm files.
- **PMC7891813 supplements** (Europe PMC `…/PMC7891813/supplementaryFiles` bundle → Tables S1–S11 + `deaa335_supplementary_files1.pdf`): cohort-level description only (Table S7: `DDA_E13M2` = 13 SAF samples from 6 women, MII vs immature IVM comparison). Tables S3/S4 are **protein lists** aggregated across samples (`# of samples` column), not per-follicle metadata. **No table links F43–F83 / `FF_M_*` to woman or MII vs immature.**
- **BigBio `datasets/PXD021338`:** upstream SDRF exists (16 rows) with `characteristics[individual]` = `not available` — does not resolve this blocker for campaign annotation.
- **Not done / not usable:** Full `.msf` download; inferring MII from numeric suffixes in filenames.

## Why still blocked

The paper and supplements confirm the **13-sample MII vs immature IVM arm** at cohort level (7 vs 6) but publish **no per-follicle map** from internal IDs (F43–F83 / `StudyFileID` F4–F29) to donor or maturation outcome. The only deposited search container is a single enormous `.msf` tied to the depletion workflow and lacking PD study factors. Without an author sample sheet or factor export, SDRF cannot state woman or maturation class per `comment[data file]`.

## Exact unblock requirement

Authoritative table (or PD study-factor export) mapping **each deposited** `20200305/20200310_FF_M_##_DDA.raw` (and internal F43–F83 / `StudyFileID` if used) to:

1. **Donor woman** (anonymous ID acceptable), and  
2. **IVM outcome** (MII-capable vs immature).

Acceptable sources: supplementary sample-metadata xlsx not in the PMC bundle, PRIDE re-deposit (sample sheet / smaller `.pdStudy`), or PD “Groups/Study factors” export from the HF-X processing study — not filename arithmetic.