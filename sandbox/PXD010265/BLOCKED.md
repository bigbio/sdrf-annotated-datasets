# PXD010265 — iTRAQ part blocked: channel map not proven

The 41 TMT runs of the [PRIDE project](https://www.ebi.ac.uk/pride/archive/projects/PXD010265) are annotated in `datasets/PXD010265/`. These 25 iTRAQ 4-plex runs are not:

- set 1: FUS04000 to FUS04003 and QHF1574 (5 files)
- set 2: FUS04425 to FUS04435 and QHF1565 to QHF1573 (20 files)

The four groups are wild type islets (N), wild type with euglycemic culture (NG), db/db (D) and db/db with euglycemic culture (DG). The [paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC7261816/) (https://doi.org/10.1074/mcp.RA119.001882), its supplement and the raw headers do not give the channels.

The deposited MASIC reporter intensities were compared with the published ratios per replicate (Table S1, https://www.ebi.ac.uk/biostudies/studies/S-EPMC7261816). The order 114 N, 115 NG, 116 D, 117 DG is the best of 24 orders in both sets (mean absolute deviation 0.61 against 0.64 and 0.55 against 0.58). The gap is small: the correlation for NG/N is only 0.13 to 0.36, and with stricter filters the order wins in only 77% and 87% of bootstrap samples. This is a likely map, not a proven one. An independent review confirmed that 114 and 115 are wild type and 116 and 117 are db/db in both sets, but its own test slightly preferred the other order within db/db. So the order within each pair is what is missing.

Also checked: https://doi.org/10.1021/acs.jproteome.9b00160 has no open full text.

Needed: confirmation of the channels 114 to 117 for both sets from the authors.
