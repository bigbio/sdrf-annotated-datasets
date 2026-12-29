# PXD011146 - BLOCKED

Reason: duplicate. All 25 raw files are byte-identical (same SHA-1 in the PRIDE file lists) to Validation_Phospho_MM231 files of PXD010687, which is already annotated in datasets/PXD010687.

Unblock: none needed for reuse; fix the MDA-MB-231 rows of datasets/PXD010687 instead. A separate PXD011146 entry needs a maintainer decision to annotate duplicate deposits.

## Checked
- PRIDE record and complete file list of PXD011146 (25 raw, 3 search tables).
- PRIDE record and complete file list of PXD010687 (checksum match for every raw file).
- Publication PMC6336867: data availability cites PXD010687 only; MDA-MB-231 cells, AZD0530 1 uM or vehicle for 16 h, Q Exactive Plus, label-free quantification.
- Published datasets/PXD010687 SDRF lists all 25 matching files.

## Possible problems in datasets/PXD010687 MM231 rows (from sampled rows and the header; for a maintainer)
- organism part is "serum"; developmental stage "8 weeks" and sex "female" look like the mouse xenograft details, not the cultured cells (MDA-MB-231 is from a pleural effusion of a breast adenocarcinoma).
- label is "isotope labeling" although the paper describes label-free quantification for these runs.
- two instrument columns (LTQ Orbitrap and Q Exactive) on every sampled row; these runs are Q Exactive Plus.
- no treatment or compound column, so AZD0530 versus DMSO appears only in file names.
- gel slice numbers are used as biological replicate, with fraction identifier 1.

## Notes for any later annotation
- Names map one to one (see the evidence manifest), for example _AZD_TiO2_gel_01_reinject = Validation_Phospho_MM231_AZD_InGel_Reinjection_01_Reinj-1.
