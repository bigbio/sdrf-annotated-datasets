# PXD012095: BLOCKED

"MS-based analysis of enzymatic methylation of an in vitro-transcribed lncRNA"

## Reason

This is not an MS proteomics dataset. It is RNA oligonucleotide LC-MS/MS: the in vitro-transcribed
*Saccharomyces cerevisiae* lncRNA NME1 (340 nt), with and without treatment by the RNA
methyltransferase NCL1, digested with RNase T1, run in negative ion mode and searched with
NucleicAcidSearchEngine against an RNA sequence. No protein or peptide sample was analysed.
SDRF-Proteomics templates and columns do not describe it, so no SDRF was built.

## Evidence checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD012095
  (2 run files, `NME1_control.mzML.gz` and `NME1_NCL1.mzML.gz`, no vendor raw files;
  no linked publication).
- Deposited `NME1_TargetDecoy.fasta` (RNA target and decoy sequences) and both
  `NASE_*.mzTabNA` files (NucleicAcidSearchEngine, variable m5C).
- Header of `NME1_control.mzML.gz` (Q Exactive family, negative scans) and the start of both
  mzML files (source files `20180524b_NME1_con_dd-settings_04.raw` and
  `20180524c_NME1+NCL1_dd-settings_04.raw`, acquired 2018-05-24).
- Related publication: Wein et al., Nat Commun 2020, https://doi.org/10.1038/s41467-020-14665-7
  (PMID 32066737). Its Data Availability statement cites PXD016308 for NME1, not PXD012095.
- https://www.ebi.ac.uk/pride/archive/projects/PXD016308 has the same title and six mzML runs
  (three per condition), acquired 2019-06-21/22.

## Relation to other submissions

- PXD016308: later submission of the same experiment design with new acquisitions; it is the one
  the publication cites. PXD012095 appears to be the earlier, preliminary version.
- PXD012097: same submitters and method, different sample (human HAP1 tRNA). Not a duplicate.
- PXD012088: unrelated (Bothrops snake venom proteomes).
- `datasets/` and `sandbox/`: no entry for PXD012095 or PXD016308. PXD012094 (synthetic let-7 RNA
  from the same publication) is present in `datasets/`.

## What would unblock it

A maintainer decision that RNA mass spectrometry is in scope for this repository, together with a
way to describe it (nucleic-acid analyte, RNase digestion, RNA modifications). Even then, PXD016308
should be preferred over this submission.
