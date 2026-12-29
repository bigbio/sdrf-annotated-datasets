# PXD028799: BLOCKED (no-channel-map)

Reason: No source read says which sample each TMT tag holds in any of the four 11-plexes (HAQ1-HAQ4). Only the bridge channel (TMT131C) is stated.

Unblock: The submitter provides a plex x tag table (WT or hTERT, passage/time point, replicate). A curator may first inspect the Git LFS table data/proteomics/Proteomics_raw_proportions_RS_and_tert.txt in the authors' code repository; it may hold per-sample columns without plex or tag.

Checked:
- PRIDE record, file list, README: 48 raw files (4 plexes x 12 fractions), no design or search files.
- Paper methods (PMC8933007): 131C bridge; other tags used for individual samples, unassigned.
- eLife Figure 1 source data 1: sample manifest, no tags or plexes. Figure 3 source data 1: replicate-averaged values.
- Code repository (Software Heritage copy cited by the paper): averaged tables; per-sample table is an LFS pointer only, not retrieved.
- First 3 MB of the first raw file of each plex: no sample-to-tag information.
- Not completed: Europe PMC supplementaryFiles returned HTTP 500 (the eLife source-data files were read from the publisher instead); `sdrf-tools channel-evidence` timed out twice.
