# PXD055381 - blocked: run-to-condition map not established

Dataset: phosphoproteome of mouse Kupffer cells, with or without tamoxifen-triggered Nrp1 knockout, treated with HCM
from premalignant hepatocytes (PRIDE title and description). timsTOF Pro, six RAR-packed Bruker .d folders.

## What is known
- Runs: `MH_S1`, `MH_S2`, `MH_S3` (Slot2:25-27) and `MH_SCH21`, `MH_SCH22`, `MH_SCH23` (Slot2:28-30).
- Deposited search (`txt.rar`: parameters.txt, summary.txt): MaxQuant 1.6.14.0, Trypsin/P, 2 missed cleavages,
  Carbamidomethyl (C) fixed; Oxidation (M), Acetyl (protein N-term), Phospho (STY) variable; MS/MS tol. (TOF) 0.05 Da.
  The six experiment names are the run codes.

## What is missing
No source read says which of the codes `S` and `SCH` is the Nrp1 knockout (tamoxifen) group, or whether both
groups received HCM. That is the only variable of the study, so no SDRF was built.

## Sources tried
- PRIDE project record and file list: no sample description; no publication linked.
- `txt.rar` parameters.txt, summary.txt and the column names of proteinGroups.txt: run codes only.
- `SampleInfo.xml` of the S3 archive (read by HTTP Range): SampleID is the run code; Description is empty.
  The other five archives were not opened.
- Europe PMC: Xiang et al., Nat Cancer 2025, doi:10.1038/s43018-025-01059-1 (MEF2D precursors, Kupffer cell NRP1;
  Y. Ni is a co-author) appears related, but this link is not confirmed by the PRIDE record. It is not open access,
  so its methods, supplement and data-availability statement were not read.
- Protein or phosphosite abundance was deliberately not used to guess the knockout group.

## What would unblock it
A statement from the submitter, or from the paper or its supplement, giving the genotype and treatment of
`MH_S1-3` and `MH_SCH21-23`.
