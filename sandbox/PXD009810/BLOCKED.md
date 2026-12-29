# PXD009810: BLOCKED (partial)

Reason: no-channel-map. The 24 nectary fractions (20160614_REC-1574_Fr_01-24.raw) are one iTRAQ 8-plex pool of 2 female and 5 male single-flower samples, and no source says which reporter channel holds which sample.

Sources checked: paper (PMC6034135) and its five supplementary tables, PRIDE record and file list, deposited mzTab and mzIdentML results, raw method header of fraction 01, the submitter's dissertation (https://dr.lib.iastate.edu/handle/20.500.12876/31337).

Unblock: the submitter provides the reporter channel (113-121) to sample (sex, flower) map of experiment REC-1574.

Partial file: PXD009810-nectar.sdrf.tsv (2 pooled nectar runs, label free; male/female from the folder names in the deposited result paths). `sdrf-tools rules` reports a label blocker on it because the record states iTRAQ, which applies to the nectary runs only.
