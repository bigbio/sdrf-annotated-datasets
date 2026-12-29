# PXD012670 blocked

Reason: files-missing. The deposit's checksum file Rawdata.md5 lists five archives (Rawdata_1 to Rawdata_5), but only Rawdata_2, Rawdata_4 and Rawdata_5 are in the PRIDE file list and FTP directory. Rawdata_1.tar.gz and Rawdata_3.tar.gz are absent, so part of the fractionated iTRAQ 8-plex set cannot be listed. Also spec-limitation: Each deposited tar.gz holds several Thermo raw runs (at least two members seen in each: P170470_13 and _14, P170470_20 and _3, P170470_6 and _7). comment[data file] can only name a deposited file, so one row per run and channel cannot be written; a row per archive would merge several fractions into one run.

Unblock: the submitter deposits all runs as individual raw files, including those in Rawdata_1 and Rawdata_3.

Kept: channel_map.tsv (113 SCd_1, 114 SCd_2, 119 SCK_1, 121 SCK_2, 117 FCd_1, 118 FCd_2, 115 FCK_1, 116 FCK_2), evidence/archive_members.txt.
