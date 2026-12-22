# PXD048465: 40 of 89 raw files not annotated

BLOCKED: the 32 mouse files `b010p065_*` and the 8 INS-1E files `b010p066_C_01` to `C_04` and `b010p066_N_01` to `N_04`. The other 49 files are annotated in `datasets/PXD048465/PXD048465-EndoC.sdrf.tsv` (24) and `datasets/PXD048465/PXD048465-INS1E.sdrf.tsv` (25).

## Blocking issue

No source explains the sample codes of these files.

| files | codes | what is known |
|---|---|---|
| `b010p065_WWN`, `WWS`, `WKN`, `WKS` | 4 runs each | searched with MaxQuant against the mouse proteome |
| `b010p065_MWN`, `MWS`, `MKN`, `MKS` | 3 runs each | same search |
| `b010p065_pool` | 4 runs | same search; composition not described |
| `b010p066_C` | 4 runs | INS-1E series with the Scr, A and SPCS1 to SPCS3 siRNA groups; no source mentions a group C |
| `b010p066_N` | 4 runs | same series; possibly the Nnat siRNA (s137247) that the supplement lists, but the group is not shown in the figure |

In the mouse search results the signal peptidase subunits SPCS1 and SPCS2 have an intensity only in three of the four WWN runs. This suggests that the last letter is an antibody (N for NNAT) and the middle letter a genotype (W wild type, K knockout). The first letter may be the tissue: adipocyte proteins (Plin1, Fabp4, Fasn) are strong in all W runs, skeletal muscle proteins (Ckm, Pygm, Pvalb, Mb) in all M runs. S may be a SERCA antibody, because Atp2a2 is about 200 to 1000 times higher in WWS and WKS than in WWN and WKN. All of this is inferred from intensities and stated nowhere. It is not enough to fill genotype, antibody, tissue, sex or strain. The paper and its supplement describe affinity purification only for EndoC-betaH1 and INS1E cells, not for mouse samples.

## What is missing

1. The meaning of the three letters of the `b010p065` codes (first W/M, second W/K, third N/S), and the mouse tissue or cells, strain, age and sex behind them.
2. The composition of the four `b010p065_pool` runs.
3. The siRNA (or control) of the groups C and N of `b010p066`.

The submitters could answer all three points with a sample table.

## Sources checked

- PRIDE record and file list, https://www.ebi.ac.uk/pride/archive/projects/PXD048465
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/03/PXD048465/p065_results.zip and `p066_results.zip` in the same folder (parameters.txt, summary.txt, proteinGroups.txt)
- Headers of all 89 raw files (sample names, vial positions, dates, methods)
- Paper, PMC10705251 (preprint, doi:10.1101/2023.02.04.527050), published as doi:10.1007/s00125-024-06123-6
- Its supplement, https://static-content.springer.com/esm/art%3A10.1007%2Fs00125-024-06123-6/MediaObjects/125_2024_6123_MOESM1_ESM.pdf (methods and ESM Fig. 8)
