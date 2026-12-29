# PXD047912: 72 of 175 raw files not annotated

BLOCKED: 12 of the 24 samples of each series, two injections each. The other 103 files are annotated in `datasets/PXD047912/` (24 proteome DIA, 24 phospho DIA, 24 phospho DDA, 15 proteome pool fractions, 16 phospho pool fractions).

## Blocking issue

The file names carry only sample numbers, and no deposited file or paper table explains them.

| series | sample numbers without explanation |
|---|---|
| `230623kw_TSeverin_Prot_*` (proteome, DIA) | 23, 24, 25, 32 to 37, 41, 42, 43 |
| `230911kw_TSeverinPhosDIA*` (phosphoproteome, DIA) | 22, 23, 24, 31 to 36, 40, 41, 42 |
| `230911kw_TSeverinPhosDDA_LysCTryp*` (phosphoproteome, DDA) | 22, 23, 24, 31 to 36, 40, 41, 42 |

The other 12 numbers of each series were identified by comparing the DIA-NN matrices with Table S1 of the paper: the mean log2 intensity of the two injections of a file number equals one table column. Table S1 has 12 sample columns per data type (PSN1, PANC1, Capan2 and PSN1-TR in triplicate), so the 12 remaining samples cannot be identified this way. The paper describes only these four cell lines for the proteomics experiment.

Their protein profiles resemble the known lines: 23 to 25 PSN1, 32 to 37 PANC-1 and 41 to 43 PSN1-TR (proteome numbers). ERK target proteins (SPRY4, SPRY2, DUSP4) are lower or missing in 23 to 25 and 41 to 43. They may be drug-treated samples of the same lines, but no source says so and this is not used as an annotation.

## What is missing

A sample table that says what the 12 remaining numbers of each series are (cell line, treatment, replicate). The submitters could provide it.

## Sources checked

- PRIDE record and file list, https://www.ebi.ac.uk/pride/archive/projects/PXD047912
- Code archive of the paper, https://zenodo.org/records/13273202 (v0.1.0): models and two scripts, no sample table
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/09/PXD047912/ : report.pg_matrix.tsv, Phos_report.pr_matrix.tsv, Phos_report.pg_matrix.tsv, report.log1.txt, report.log2.txt, Phos_DIA_NN_report.log.txt
- SampleInfo.xml in the .d.zip files (sample names repeat the numbers)
- Paper, PMC11474227 (doi:10.1016/j.celrep.2024.114710), with supplements 1 to 4
