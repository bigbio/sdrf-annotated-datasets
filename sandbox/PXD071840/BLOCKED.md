# PXD071840: not annotated

Reason: no-sample-map. No public source says which treatment the raw file codes 1, 2, 5 and 6 (K1a-K6c, F1a-F6c) stand for.
Unblock: the submitter provides a table giving, for each of the 24 raw files, cell line, treatment (control, EAA, UVA, UVA+EAA) and biological replicate, and says how the letters a-c relate to the 5 replicates reported in the article.

## What was checked (2026-12-29)

- PRIDE record (https://www.ebi.ac.uk/pride/archive/projects/PXD071840) and file list: 24 raw files named K1, K2, K5, K6 and F1, F2, F5, F6, each with a, b and c, plus one search file (identifiedPeptides.Data). No sample table or design file.
- Article (PMC13299177, https://doi.org/10.3390/ijms27125551): four treatments (control, EAA, UVA, UVA+EAA) for keratinocytes (CDD 1102 KERTr), fibroblasts (CCD 1112Sk) and culture medium, stated as 5 independent biological replicates each. No raw file names.
- Supplementary files S1 to S4: S1 gives protein values per sample labelled, for example, "KCtr 1" to "KCtr 5", not linked to raw files. S3 and S4 (Western blots, method parameters) have no file map.
- Text in the search file: no treatment label linked to a raw file was found.
- First 64 KiB of each raw file: acquisition file names and autosampler positions only; no treatment or sample description seen.

## Discrepancies

- The article reports 5 replicates per group; the deposit has 3 files per code (submission type PARTIAL).
- The article reports culture-medium samples; no raw file in the deposit is identifiable as medium.

Reading K as keratinocytes, F as fibroblasts and 1, 2, 5, 6 as a particular order of treatments would be a guess, and was not used.
