# PXD012444 - BLOCKED (four reporter channels unassigned)

iTRAQ study, 49 raw mzML files in two sets, drafted as a 4-plex SDRF.

Reason: the independent review found the data are iTRAQ 8-plex: reporters 117, 118, 119 and 121 are populated in both sets and the lysine reporter-tag ion is at the 8-plex mass. The draft therefore misses half of the channels and names the wrong reagent. No source read states what channels 117-121 contain, so they cannot be filled in. The included SDRF is that failed draft; do not use it.

Unblock: the submitter states the sample in each of the eight channels. Then rebuild with 8 rows per file, use `NT=iTRAQ8plex;AC=UNIMOD:730`, renumber fractions from the peak-list titles (eight files are MS1-only survey jobs) and review again.

Also: Supplementary Tables 1, 2 and 4 are downloadable from the PMC open-access bucket (PMC6710680.1) and were not used by the draft.

https://www.ebi.ac.uk/pride/archive/projects/PXD012444
