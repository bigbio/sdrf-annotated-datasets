# PXD070184: BLOCKED, no SDRF built

Reason: Data_240827_Mbax_F4_64.wiff has no sample assignment in any source. FilesMetaData.xlsx has no row
for it, and the paper's per-sample protein table (mmc4.xlsx) has no column for Manual Line 5 N5 (its likely
slot by plate layout, which is an inference only). It cannot be told apart from a repeat or a failed run.

What is resolved: May 2024 runs S01-S06 (HAoSMC, in-house vs Lonza medium, 3 each); 48 of 49 August 2024
iVSMC runs (line, manual/robotic, N) from FilesMetaData.xlsx; F9_69 (line blank there) matches Robotic Line 5
N5 in mmc4.xlsx by elimination; QC, PQC and GPF runs are named as such.

Sources checked: PRIDE record and file list; article full text (PMC13594703); FilesMetaData.xlsx; mmc1.docx,
mmc4.xlsx, mmc6.xlsx (recovered from a partial Europe PMC supplementary download); wiff headers of F3, F4,
F9 (no condition text); 240610 .sne (no condition names found). The 3.8 GB 240827 .sne was not searched.

To unblock: the submitters' statement of what F4_64 is, or the condition setup inside the 240827 .sne.
