# PXD043209: not ready for datasets/

The text below is the annotating agent's report.

# PXD043209
Status: BLOCKED (TMT channel-to-sample map not established). No SDRF built.

166 raw files, six multiplexed sets (TMT11plex and TMTpro 16plex), human cell lines (1BR3, HEK293TN, U2OS, 786-O, RPE1) with PBRM1 knockouts and mouse B16-F10.

Sources searched:
- PRIDE record and file list: no sample sheet or channel table.
- The six deposited pdStudy files: default sample names per channel, no study factors.
- Deposited protein tables (sets with 2020-2022 dates): channel columns labelled "Sample" only.
- Paper (PMC11865495), supplementary PDFs (MOESM1-3) and source data (MOESM4): no channel assignment. Only PBRM1 scaled abundances for a few lines (U2OS, B16-F10), which cannot map all channels of all sets.
- sdrf-tools channel-evidence: failed twice (Europe PMC HTTP 500).

Unblock: a table from the authors giving cell line, clone and replicate for every channel of every set.
