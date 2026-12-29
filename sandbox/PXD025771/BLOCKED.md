# PXD025771: BLOCKED

Reason: iTRAQ 8-plex with +P and -P soybean root samples in three biological replicates each. No source read states which reporter channel holds which sample: not the PRIDE record, the three supplementary files, nor the quantification method in the deposited .msf (all ratios are n/113, no sample names). The article text is closed access and was not read.

Unblock: A statement of the sample (condition and replicate) in each iTRAQ channel, including which two channels are unused or hold something else, and whether the three raw files are repeat injections of one labelled mix or something else. (Submitter or corresponding author, or anyone with access to the Methods of doi:10.1016/j.plaphy.2021.08.007 if it states the channels.)

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD025771 (3 raw files, 1 .msf; no sample sheet)
- Article: https://doi.org/10.1016/j.plaphy.2021.08.007 (closed access; abstract only)
- Supplementary: https://ars.els-cdn.com/content/image/1-s2.0-S0981942821004162-mmc1.pdf (search parameters, primers), https://ars.els-cdn.com/content/image/1-s2.0-S0981942821004162-mmc2.xlsx (LP/HP ratios per phosphopeptide), https://ars.els-cdn.com/content/image/1-s2.0-S0981942821004162-mmc3.pdf (Figure S1)
- Deposited search result: https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/06/PXD025771/P17950_B_180125080353.msf (quantification method has no sample names or study factors)
- `sdrf-tools channel-evidence PXD025771`: no channel statement found

## Possible lead, not used
Comparing per-channel reporter intensities in the .msf with the LP/HP ratios in mmc2 might show which channels group together.
That would be a back-inference, not a stated channel map, so it was not used to assign samples.
