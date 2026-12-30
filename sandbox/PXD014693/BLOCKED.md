# PXD014693 - blocked

**Reason:** No checked source states which berry stage, heat or control treatment, treatment duration or biological replicate the numbered samples LF_01 to LF_36 (in serie1 to serie6) hold.

**Unblock:** A table from the submitters (or the Bordeaux Proteome platform) giving, for each LF number, developmental stage, treatment (control or heat), duration (1 or 7 days) and biological replicate.

## What the project is

- Vitis vinifera cv. Cabernet Sauvignon developing berries, label-free GeLC-MS/MS, LTQ-Orbitrap XL, trypsin in gel.
- Design stated by the PRIDE protocol and the paper: 3 stages x 2 treatments x 2 durations = 12 conditions, 3 biological replicates each (36 samples), each gel lane cut into 4 bands.
- Deposit: 180 files, 144 RAW (LF_01 to LF_36, each with bands A to D) and 36 MSF search results. The file count and structure agree with the design.

## What is missing

- File names give only a series number (1 to 6, six LF numbers each), an LF number, a band letter and an injection suffix.
- The paper states that feature alignment was done "across the six samples for each part". This suggests that each series is one stage and duration with three control and three heat samples, but no source says so, nor which series or which LF numbers are which. This was not used to assign anything.
- The supplementary tables (bioRxiv 810481) report per-condition ratios (g1, g7, v1, v7, r1, r7) and no per-sample or per-run columns; no LF, serie or raw file name was found in them.
- RAW headers read for five runs hold the acquisition file name, folder, method and vial position, and no sample description was seen. Vial positions do not state treatment or stage.
- The embedded file name of the deposited dl120123_serie2_LF_07_A_01.RAW is dl120123_serie1_LF_07_A_01.RAW; a submitter table should use the deposited names.

## Checked

- PRIDE project record and complete file list: https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD014693 (file list: .../files, two pages of 100)
- Paper (PMID 31829525, doi 10.1111/jipb.12894), HAL copies: https://hal.science/hal-03003936 (both PDFs)
- Preprint and its 13 supplementary files: https://www.biorxiv.org/content/10.1101/810481v1.supplementary-material
- The publisher page (https://onlinelibrary.wiley.com/doi/10.1111/jipb.12894) refused the request (HTTP 403); its supporting information was not retrieved.
- Not opened: the 36 MSF files (about 190 to 500 MB each) and the earlier transcriptomics paper (Lecourieux et al. 2017) cited for the sampling details.

No SDRF was written.
