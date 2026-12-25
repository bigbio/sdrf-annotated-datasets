# PXD028952

Status: BLOCKED. No SDRF built.

The deposit is a two-set TMT10plex experiment (24 HILIC fractions per set; files GB+GC = set 1, GF+GG = set 2). The paper says channels 127N-129C carry samples and 131 a pool, but no source states which channel is which genotype (WT or alpha2+/G301R).

Sources checked: PRIDE record; paper (PMC9075430); supplements s001-s004; the Proteome Discoverer study definition inside the deposited pdResult (channels are only typed "Sample" or "Control", no study factors). sdrf-tools channel-evidence did not finish within the time limit.

Also unresolved: the raw files are named "Vladimir_Brain_*" and PRIDE says organism part brain, while the title, description and paper describe left ventricle of heart.

To unblock: the submitter's channel-to-animal table for both TMT sets, and confirmation of the tissue.
