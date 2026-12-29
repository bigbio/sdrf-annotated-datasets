# PXD066051: blocked

Reason: contradicting-evidence. The deposited IgG control files (IgG_rep1_e1.wiff, IgG_rep1_e2.wiff, IgG_IP_rep2.wiff) are internally named Ayush_SG_APK_C, Ayush_SG_SMC_Rep_2 and 12222023_ayush_SG_Smc_Rep_1, but the IgG search outputs were run on Ayush_SG_IgG_1_1, Ayush_SG_IgG_1_2 and 12222023_ayush_SG_IgG_rep2_2. Which antibody half of the runs belong to is not established.

Unblock: The submitter confirms which acquisition each IgG-named file is, with the rename history, or replaces them with the searched WIFF/WIFF.SCAN pairs.

## Checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD066051
- Submitter metadata sheet (labels the files IgG; does not explain the internal names): https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/11/PXD066051/Metadata_files.xlsx
- WIFF headers of all six runs: the three Satb1 files carry the run names used in the Satb1 search outputs; none of the three IgG files does.
- mzTab outputs of the four searches: https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/11/PXD066051/ (IgG_IP_rep1, IgG_IP_rep2, Satb1_IP_rep1, Satb1_IP_rep2). The IgG results list no PSMs for Smc1a or Smc3, so they do not look like a cohesin immunoprecipitation; this does not show which raw data produced them.
- Peak list headers (IgG_IP_rep1_peaks.apl, IgG_IP_rep2.apl) name the same IgG runs as the mzTab files.
- Preprint https://doi.org/10.1101/2025.06.19.657327: abstract only; full text not retrieved (Europe PMC 500, bioRxiv 429).

## Also open for a later annotation

- e1/e2 are called fraction 1 and 2 in the metadata sheet, but Satb1_IP_rep2_e1 (2020, 360 min method) and e2 (2023, 120 min method) are separate acquisition sessions.
- A renaming of the IgG files before the search would explain the mismatch and cannot be excluded.
