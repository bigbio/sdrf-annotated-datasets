# PXD059425: BLOCKED

Reason: files-missing and contradicting-evidence. Sm36plusMP_R3.rar holds 20211210_Roumayne_ATCC_R1_F1-F5.raw, not Sm36 + meropenem replicate 3; that replicate's raw data are not deposited.
Unblock: the submitter deposits the SM36maisMP_R3 F1-F5 raw folders and states the strain and growth condition of the ATCC runs (ideally one archive per .raw folder).

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD059425
- Archive listings, _HEADER.TXT and _extern.inf, read by HTTP range from https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/01/PXD059425/
  - Sm36_R1-R3.rar: SM36 F1-F5, vial 1:C,2, 24-25 Nov 2021.
  - Sm36plusMP_R1-R2.rar: SM36maisMP F1-F5, vial 1:C,3, 25-26 Nov 2021.
  - Sm36plusMP_R3.rar: ATCC_R1 F1-F5, vial 1:C,4, 11 Dec 2021.
- Deposited PLGS tables, including a SM36maisMP_R3 result with no matching raw data.
- Publication https://doi.org/10.1016/j.micpath.2025.107570 (PMID 40222567): abstract only, closed access.

The draft SDRF (6 rows, one per archive) is not publishable: the ATCC row has reserved words for strain and treatment, and comment[fraction identifier] 1 stands for an archive of five fractions.
