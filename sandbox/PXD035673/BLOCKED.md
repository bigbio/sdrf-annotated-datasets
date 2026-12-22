# PXD035673 annotation blocked

PXD035673 (serum exosome proteomics in gestational diabetes mellitus, Molecules 2022;27(17):5502, DOI 10.3390/molecules27175502, PMID 36080270, PMC9457917) is a label-free DDA study on an LTQ Orbitrap Velos (Pro per Methods), Proteome Discoverer 2.4 / Sequest HT. The paper does cite PXD035673 in its Data Availability Statement. It covers 18 pregnant women (8 controls "CG", 10 GDM), each injected in triplicate.

The run -> sample/group map is not available:
- **Deposited raw files (52):** named by number only: 10, 20, 21, 22, 26_C, 27, 28_C, 29, 30, 32, 33, 35, 36, 37, 38, 40, 41, 42 (3 replicates each, except 35 with only `35_1_210510143708.raw` deposited: 17 x 3 + 1 = 52). Only `26_C` and `28_C` carry a group-like suffix; 2 of the 8 controls. The other 16 numbers cannot be assigned to CG or GDM from names alone.
- **Paper:** Methods give 8 CG + 10 GDM and triplicate injections but no table linking patient/file numbers to groups. Individual clinical data are not tied to file names.
- **PRIDE/PX record:** no sample-attribute table; the structured disease (type 2 diabetes mellitus, DOID:9352) and tissue (blood cell) fields are wrong or generic versus the paper (GDM; serum exosomes). Submission type is PARTIAL.
- **Deposited search outputs:** `exozomi_90_CG_toate_DGM_lot1.msf` / `.pdResult` / `.mzML` exist (name suggests "90 CG all DGM lot1") and could hold the PD study factors, but they could not be read from this environment (no shell network, FTP listing timed out in the browser, files are large SQLite).

**Evidence checked:** PX PROXI record (full), PRIDE v3 project record, Europe PMC full text of PMC9457917 (Methods 4.1-4.6, Data Availability), Europe PMC search for the DOI. Not checked: PD `.msf`/`.pdResult` StudyDefinition (needs HTTP-range SQLite read of the PRIDE FTP files), Europe PMC supplementary files.

**To unblock:** the group of each raw-file number (from the authors, or the `Factors` / `InputFiles` tables of the deposited `.msf`/`.pdResult`). Everything else is recoverable: label free, DDA, LTQ Orbitrap Velos Pro, trypsin, CID, 350-1700 m/z, 60k MS1, carbamidomethyl (C, fixed, DTT/IAA), oxidation (M, variable), Homo sapiens, serum exosomes, third-trimester pregnancy.
