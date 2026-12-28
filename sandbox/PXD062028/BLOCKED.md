# PXD062028: BLOCKED (partial SDRF only)

## Reason
1. The treatment of the 18 EV_Polito runs cannot be established. The paper compares native B-lymphocyte EVs (nEVs) with osmotically lysed EVs (EVsLysed), three biological replicates each. File names carry only 1A/1B, 2A/2B, 3A/3B, and no source says whether A or B is lysed.
2. The nine PoliTo_1..3_conc runs (acquired 2023-10-31) are described nowhere. Their source material, condition and replicate structure are unknown, so they are left out of the partial SDRF (18 rows, EV_Polito runs only). Biological replicate numbers on those 18 rows come from the file-name digit and are an inference.

## Evidence checked
- PRIDE record and file list; central directories of FileRaw.zip and FilePeak.zip (same 27 raw files).
- Raw headers and method summaries of all 27 runs: sample IDs GD1-GD6 and Gb2-Gb4, identical DIA settings, no condition text.
- MGF files (Lib1 of the six EV_Polito samples): fragment-ion check of marker proteins from Figure 7 (FCER2, TPT1 lower in lysed; CD82, CD37, IGSF8 higher). Results were sparse and mutually inconsistent.
- Paper full text (PMC13653348) and Figure 7: heatmap columns carry class colours but no sample names.
- Supplement: none listed in the open-access XML; Europe PMC supplementaryFiles HTTP 500; publisher HTTP 403; figshare search empty.
- File sizes and total ion signal are higher in B than A, and beta-actin signal is lower in B in the check above. These are hints only and were not used.

## What would unblock it
- A statement from the submitters of which letter (or which of the sample IDs GD1-GD6) is nEV and which is EVsLysed, or the DIA-NN report / sample table with class labels.
- A description of the PoliTo_*_conc samples, or confirmation that they should be excluded.
- The tissue of origin of the B lymphocytes (organism part).
