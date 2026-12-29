# PXD052713 - BLOCKED

**Project:** The histogenetic origin of malignant cells predicts their cyto-toxicity towards synthetic lethality utilizing the TK.007 system
**Publication:** PMID 38927982, PMC11202008, doi:10.3390/cancers16122278
**Reason:** no source found links the numbered raw files to a cell line or to a condition (wild type, vector control, TK.007). The paper states that the PRM injection order was randomized and that data are available on request.
**Unblock:** the submitters provide a table of raw file name to cell line, condition and biological replicate (or replicate pooling) for the PRM and the bottom-up runs, and the peptide amount of each Kali calibration run.

## Study as described

- Homo sapiens; 15 cancer cell lines, each as wild type, vector control (NGK) and TK.007-transduced.
- Two acquisitions on a Q Exactive, trypsin, label free: PRM of the peptide VYGLLANTVR, and DDA bottom-up.

## Deposited runs

- PRM: 45 numbered runs (210401_DG_TK007_PRM_01 to _46, without _06) and 12 calibration runs (Kali_01 to Kali_12).
  45 equals 15 cell lines x 3 conditions, but the assignment of numbers to samples is not given.
- Bottom-up: 7 runs (210325_DG_TK007_01, 04, 10, 12, 26, 33, 36). The submission is PARTIAL; which cell lines they are is not stated.

## What was checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD052713
- Full text (PMC11202008, via the NCBI BioC service): methods, results and tables; the data availability statement reads "Upon request".
- Europe PMC supplementaryFiles for PMC11202008: figure images only.
- Skyline document and audit log (210409_TK007_PRM.sky, .skyl): replicate names are the file numbers, with no annotations or sample types. They also list runs named BxPC3, HCT116, HT29 and MV3, which are not in the PRIDE file list and do not identify the numbered runs.
- Search result 240530_TK007_BottomUp.msf (last 16 MB only): lists the seven bottom-up raw paths; no cell line names were found in that part.
- Header bytes of 210325_DG_TK007_36.raw and PRM_01/02.raw: method, path and vial position only; no sample name found.
- Linked record PXD052836 is a different study (FAM122A); PXD052731 is not public.

Peptide concentrations in the paper's Table 2 were not matched against Skyline peak areas: that would be an inference, and wild-type and vector-control values are too close to separate.
