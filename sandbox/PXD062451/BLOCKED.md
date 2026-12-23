# PXD062451 - BLOCKED: group codes and cell line not documented

**Update 2026-12-23:** `datasets/PXD062451/PXD062451.sdrf.tsv` now exists. It lists the runs with "not available" for the sample values. The information described below is still missing.

Project: https://www.ebi.ac.uk/pride/archive/projects/PXD062451 (12 timsTOF Pro 2 runs, DIA; 6 proteome "DA", 6 lactylome "DPla").
The PRIDE text says that KRAS wild type or KRAS G12D was expressed in KRAS wild type cancer cells. Three replicates of two groups were measured.

## What is known

| Runs | Archive name | Folder inside the archive | Name in SampleInfo.xml and Spectronaut results |
|---|---|---|---|
| 7191, 7192, 7193 (proteome) | `N-K` | `K` | `M_N_K` |
| 7195, 7196, 7197 (proteome) | `K` | `NK` | `M_K` |
| 7263, 7265, 7267 (lactylome) | `K` | `K` | `M_N_K` |
| 7269, 7271, 7273 (lactylome) | `n_K` | `n_K` | `M_K` |

The names in SampleInfo.xml (read in all 12 archives) and in the Spectronaut results agree. The names of the raw folders are the other way round in both sets: `K` is `M_N_K`, and `NK` or `n_K` is `M_K`. In the proteome set the archive names contradict the folder names inside them.

## What is missing

1. Which code is KRAS wild type and which is KRAS G12D. No file or text found explains `M_K`, `M_N_K`, `K` or `N-K`.
2. The cell line. The PRIDE text names pancreatic and colorectal cancer cells in general; the sample fields say only epithelial cell / primary cell and pancreatic carcinoma.

The results do not settle point 1. In `DPla-Result.zip` the peptide TGEGFLCVFAINNTK, shared by HRAS and KRAS, is higher in `M_K` (53 to 71) than in `M_N_K` (30 to 34). Both groups express a KRAS construct, so this does not name the variant.

## Checked

- Both result archives, the names inside the archives and SampleInfo.xml: https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD062451/
- Paper: https://doi.org/10.1016/j.celrep.2025.115774. The publisher page refused automated access; no open copy was found in PubMed Central or through Unpaywall. The methods and the supplement were therefore not read.
- Mendeley Data https://doi.org/10.17632/f84wfs2j72 holds only western blots.

## What would unblock it

The methods section or the supplement of the paper, or the authors: the cell line of this experiment and the meaning of `M_K` and `M_N_K`.
