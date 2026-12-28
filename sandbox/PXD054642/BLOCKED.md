# PXD054642 - BLOCKED

Reason: SILAC channel map cannot be established. 16 of 60 raw files are SILAC UV+/UV- OOPS and input samples with a label swap (2 + 2 replicates), and no source says which dated replicate had the heavy culture UV irradiated. 8 further files (RBS-ID / OOPS pilot style names) have no per-file sample description.

Unblock: Submitter supplies, per SILAC file, the UV state of the light and heavy channels and the replicate number, and a sample sheet for the 8 EXP*/L1_201006 files.

## Checked
- PRIDE record and file list (60 raw files; partial submission, no search outputs or design file for the SILAC files).
- Deposited Sample_list.xlsx and Supplementary_datasets.xlsx (OOPS_rep1-4 columns carry no file or date names).
- Article full text (Europe PMC) and bioRxiv preprint.
- Europe PMC supplementaryFiles (HTTP 500) and the publisher supplementary PDF (HTTP 503): not obtained.

## Usable for a later annotation
- E1_240506_24C003_DVI_Sample_001..036: Sample_list.xlsx numbers samples 1-36 (lysate 1-18, ribosome 19-36; w/d/c strains, presumably WT / yebC deletion / complemented; log and stat; replicates 1-3). The match of sample number to file suffix is by numbering. The article describes label-free DIA of lysates (Exploris 480, Spectronaut 17); the ribosome samples are not clearly described there.
