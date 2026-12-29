# PXD039318 SDRF annotation report

## Study
Oxidized methionine melanoma epitopes. Chiritoiu GN et al., "Methionine oxidation selectively enhances T cell reactivity against a melanoma antigen", iScience 2023, PMID 37485346, PMC10362274, DOI 10.1016/j.isci.2023.107205. The paper's Data availability statement cites PXD039318 (checked). Mild-acid-elution (MAE) of HLA class I peptides from melanoma cell lines plus HPLC-purified synthetic oxidised YMD/MAGE-10 peptide standards, Orbitrap Velos Pro.

## Scope, evidence and decisions
Status: sandbox. Two files, because the cell-lines template forbids reserved words in `cell line` and the standards have no cell line:
- `PXD039318-cells.sdrf.tsv` (40 rows x 45 cols; templates ms-proteomics, human, cell-lines, immunopeptidomics): Me319, Me290, Me275 and A375 WT MAE runs, plus 4 A375-WT "1ng_stdYMD_H" runs.
- `PXD039318-standards.sdrf.tsv` (11 rows x 28 cols; template ms-proteomics): `std*` synthetic-peptide HPLC runs (sample type standard, synthetic peptide = synthetic).

Deposited vs annotated: PX record lists 51 raw files (re-derived from datasetFiles, no duplicates) + SkylineRes.zip + checksum.txt. 40 + 11 = 51 annotated; the zip and checksum are not raw runs. PRIDE's own file API was not used.

Evidence: run to sample assignment comes ONLY from file names (cell line token, cell count, run01/run02); the paper does not map runs to samples. Cell-line identity, sex, culture medium, instrument, CID, tolerances (7 ppm Orbitrap, 0.5 Da ion trap), MAE procedure and spike-in (~1 ng heavy YMD, 13C5 15N-Val +6 Da) are STATED in the paper. Cellosaurus (live): CVCL_S597 LAU-Me275 male, CVCL_S598 LAU-Me290 female, CVCL_0132 A-375 female 54Y skin of leg; Me319 (patient LAU257) has no Cellosaurus entry, so accession/name = not available and the cell line is written "Me319". Ontology terms checked live in OLS: MS:1003096 Orbitrap Velos Pro, MS:1000133 CID, MS:1002038 label free sample, PRIDE:0000629 Parallel reaction monitoring, UNIMOD:35, MONDO:0005105 melanoma, UBERON:0000029 lymph node, UBERON:0001511 skin of leg. (parse_sdrf ontology validation was unavailable offline, so these manual checks are the only ontology check.)

## Conflicts
- Instrument: PRIDE says LTQ Orbitrap Velos; paper says Orbitrap Velos Pro (used). Raw headers were not read (no range access from the cloud browser), so unverified at file level.
- Acquisition: PRIDE description says DIA; paper Methods describe a targeted full scan + SIM + inclusion-list CID MS/MS, called "parallel reaction monitoring-like". Recorded as PRM (PRIDE:0000629); a reviewer may prefer DIA.

## Values left not available / not applicable
- not applicable: cleavage agent, reduction/alkylation reagent, fractionation method (MAE peptides are not digested, reduced or fractionated; fraction identifier 1).
- not available: cell type, ancestry, MHC typing (only "HLA-A2 positive" is stated, not a genotype), collision energy, Me319 sex/accession/name, donor age for Me lines, developmental stage for Me lines.
- Modification: Oxidation (M, variable) only, taken from the paper (sulfoxide +16/+32 Da); the deposited SkylineRes.zip was not opened. Sulfone (Dioxidation) is not declared.

## INFERRED (not stated)
- Biological replicate numbers (per cell line, ordered by acquisition date) and the equating of run01/run02 with technical replicates; sources are the file-name token (e.g. `Me275B-Exp02_MAE_centricon_22x106cells_80ACN_CID`).
- "A375WT" / "A375-MAE" runs are the parental A-375 (paper also used A375-Tyr; no run is named Tyr). A375-WT_1ng_stdYMD_H runs placed with cells (A375 + heavy standard) - could instead be standards.
- Same instrument/settings assumed for 2019 standards and 2020-21 cell runs.
- Individual (LAU203/LAU50/LAU257) mapped to Me290/Me275/Me319 by the order in the paper's sentence, consistent with the sex values in Cellosaurus.
- Standard source names carry the file date to keep (source, replicate, run) unique; `_A`/`_B` suffix runs = technical replicates 1/2.

## Review status
pending (not reviewed). Validation: parse_sdrf structural pass for every declared template on each file; sdrf_review.py [OK] for both files.
