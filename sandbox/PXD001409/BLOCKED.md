# PXD001409: Brassica napus drought stress, iTRAQ 8-plex

Reason: the iTRAQ reporter-ion to sample map is not publicly available (only 113 = control day 3 is stated).
Unblock: provide the channel-to-sample table for both iTRAQ sets (paper Methods, closed access, or the submitter).

## Checked
- PRIDE record and file list: 32 raw files, 2 pep.xml search files; no design or sample sheet.
- Search logs: Proteome Discoverer 1.3 SEQUEST, iTRAQ 8plex, Q Exactive study. Raw files D1-D16 belong to set 1 and D17-D32 to set 2. The logs name no samples per channel.
- ACS supplement (figshare, doi:10.1021/pr501323d.s001-s013): Supplementary Table 1 caption gives "CD-3:113.1" as an example for control at day 3; no other channel is assigned. Tables give drought/control ratios for days 3, 7, 10 and 14 only.
- Paper full text: closed access, no PMC copy; not read.

Days 5 and 12 are mentioned as harvest points in the PRIDE protocol, but the quantitative tables cover days 3, 7, 10 and 14. A four-day, control/drought design would fill eight channels, but the order of those channels is not stated and is not assumed here.

## Discrepancies to resolve on unblocking
Search logs versus PRIDE protocol: Carbamidomethyl (C) vs MMTS; fragment tolerance 0.01 Da vs 0.5 Da; missed cleavages 2 vs 1.
