# PXD014211 — BLOCKED

`PXD014211` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD014211)) is held in `sandbox/PXD014211/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

PXD014211 is a single TMT10plex run (10 HPLC fractions HFX4_FFRA19H000889-1A..898-1A, Q Exactive HF-X, DDA, Proteome Discoverer 2.2 search) in which 8 reporter channels (127N, 127C, 128N, 128C, 129N, 129C, 130C, 131) were used. The paper (Zheng et al., BMC Microbiol 2020, PMC7006429) and its supplementary Figure S2 show four sample groups (OG1RF_4, OG1RF_clpP_4, OG1RF_12, OG1RF_clpP_12; wild-type vs clpP deletion x 4 h logarithmic vs 12 h stationary) with two independent experiments, which is consistent with 4 groups x 2 replicates = 8 channels. However, no source states which TMT channel carries which group or replicate: the paper Methods only say 'labeled with TMT6/10-plex reagents', there is no supplementary table of the channel assignment (Additional files 1-4 are figures and an MIC table), the PRIDE record has no sample-to-channel metadata, and the deposited PD result (.pdResult study definition) names the samples only generically ('HFX4_FFRA19H0008 - [127N]' ... with 127N flagged as Control and all other ratios taken against it, which is PD default and carries no biological meaning). Assigning groups to channels would be a guess, so no SDRF was built.

## Public Sources Checked

- PRIDE project record PXD014211 (project_record.json, prefetched/pride.json): protocols, instrument and organism dropdowns, no channel map
- PRIDE file list (pride_files_all.json, raw_files.json): 1 RAW tar.gz (X101SC19041023_Z01_F002_B2_43.raw_file.tar.gz) and 1 SEARCH tar.gz (match_result.tar.gz holding HFX4_FFRA19H0008.pdResult)
- Primary paper PMC7006429 / PMID 32033530 / doi:10.1186/s12866-020-1719-9: full text, Methods 'Protein extraction and detection by a mass spectrometer with TMT labeling', Results, Table 1 and Table 2; no Data Availability link to an external channel table
- Paper supplements (PMC7006429_supplements.zip): MOESM1 (clpP RT-qPCR figure), MOESM2 (CV cumulative curve legend OG1RF_4, OG1RF_clpP_4, OG1RF_12, OG1RF_clpP_12, no channel info), MOESM3 (KEGG enrichment figure), MOESM4 (MIC Table S1 pdf)
- Raw file header of HFX4_FFRA19H000896-1A.raw streamed from the raw tar.gz: Q Exactive HF-X Orbitrap, method D:\methods\150\two_column\TMT\10plex_new\10pelx_90min-top40.meth; no channel-to-sample information
- Study definition, workflow, quantification-method and ratio XML in the first ~38 MB of HFX4_FFRA19H0008.pdResult (SQLite): TMT10plex method, 8 channels used, 10 fractions, Trypsin[Full], 2 missed cleavages, static Carbamidomethyl C; generic sample names only
- Europe PMC literature search (prefetched/lit_search.json) and sheet/clinical prefetch (PXD014211.sheet.md, PXD014211.clinical.md): no supplementary spreadsheets, no linked BioProject/BioSample/BioStudies records

## Files

- `sandbox/PXD014211/BLOCKED.md` — this note
- No SDRF was built (see reason above).
