Reason: no-channel-map - the TMT10plex channel to sample/treatment assignment is not stated in any readable source.
Unblock: submitter supplies the channel table for TMT-1, TMT-4, TMT-6, TMT-7 and TMT-9 and identifies the 15a4tmt7_untargeted files; a curator can first check the paper's Supplementary Dataset in a browser.

PXD045712 (doi:10.1038/s41589-023-01527-8) is the unenriched TMT10plex data of the study (the enrichment data is PXD045715). The deposit has 106 raw files and 5 Proteome Discoverer .msf files.

Sources checked
- PRIDE record and file list: no sample or design file.
- Paper text (PMC author manuscript PMC11228132): sample preparation and treatments, no channel assignment.
- Study definitions inside all five .msf files (read by HTTP range requests): samples carry default names "<file set> - [channel]", no factors. Folder names give experiment conditions only, e.g. TMT-1_Bcell_DMSO-AJ230-AJ218_10uM_16hr, TMT-4_DMSO-AJ230-AJ218-Baf_MouseBcells_4hr, TMT-6_DMSO-AJ230-AJ218_10uM_hBcells_16hr, 15A4_TMT7, Y11 (TMT-9). Their order is not a channel map.
- Supplementary files: not retrievable (Europe PMC not open access, PMC HTML challenge page, publisher HTTP 503, bioRxiv HTTP 429). Not worked around.
- sdrf-tools channel-evidence: found only the PRIDE record.

Other points for a later annotation
- TMT-4 is mouse B cells; the PRIDE record lists Homo sapiens only.
- 15a4tmt7_untargeted_1..9.raw are not listed in any .msf study.
