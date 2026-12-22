# PXD039256 — STILL BLOCKED (2026-12-03 re-screen)

**Status:** author / depositor needed — cannot be recovered from public evidence. Do not re-queue for another public re-screen until a design sheet appears on PRIDE or the corresponding author provides one. This file is the campaign source of truth.

## Checked this pass (2026-12-03)

- `sdrf-tools fetch PXD039256` → `scratchpad/PXD039256/evidence/` (`pride.json`, `files.json`, PMC full text).
- PRIDE file manifest via API: **86 files unchanged** — 82 vendor RAW + 4 protein-result workbooks; no new design/SDRF/MQ exports.
- `sdrf-tools curated PXD039256`: no entry in `bigbio/sdrf-annotated-datasets` (`datasets/` or `sandbox/`).
- Re-downloaded and opened `GMLHZY1-22_TMT16plex_HiRIEF_protein_results.xlsx`: `sample_info` sheet lists opaque codes (`DA_1`…`DA_8`, `ATA_1`…`ATA_3`, `ARCH_1`…`ARCH_5`) mapped to TMT16 reporter positions (126 … 134N) only — **no** genotype (`amotl2ec+/ec+` vs `amotl2ec−/ec−`), sex, mouse ID, or tissue harvest metadata.
- PMC11358041 / *Nat Cardiovasc Res* 2023 (doi:10.1038/s44161-023-00298-8): still no reporter-channel ↔ biological-sample table; supplementary tables 1–3 are IP/BioID protein lists, table 10 is ATA vs DA differential protein abundance (not a design sheet).
- Attempted retrieval of `GMLHYZ1-12_protein_results.xlsx`, `GMLHYZ13-30_protein_results.xlsx`, `20210820_GMLHYZ31-42_BioID_protein_results.xlsx` (FTP returned 404 in this session; TMT workbook downloaded successfully). Prior pass and PRIDE listing unchanged — no evidence these exports name `sample01`–`sample42` beyond filename stubs.

## Checked (prior pass 2026-11-23)

- PRIDE PXD039256 file list (82 RAW + 4 search workbooks): TMT16plex HiRIEF fraction series `211215_GMLHZY1-22_TMT16plex_*_fr*.raw` plus heterogeneous IP/BioID runs `*sample01*`–`*sample42*` / `*SAMPLE*`.
- Open full text PMC11358041: describes AmotL2 IP, BioID, and TMT16 aortic proteomics, but does **not** publish a reporter-channel ↔ sample table or an IPMS `sampleNN` crosswalk.
- Deposited TMT protein workbook column stubs encode channels with cryptic group codes `DA_*`, `ATA_*`, `ARCH_*` without authoritative biological definitions in paper/supplements.
- No MaxQuant `experimentalDesignTemplate` / SDRF deposited.

## Why still blocked

1. **TMT16:** Internal search codes ↔ channels are recoverable from the deposited workbook, but each code’s biological identity (tissue segment + genotype/AmotL2 status + replicate/mouse) is still undefined in public evidence — mapping would require guessing which of 22 pooled aortic specimens (`GMLHZY1-22`) each code represents.
2. **IPMS/BioID:** Opaque `sample01`–`sample42` RAW filenames still lack a public crosswalk to assay (IP vs BioID vs 3 h grad), cell line (MS1/BAE), construct, and replicate.
3. Mixed deposit (TMT fractions + 42 IPMS RAWs); partial annotation of one arm would still fabricate factors on the rest.

## Exact unblock requirement

Authoritative sample/design table (or deposited SDRF) that (a) defines every `DA`/`ATA`/`ARCH` channel as tissue + genotype/condition + replicate (and links codes to mice if pooled), and (b) maps every IPMS/BioID RAW (`sample01`–`sample42`) to source/assay. Then emit channel×fraction rows for TMT16 and one row per IPMS RAW.