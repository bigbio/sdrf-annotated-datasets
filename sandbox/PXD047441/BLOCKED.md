# BLOCKED: PXD047441 - TMT channel map missing

**Update 2026-12-23:** `datasets/PXD047441/PXD047441.sdrf.tsv` now exists. It lists the runs with "not available" for the sample values. The information described below is still missing.

The study labels ten samples with TMT10plex, but no source says which channel holds which sample.

## What was checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD047441 . Four files, no sample sheet.
- Paper: PMC11369111 (doi:10.1038/s41598-024-68510-8). Five biological replicates per condition, TMT10plex; no channel is named.
- Supplement: https://static-content.springer.com/esm/art%3A10.1038%2Fs41598-024-68510-8/MediaObjects/41598_2024_68510_MOESM1_ESM.pdf
  and `..._MOESM2_ESM.xlsx`. Tables S1 and S2 name the columns "DDOST-KD sample 1-5" and "Control-KD sample 1-5", without channels.
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/09/PXD047441/recalc1_norm.mzid.gz : peptide identifications only, no channel or sample names.
- `recalc1_norm.mzML` (first 6 kB) and both raw files (first 1.5 MB): no sample or channel names seen.
- The data availability statement cites no repository other than PRIDE.

## What is known
- PA-TU-8988T cells (CVCL_1847), siRNA pools against DDOST or non-targeting siRNA, 50 nM; trypsin, TCEP, iodoacetamide.
- `13ul_MS3.raw`: TMT SPS-MS3 (CID 35, MS3 HCD 55). `phospho_MS3.raw`: TiO2-enriched phosphopeptides; despite its name
  the embedded method is `360min_proteomics_TMT_MS2_ITOT` (MS2, no MS3).
- Orbitrap Fusion; 10 ppm precursor, 0.6 Da (ion trap) and 0.02 Da (Orbitrap) fragment tolerance.

## What would unblock
The channel-to-sample list from the submitters. A comparison of reporter ion intensities with the per-sample columns of
Table S1 might suggest a map. It was not done, and it would be an inference, not a documented map.
