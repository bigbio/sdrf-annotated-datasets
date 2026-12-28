# PXD034885

Reason: no-channel-map. The six TMT6plex channels cannot be assigned to the immature (stage I) and mature (stage II) quinoa seed samples or to their three biological replicates.
Unblock: the submitters state the sample (stage and replicate) labelled with each of TMT 126, 127, 128, 129, 130 and 131.

Checked:
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD034885 (Raw_data.zip and allPeptides.txt only; no sample sheet).
- Paper, https://doi.org/10.3389/fpls.2022.975073 (PMC9678934): three replicates per stage, no channel assignment. Supplementary tables S1-S5 use IS_1-3 / MS_1-3 or summary ratios, not reporter channels. Table S6 and Image 1 were not read.
- mqpar.xml inside Raw_data.zip: TMT6plex, 18 fractions, empty experiment names.
- Instrument method and identification in 1.raw: no sample information found.

The draft PXD034885.sdrf.tsv has 108 rows (6 channels x 18 fractions) with channel-neutral source names; developmental stage is "not available" and there is no factor value or replicate column.
