# PXD056704 - BLOCKED (T cell file failed independent review)

Chemical proteomics of primary human T cells and Jurkat cells with TMT, drafted as two SDRFs: tcell (2186 rows) and jurkat (120 rows).

Reason: the T cell SDRF failed two independent reviews. The first round's findings (probe and enrichment on the site-of-labeling runs, source names, biological replicates) were repaired. The second review found that in the eight 6-plex scout runs, the DMSO/DMSO channels of the KB02 and KB05 experiments share replicate numbers although they are different source names (192 rows). The Jurkat SDRF passed review and is kept here so the dataset stays together.

Unblock: a curator numbers one probe's runs 3 and 4 in each cell state (or shows that the sample is shared and uses one source name), updates the manifest claim and has the T cell file reviewed again, then promotes both files.

Not annotated: `09152021_EV1_56A_01.raw` and `09152021_EV1_56B_01.raw` are label-free runs of recombinant ITK; a purified protein has no organism part, which the curation rules require.

https://www.ebi.ac.uk/pride/archive/projects/PXD056704
