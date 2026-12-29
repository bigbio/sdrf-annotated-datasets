# PXD027278: blocked

Reason: replicates-unknown. Every C. albicans, C. dubliniensis and C. tropicalis sample was run as two parallel run sets (R1/R2, Rep1/Rep2 or Rep_1/Rep_2), and no source says whether these are biological or technical replicates.

Unblock: the submitter states what the two run sets are (separate cultures, or repeated gel lanes or injections of one lysate) and confirms which sample the 23 files H_Schmitt_140119_080219_R2L1_1..23 belong to.

## Why this blocks the SDRF
The two sets of one sample share source and fraction numbers. Each row needs a distinct (source name, biological replicate, technical replicate, fraction, label) coordinate, so one replicate column would have to be filled with a number whose meaning is not established. Giving each set its own source name would likewise assert distinct samples. No partial SDRF is provided.

## Established
| Sample | Raw archive (deposit) | Run-name date and lane | Run sets |
|---|---|---|---|
| C. albicans SC5314, yeast form | Candida_albicans_SC5314_yeast_raw.tar.gz | 140119, L1 | R1, R2 (R2L1: see point 2) |
| C. albicans SC5314, hyphal form | Candida_albicans_SC5314_hyphal_raw.tar.gz | 140119, L2 | R1, R2 |
| C. albicans EU0006, yeast | Candida_albicans_EU0006_yeast_raw.tar.gz | 140119, L3 | Rep1, Rep2 |
| C. albicans EU0006, hyphal | Candida_albicans_EU0006_hyphal_raw.tar.gz | 140119, L4 | R1, R2 |
| C. albicans EU0009, yeast | Candida_albicans_EU0009_yeast_raw.tar.gz | 140119, L5 | Rep1, Rep2 |
| C. albicans EU0009, hyphal | Candida_albicans_EU0009_hyphal_raw.tar.gz | 140119, L6 | Rep1, Rep2 |
| C. albicans EU0075, yeast | Candida_albicans_EU0075_yeast_raw.tar.gz | 140119, L7 | Rep1, Rep2 |
| C. albicans EU0075, hyphal | Candida_albicans_EU0075_hyphal_raw.tar.gz | 140119, L8 | Rep1, Rep2 |
| C. albicans DSM70014 | Candida_albicans_DSM70014_yeast_raw.tar.gz | 231118, L1 | Rep_1, Rep_2 |
| C. dubliniensis CBS 7987 | Candida_dubliniensis_CBS7987_yeast_raw.tar.gz | 231118, L2 | Rep_1, Rep_2 |
| C. tropicalis DSM 24507 | Candida_tropicalis_DSM24507_yeast_raw.tar.gz | 231118/301118, L4 | Rep_1, Rep_2 |
| M. acaciae | Millerozyma_acaciae_yeast_raw.tar.gz | 080419, L2 | one set |
| M. acaciae + 0.08% E. coli lysate (protein) | Millerozyma_acaciae_0.08percent_Ecoli_raw.tar.gz | 280219, L1 | one set |
| M. acaciae + 0.16% E. coli lysate (protein) | Millerozyma_acaciae_0.16percent_Ecoli_raw.tar.gz | 280219, L2 | one set |
| M. acaciae + 0.31% E. coli lysate (protein) | Millerozyma_acaciae_0.31percent_Ecoli_raw.tar.gz | 280219, L3 | one set |
| M. acaciae + 0.63% E. coli lysate (protein) | Millerozyma_acaciae_0.63percent_Ecoli_raw.tar.gz | 280219, L4 | one set |
| M. acaciae + 1.25% E. coli lysate (protein) | Millerozyma_acaciae_1.25percent_Ecoli_raw.tar.gz | 280219, L5 | one set |
| M. acaciae + 2.5% E. coli lysate (protein) | Millerozyma_acaciae_2.5percent_Ecoli_raw.tar.gz | 280219, L6 | one set |
| M. acaciae + 5% E. coli lysate (protein) | Millerozyma_acaciae_5percent_Ecoli_raw.tar.gz | 280219, L7 | one set |
| M. acaciae + 10% E. coli lysate (protein) | Millerozyma_acaciae_10percent_Ecoli_raw.tar.gz | 280219, L8 | one set |

- The sample comes from the archive name. The lane comes from the first member of each raw archive (only the first member was read).
- The deposited MaxQuant summary.txt files list 701 raw names: 23 per run set for the 140119, 280219 and 080419 batches, 21 per run set for the 231118 batch.
- Variable modifications Oxidation (M) and Acetyl (protein N-term), fixed Carbamidomethyl (C), Trypsin/P. The parameters.txt files read give 20 ppm FTMS and 0.5 Da ITMS MS/MS tolerance.
- Paper Methods: Q Exactive HF for all samples except M. acaciae (Orbitrap Fusion); DDA; SDS-PAGE with in-gel digestion.

## Further open points
1. comment[data file]: files.json lists only the tar.gz archives, each holding many raw files. An SDRF would need the inner raw names with the archive as file URI. Full archive listings were not read (10-27 GB each).
2. Conflict: the file names say R2L1 (lane of SC5314 yeast), but the Experiment column of both strain-set summary.txt files read (SC5314 and WO-1 databases) assigns those 23 files to R1L2 (lane of SC5314 hyphal).

## Sources tried
- PRIDE record and file list.
- Paper (PMC8645108, DOI 10.1186/s12915-021-01197-9): Methods, Results, figure and table legends. No statement on replicates was found.
- Supplements MOESM1-6 from the PMC open-access bucket: Tables S1-S7 and the sheet names of the workbooks, first rows of the peptide workbooks. Samples are labelled by date and lane (database name appended); no replicate description found. Europe PMC supplementaryFiles (HTTP 500) and the Springer links (HTTP 503) failed.
- Deposited summary.txt and parameters.txt inside the processed archives (partial streaming reads).
