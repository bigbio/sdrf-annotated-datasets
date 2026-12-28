# PXD061457: held in sandbox/

Reason: duplicate study. 111 of the 129 raw files have the same names and sizes in PXD053952, already annotated in datasets/ (2 of them checked CRC-identical); 18 files (DR_089 ChIRP-MS and the DR_095 DIA runs) are only in PXD061457. No independent review has been done.

Unblock: maintainer decision on which accession holds the shared runs (or both), then an independent review.

## Concern about PXD053952
datasets/PXD053952/PXD053952.sdrf.tsv labels all 111 rows organism part lung (also the factor value) with cell type not applicable, while the deposited Sample_List.xlsx of PXD061457 and the paper (doi:10.1038/s41467-025-60084-x, Methods) give these runs as PMA-differentiated THP-1 cells or blood monocyte-derived macrophages.

The three SDRFs prepared here are kept as drafts.
