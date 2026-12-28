# PXD021031

Reason: The deposit is TMT11plex for two cell lines (MDA-MB-468, T-47D), but no public source assigns samples (condition, replicate) to reporter channels, or states which raw-file set (1st set / set2) is which cell line. The PRIDE file list has no design or sample sheet. The paper and its supplements give no channel layout. The study definitions of the two full-proteome .msf files hold only default names ('<file> - [channel]') and no factors; 126 is typed Control, the rest Sample.

Unblock: Submitter supplies, per TMT set, the cell line and the channel-to-sample table (control, ARHGEF17 knockdown, PLA2G16 knockdown, replicate, content of the unused channels), and confirms whether the knockdown was shRNA or siRNA, or deposits the .pdResult or sample sheet that holds it.

Checked:
- PRIDE record and file list (80 raw, 4 msf): https://www.ebi.ac.uk/pride/archive/projects/PXD021031
- Paper: https://europepmc.org/article/PMC/PMC8149807
- Supplements mmc1-mmc4: https://pmc-oa-opendata.s3.amazonaws.com/PMC8149807.1/mmc1.pdf (and mmc2.xlsx, mmc3.xlsx, mmc4.pdf)
- Study definitions of https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/04/PXD021031/270718_PR996_MIG_1st_set_Full_proteome_Lumos.msf and https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/04/PXD021031/310718_PR996_MIG_2nd_set_lumos.msf

Not read: study definitions of the two phosphoproteome .msf files.
