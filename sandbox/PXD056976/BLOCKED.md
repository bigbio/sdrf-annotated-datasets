# PXD056976: BLOCKED

Reason: no-channel-map for 8 of 80 raw files, and contradicting-evidence for one channel (134N) of one of the six mapped run sets.
Unblock: the submitter states what the eight unsearched files hold (or that they are to be left out) and confirms channel 134N of the 070922 HEK293T set.

## Established

- The six deposited .msf files each hold a study definition with a TMTpro 16plex channel map (probe code, vehicle or staurosporine/tunicamycin, replicate 1 or 2) and a set of 12 raw files; 72 of 80 files are covered. See PXD056976.msf-study-channels.tsv.
- The paper gives staurosporine 250 nM for 3 h (MDA-MB-231), tunicamycin 10 ug/ml for 24 h (HEK293T), probes at 100 uM, and biological duplicates.
- Raw headers: the 061722 runs were acquired on an Orbitrap Fusion; the sampled runs of the other groups on an Orbitrap Fusion Lumos.

## Not established

- 091922_WL_MDA_STR_CPBDARS6_ID_1.raw to _6.raw, 061722_WL_HEK_Tuni_AJ12RS3_ID_2_2.raw and 061722_WL_HEK_Tuni_AJ12RS3_ID_5.raw: in no .msf file set.
- Channel 134N of the 070922 set: entered as "CP266 DMSO-2", the same as 133N. It was not corrected to "Tuni-2" from the pattern in the other sets.

## Limits of this search

The Europe PMC supplementary archive arrived truncated twice and the publisher answered HTTP 503 for supplementary files 3, 5, 8, 11 and 13; those were not read, nor was any part of the archive past the cut. Retrying them may help, but no source seen suggests they name raw files or channels.
