# PXD020391 blocked

Reason: no public source maps the IBT10plex channels to the nine samples (mycelium, primordium, developed fruiting body; three replicates each). Secondary: raw files 19P0476_6 to _9 were not found in the deposit.

Unblock: the submitter provides the channel-to-sample table (including the unused channel) and the missing raw files or an explanation.

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD020391 (no sample sheet or design file; experiment type listed as SWATH MS, which conflicts with IBT labelling).
- Paper (full text): https://doi.org/10.1016/j.csbj.2020.07.014
- Supplements: https://pmc-oa-opendata.s3.amazonaws.com/PMC7419252.1/mmc1.xlsx (Tables S1-S14, first rows read and text searched for channel names) and https://pmc-oa-opendata.s3.amazonaws.com/PMC7419252.1/mmc2.docx (figure legends).
- Search output: the first 300 kB of the Mascot .dat and the peptide summary at https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/09/PXD020391/ ; no sample names found.
- Tar member headers of Rawdata_1.tar to Rawdata_4.tar at https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/09/PXD020391/
- Not read: the body of 19P0476_all.mgf (3.5 GB). The paper links no code or data repository other than PRIDE.

## Possible but not done
Reporter intensities from the MGF could be compared with the Table S10 ratios to reconstruct the stage of each channel. That would be a reconstruction, not a stated map, and needs a curator's decision.
