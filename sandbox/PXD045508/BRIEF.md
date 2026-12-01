# PXD045508 SDRF annotation report

## Study
Immune cell proteomes of Long COVID patients have functional changes similar to those in ME/CFS (Peppercorn, Edgar, Kleffmann, Tate; Sci Rep 2023;13:22068; DOI 10.1038/s41598-023-49402-9; PMID 38086949). Its Data availability section cites PXD045508. PBMCs from 6 Long COVID (LC) patients and 5 age/sex-matched healthy controls, University of Otago, Dunedin. Human, TripleTOF 5600+, SWATH-MS (DIA) plus a DDA library.

## Scope, evidence and decisions
annotated 71 rows over two files (one row per mzML; label free, so one channel each):
- `PXD045508-DIA.sdrf.tsv`: 49 SWATH runs = 24 LC (S1-S6 x 4), 20 Ctrl (S12-S16 x 4), 5 pooled QC. Templates ms-proteomics + human + dia-acquisition.
- `PXD045508-DDA-library.sdrf.tsv`: 22 DDA runs of the high-pH RP fractions of the pooled sample (RunA/RunB x Fr1-11). Templates ms-proteomics + human. Split from the DIA file because dia-acquisition is validated against the whole file.

Deposited vs annotated: deposited data files are 71 mzML + `Library3_FullFraglet.txt` (spectral library) + `LibraryFull_FragletSearch_A.group` (ProteinPilot output) + `Metadata_RawFile_Key.txt`. All 71 mzML are annotated; the three non-run files are not runs. The file list was re-derived from the ProteomeXchange PROXI record and cross-checked with the deposited `Metadata_RawFile_Key.txt`. The FTP directory listing timed out, so it was not read directly.

Run-to-sample map is STATED in `Metadata_RawFile_Key.txt` (group, technical replicate 1-4, QC 1-5, library fraction) plus the file names (S-number = subject). Control subjects S12-S16 (5), LC S1-S6 (6), matching the paper's 5 + 6. Biological replicate = rank within group (Ctrl S12-S16 -> 1-5; INFERRED numbering, S-numbers kept in source name and individual).

Values: PBMC (CL:2000001), blood (UBERON:0000178), disease `long COVID-19` MONDO:0100233 / `normal` PATO:0000461 (OLS verified live; the cache-only validator cannot check ontologies here as pyarrow/fastparquet is missing). TripleTOF 5600+ MS:1002584 (paper) while PX lists TripleTOF 5600 MS:1000932: paper used. Trypsin (S-Trap), 5 mM TCEP, 10 mM iodoacetamide stated in Methods. Carbamidomethyl (UNIMOD:4) Fixed is INFERRED from the IAA step and the PX modification MOD:00397; the paper says ProteinPilot used "carboxymethylcysteine" and unspecified "biological modifications" (not annotated).

## Values left not available / not applicable and why
- age, sex: not available (paper states only that one LC patient is male; Table 4 not accessible; no per-subject map).
- dissociation method, collision energy, precursor/fragment tolerance, SWATH window limits/width: not available (DIA described only as "as previously described"; no search/acquisition files deposited).
- QC and library rows: disease `not applicable`, pooled sample `pooled`; QC composition (pool of all samples) is INFERRED from the library pool description.
- fractionation method for SWATH rows: not applicable; for library rows hpHRP (Thermo kit, high-pH RP).
- Library file has no factor value column (all rows one pool; a hollow factor fails the CI gate).

## Conflicts / caveats
- Deposited files are mzML, not vendor raw (.wiff); `comment[data file]` uses the mzML names, CI advisory `peak_list_data_file` is expected. No vendor files exist in the deposit.
- Technical replicate numbers follow the key file as listed: LC_S1_10 is rep 1, S1_7/8/9 are reps 2-4 (key lists in alphabetical order; acquisition order may differ).
- PX instrument TripleTOF 5600 vs paper 5600+ (see above).

## Review status
pending
