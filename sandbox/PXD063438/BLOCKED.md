# PXD063438: blocked, no TMT channel to sample map

Dataset: TMTpro proteomics of iPSC-derived human liver organoids (days 7, 15, 30, 45), compared with primary
hepatocytes, HepG2, HepaRG and human liver tissue (doi:10.1038/s41598-025-32539-0). 48 raw files, two
TMTpro 18-plex sets (A-ECT32 and B-ECT33), 24 fractions each.

## What was tried
- PRIDE project record and file list: no sample sheet or design file.
- Paper full text (Europe PMC, PMC12824400): no channel assignment. It describes one 18-plex batch and
  "five sets of 24 MS raw data files", which does not match the two deposited sets.
- Supplement (`MOESM1_ESM.zip`: supplementary figures and Supplementary Table 1): differential protein and
  enrichment lists only, no channel assignment.
- Deposited `P1211R-A-ECT32-18PLEX-F.pdResult` (read by HTTP range requests): the study definition lists
  36 samples S1-S36 (126 to 135N for set A, then set B), named only by file set and channel, with empty
  factor values and empty sample groups.
- `sdrf-tools channel-evidence` failed on a Europe PMC server error.

No map was inferred from protein abundances or channel order.

## What would unblock it
A table from the authors or the service laboratory giving, for each set (A, B) and channel (126 to 135N),
the sample: model (iHLO day, PHH, HepG2, HepaRG, liver tissue) and replicate. A statement of how the five
sets mentioned in the paper relate to the two deposited ones would also be needed.
