# PXD068371: partial annotation (label-free DIA only)

Reason: the eight TMTpro runs (Req20240302-PM-Niedzwiedz_TOPBP1-IP_TMT_01..08.raw) use 12 channels (126-132N) and the samples in 6 of them (128N, 128C, 129N, 131N, 131C, 132N) are not stated in any public source.
Unblock: the submitter provides the full TMTpro channel to sample table (cell cycle phase, antibody, replicate for each channel).

## Included
PXD068371.sdrf.tsv covers the 18 label-free DIA runs (HEK293TN; asynchronous, S phase, M phase; IgG and anti-TOPBP1; 3 replicates each).

## TMT channels identified so far
Recomputing log2 ratios from the deposited Proteins.txt reproduces Source Data Figure 1D (M/A) for 532 of 532 proteins only with 126, 127N, 127C = asynchronous and 129C, 130N, 130C = M phase (next best triplet pair: 32 of 532).
The other six used channels do not appear in that comparison. The Proteome Discoverer export labels every channel "Sample". The order within each triplet (replicate) is not stated.

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD068371
- Deposited TOPBP1-IP.xlsx, report.log.txt, report.stats.tsv, Proteins.txt, Zuza_March2024.sld: https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/09/PXD068371/
- Paper text, Fig. 1, supplementary information, peer review file and source data (Figure 1, S1): https://pmc-oa-opendata.s3.amazonaws.com/PMC12661054.1/
- Not opened: remaining source data workbooks (western blot and imaging figures), the multi-GB .msf/.pdResult, .pdResultView/.msfView.
