# PXD026173 annotation blocked (biological replicate structure not established)

PXD026173 holds 13 top-down runs of the cytosolic fraction of purchased CD19+CD20+ B cells (Blood Proteoform Atlas data set DS-69).

**Reason:** No source says how many donors or lots the 13 runs come from, or which run belongs to which. The deposited tdReport puts them in three CellTypeReplicate groups (CD19+ B Cell10, B Cell11, B Cell12; 5, 4 and 4 runs) and no source says whether these are donors or repeated injections.

**Unblock:** A statement from the submitters of the donor or lot for each of the 13 runs.

## Checked

- PRIDE record and file list (https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD026173): one data set, "DS-69:B Cell:Purchased from STC"; no donor or replicate statement.
- Article (PMC9097315): no donor count for DS-69.
- Supplementary Materials and Table S1 (https://www.ebi.ac.uk/biostudies/files/S-EPMC9097315/): Table S1 gives 13 RAW files for DS-69. Table S11 gives 15 biological replicates for peripheral-blood Pan B cells across several data sets, without saying how many belong to DS-69.
- Deposited tdReport (https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/02/PXD026173/BPA_ALL_20200811_Indexed.tdReport): in other CD19+ files the CellTypeReplicate factor separates technical injections in some cases (files named techrep) and biorep or donor labels in others, so its meaning for DS-69 is not fixed.
- RAW file headers and trailers of the 13 files: no donor or lot identifier found.

## Draft

PXD026173.sdrf.tsv is a partial draft. It has no `characteristics[biological replicate]` column. Its single source name `PXD026173-Sample-1` is a placeholder for the data set and does not establish that the runs share a donor.
