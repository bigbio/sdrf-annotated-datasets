# PXD044697 — BLOCKED

`PXD044697` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD044697)) is held in `sandbox/PXD044697/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

Multiplexed TMT10plex 2D-TPP proteomics dataset (100 Thermo .raw files: 96 main runs across 4 biological replicates [MSID1955, MSID1963, MSID2011, MSID2016] x 2 E. coli strains [K-12, ED1a] x 6 batches [S1-S6 or S7-S12] x 2 technical replicates, plus 4 diluted/test runs) with NO recoverable channel-to-sample map anywhere in the primary publication, supplementary files, PRIDE deposit, Proteome Discoverer search outputs, raw file headers, or external repositories. Specifically, no source assigns the 10 TMT reporter channels (126, 127N, 127C, 128N, 128C, 129N, 129C, 130N, 130C, 131) to experimental conditions (T0, T1, T2, T3, T4), temperature pairs (37.0-66.3 C) or NP-40 vs SDS lysis, nor maps batch indices S1-S6 (or S7-S12) to specific temperature pairs vs the solubility batch. Additionally, in MSID1955 (26 .raw files), filenames label Rep1/Rep2 instead of K12/Ed1a, so strain identity per file is also unverified from filenames alone. The Code Availability Zenodo DOI cited in the paper (10.5281/zenodo.10979011) returns HTTP 404 on both Zenodo and DataCite.

## Public Sources Checked

- PRIDE project metadata (project_record.json) and submission_complete_summary.px (HTTP 200, 23128 bytes) and px_submission.log (HTTP 200, 237177 bytes)
- PRIDE archive directory listing and sdrf-probe data list PXD044697 (139 total files, 100 .raw files; saved to raw_files_live.json)
- Primary publication full text: Nature Communications OA PDF text (manuscript_oa_fulltext.txt) and Europe PMC XML (PMC11153495, HTTP 200, 150577 bytes)
- Publisher supplementary files in lit/publisher_supplements/: MOESM1_ESM.pdf (14 pp, incl. visual inspection of Supp Fig 2a/b pp. 5-6), MOESM2_ESM.pdf (7 pp peer review), MOESM3_ESM.pdf (1 p Supp Data 1 description), MOESM4_ESM.xlsx (Sheet1, 1905 rows, no hidden sheets, no TMT/channel mapping), MOESM5_ESM.pdf (3 pp Reporting Summary, visually inspected), MOESM6_ESM.xlsx (14 figure source-data sheets, no hidden sheets, no TMT/channel mapping)
- Deposited Proteome Discoverer InputFiles.txt (all 4: MSID2011 K12/Ed1a, MSID2016 K12/Ed1a-1)
- Deposited Proteome Discoverer ResultStatistics.txt (all 4; checked channel log2-ratio medians/SDs across all batches in MSID2011_K12 and MSID2016_K12)
- Deposited Proteome Discoverer Proteins.txt headers via HTTP Range (all 4 MSID2011/MSID2016 files: generic labels '(F67, 126)..(F67, 131)', '(F81, ...)', '(F93, ...)', '(F117, ...)')
- Deposited Proteome Discoverer MSF SQLite database MSID2011_IsKhusainov_AntibioticsTreatment_Ecoli_K12.msf (3.76 MB): AnalysisDefinition has empty <Factors />, StudyInformation names channels only as '<raw_stem> - [126]..[131]'; WorkflowXML checked via sdrf-tools search-params and direct XML parse
- Representative Thermo .raw headers via sdrf-probe data raw-header (MSID1955 S6_Rep1_01, MSID2011 K12 S1_10_2uL, MSID2016 Ed1a S7_1_10_2uL): Orbitrap Eclipse confirmed; no sample/channel map in headers
- Code Availability Zenodo DOI https://doi.org/10.5281/zenodo.10979011 -> HTTP 404 on Zenodo record API, DOI redirect, and DataCite API; Zenodo search queries for '10979011', 'PXD044697', and 'Khusainov OR ED1a tetracycline' returned no matching records
- GitHub repository search ('tetracycline ED1a') returned 0 repos; CrossRef API (10.1038/s41467-024-49084-5) showed no linked supplements/updates; web searches for Khusainov/Romanov/TypasLab/BeckLab/Becher/PXD044697/10979011 returned no channel-map resource
- bioRxiv preprint metadata API (10.1101/2023.07.06.546847, 2023-07-06) confirmed preprint exists; full JATS XML endpoint returned HTTP 429 (rate-limited, not read)
- sdrf-tools curated PXD044697 -> empty (no existing community SDRF)

## Files

- `sandbox/PXD044697/BLOCKED.md` — this note
- No SDRF was built (see reason above).
