# PXD003231 — BLOCKED: run-to-clone map not recoverable

**Dataset:** Bacterial antisense RNAs are mainly the product of transcriptional noise (Lloréns-Rico et al., Sci Adv 2016;2:e1501363, PMC4783119).
**Design per record:** *M. pneumoniae* M129 clones overexpressing 9 different asRNAs, compared with control/wild-type, with 2 biological replicates each.
**Deposit:** 18 label-free LTQ Orbitrap Velos raw files, `150227_S_MLLS_{01,03,05,06,07,08,09,11,12}_{01,02}_FASPIV.raw`: 9 sample numbers × 2 replicates.

**Why blocked:** which `MLLS_nn` is which asRNA clone (ncMPN090, ncMPN098, ncMPN007, ncMPN230, ncMPN283, ncMPN289, ncMPN306, ...) or the control is not stated anywhere. It is also unclear whether a control is among the 9 numbers at all (9 clones are reported plus a control condition).

## Sources checked
1. PRIDE project record and file list: the protocol gives no sample mapping.
2. Paper full text (Europe PMC PMC4783119): Methods (Proteomics data acquisition, Shotgun proteomics analysis) and the Fig. 3 legend.
3. Supplementary workbook `1501363_supplementary_tables.xlsx` (science.org), sheet "Table S6": fold changes and p-values per asRNA clone, with no run or file names.
4. Europe PMC supplementaryFiles endpoint: contains only a figure.
5. Deposited `.msf` (`150227_S_MLLS_01_01_FASPIV.msf`, SQLite): WorkflowInfo, FileInfos and ProcessingNodeParameters hold only the raw path `C:\gespadas\MLLS\...` and search settings (Mascot, trypsin, 3 missed cleavages, fragment 0.5 Da, ITMS CID). No sample names.

## What would unblock it
A run-to-clone table from the authors (CRG).
