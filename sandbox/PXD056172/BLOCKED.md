# PXD056172: BLOCKED

Reason: replicates-unknown. No readable source says whether the three runs per arm are biological replicates.
Unblock: Read the paper (Oncogene, doi 10.1038/s41388-025-03340-0) Methods, proteomics figure legend and supplement, or ask the submitter whether NB4_DMSO_1-3 and NB4_IPZ_1-3 are independent cultures. A retry may work: the publisher returned HTTP 503 (the article is also closed access).

## Established
- Run to condition: NB4_DMSO_n holds acquisition NB4_C_n, NB4_IPZ_n holds NB4_T_n (raw SampleInfo.xml, DIA-NN inputs).
- NB-4 cells, nuclear fraction, DMSO vs importazole (PRIDE record).
- timsTOF Pro, diaPASEF (64 windows of 7 m/z, m/z 404-845, collision energy about 27-39 eV), nanoElute, 6 runs acquired 2024-01-10, one per sample.
- DIA-NN 1.8.1: K*,R* cuts, 1 missed cleavage, fixed Carbamidomethyl (C), no variable modification; optimised MS2 mass accuracy 14.5611 ppm, recommended MS1 mass accuracy about 20-23 ppm.
- The PRIDE protocol (MaxQuant, DDA, acetyl and oxidation variable, 2 missed cleavages) conflicts with the deposit.

## Sources checked
PRIDE record and file list; Search.rar (log, input list, stats); headers of all six raw archives; Europe PMC (abstract only, no full text, no preprint); publisher article pages and guessed supplement URLs (503); OpenAlex and Semantic Scholar (closed); figshare (nothing); GEO GSE277912 (RNA-seq of the same study: 5 uM importazole, 48 h; not evidence for the proteomics replicates).
