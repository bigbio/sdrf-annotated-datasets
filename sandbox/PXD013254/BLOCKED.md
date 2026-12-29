# PXD013254: sample-to-file map missing

**Update 2026-12-23:** `datasets/PXD013254/PXD013254.sdrf.tsv` now exists. It covers all files and gives the model system for some of the runs only. The information described below is still missing.

**Status:** blocked.

Dataset: matrisome of pancreatic cancer tissue, xenografts, peptide amphiphile (PA) cultures and organoids. Paper: PMC8463670 (PMID 34561461, doi:10.1038/s41467-021-25921-9).

## What is missing

- `QE1_David_Exp3_TP_sample2` to `sample12` (22 of 44 raw files): no source says what the sample numbers are (patient, tissue, xenograft or culture).
- `QE2_David_ECM_Exp2_Org0-2` and `PA0-3` (14 files): the names give the culture type, but not the patient, the cell composition or the control type.
- `Dave_Sample1_C`, `2_PA`, `3_PDX`, `4_PRIMARY` (8 files): the names give the sample class, but not the patient. The meaning of `C` is not explained.

## What is known

- Supplementary Data 2 (41467_2021_25921_MOESM4_ESM.xlsx) lists 23 samples, each with a second column `r`: ORG CTRL 1 (POS), ORG CTRL 2 (NEG), ORG 12556, 12560 (PDAC only), 12560, 12707; PA CTRL 1-3, PA 12556, 12560 1, 12560 2, 12560 2 OM, 12560 2 2x PSCs, 12707; PRI 12556, 12559, 12560, 12707, 12975; PDX 12556, 12560, 12707. It names no raw file.
- The deposit also has 23 sample names, each with a second run (`R`). Equal numbers are not a mapping.
- `QE1_David_Exp3_TP_sample1` and `sample1R` have peak lists, but no raw files.
- Vial positions in the raw headers are the same for each run and its `R` run (22 pairs), so `R` looks like a repeated injection.
- Instrument in all 44 raw headers: Q Exactive Plus. The paper says LTQ-Orbitrap XL, the PRIDE field Q Exactive.

## What was checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD013254
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/07/PXD013254/README.txt - links each .mzid to one raw file or peak list, without sample names.
- Header and instrument method of all 44 raw files (first 1.5 MB): no sample description.
- Paper full text, Supplementary Information, Supplementary Data 2, Source Data (41467_2021_25921_MOESM7_ESM.xlsx, first rows of each sheet).
- GEO GSE139184: RNA samples only.

## A lead, not used

The matrisome proteins in the first 1.8 MB of 41 of the 44 .mzid files were compared with the columns of Supplementary Data 2. Some runs clearly resemble one column (`Dave_Sample4_PRIMARY` and PRI 12560, for example). For many runs, mainly those with few proteins, the best match is weak or shared by several columns. This does not give a complete mapping, and no assignment is made from it.

## What would unblock it

A table from the authors that links the raw file names to the column names of Supplementary Data 2.
