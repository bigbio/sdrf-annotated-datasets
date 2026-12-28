# PXD016308 - BLOCKED (RNA mass spectrometry, not MS proteomics)

"MS-based analysis of enzymatic methylation of an in vitro-transcribed lncRNA"

## What is established

- The analyte is RNA: the in vitro-transcribed *Saccharomyces cerevisiae* lncRNA NME1 (340 nt), with and
  without treatment by the RNA methyltransferase NCL1, digested with RNase T1 and analysed by
  negative-ion nanoLC-MS/MS. No protein or peptide sample was analysed.
- The deposited `NME1_TargetDecoy.fasta` holds RNA sequences, and the search engine is
  NucleicAcidSearchEngine (variable m5C).
- The deposit has six mzML runs (`NME1_control_rep1-3`, `NME1_NCL1_rep1-3`); the publication calls the
  replicates technical. A sample-to-file map is therefore readable; scope is the only blocker.
- The headers of all six runs name the source raw files (`20190621b_NME1_01-03` and `07-09`, acquired
  2019-06-21/22).
- The PRIDE record and the one mzML header checked for the instrument name a Q Exactive, while the PRIDE
  protocol and the paper say Q Exactive HF.

Reason: this is not an MS proteomics dataset. SDRF-Proteomics templates and columns do not describe an
RNA analyte, RNase digestion or RNA modifications, so no SDRF was built.

Unblock: a maintainer decision that RNA mass spectrometry is in scope for this repository, with a way to
describe it (nucleic-acid analyte, RNase digestion, RNA modifications).

## Related submissions

- PXD012095 (same title, earlier acquisitions, two runs) is already in `sandbox/` as not MS proteomics.
  PXD016308 is the submission the publication cites for NME1.
- PXD012094 (synthetic RNA, same publication) is present in `datasets/`; that precedent is for a
  maintainer to weigh against the decision recorded for PXD012095.

## Public evidence

- https://www.ebi.ac.uk/pride/archive/projects/PXD016308
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2020/03/PXD016308/
- https://doi.org/10.1038/s41467-020-14665-7 (PMID 32066737, PMC7026122)
