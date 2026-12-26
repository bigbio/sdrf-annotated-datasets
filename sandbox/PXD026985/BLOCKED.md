# PXD026985: BLOCKED, no SDRF built

Reason: the six runs (2021LB000_IVMI_001..006_01_20pto.raw) cannot be assigned to genotype. The study has
Rpl3l+/+ (WT_1-3) and Rpl3l-/- (KO_1-3) cardiomyocyte Ribo-TRAP eluates, but no source links the MaxQuant
experiment names to the raw files.

Sources checked: PRIDE record and file list; article full text (PMC10287911); supplementary PDF and tables
S1-S15; deposited proteinGroups.txt and peptides.txt (per-experiment columns only, no raw-file names); raw
headers (vials C1-C6; queue order 001, 004, 002, 005, 003, 006; no genotype or sample name).

To unblock: the submitters' raw-file to WT/KO table, the MaxQuant summary.txt or experimentalDesign file,
or reading RPL3L-specific peptide signal from each raw file (not possible with the tools here).

Also note for a later annotation: raw headers give Orbitrap Eclipse (PRIDE lists LTQ Orbitrap Classic).
