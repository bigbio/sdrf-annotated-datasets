# PXD018991: blocked

Reason: 8-plex iTRAQ, but no public source states which reporter channel (113-119, 121) carries which culture condition or replicate. Supplementary Fig. S2 numbers culture samples (1 control, 2 95 C, 3 65 C) but does not link them to reporter channels. The supplementary tables give only condition-versus-control ratios, and the deposited Mascot parameters and MGF files name no samples.

Unblock: The submitters provide the channel-to-sample table for this iTRAQ 8-plex: for each of 113-119 and 121, the culture condition (including any unused or pooled channel) and the biological replicate.

## Checked

- PRIDE record and file list (20 .wiff runs, .wiff.scan, .mgf, one Mascot .dat; no sample sheet): https://www.ebi.ac.uk/pride/archive/projects/PXD018991
- Paper, full text (Zhao et al. 2020): https://europepmc.org/articles/PMC7511516
- Supplementary text, Fig. S2 and Data S1-S4: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7511516/supplementaryFiles
- Deposited Mascot result (start and end read): https://ftp.pride.ebi.ac.uk/pride/data/archive/2020/09/PXD018991/F18FTSECKF1170_I-jNjvc003_rep1.dat (QUANTITATION=iTRAQ 8plex, no sample names in the part read)
- Start of one MGF file: https://ftp.pride.ebi.ac.uk/pride/data/archive/2020/09/PXD018991/P150219_2_1.mgf (spectra only)
- File lists of the companion deposits PXD018974, PXD018994, PXD019007: no sample sheet
- The paper's data availability statement cites no further design repository
- `sdrf-tools channel-evidence` could not run (Europe PMC read timeout); the sources above were read directly

The BioStudies copy of Data_Sheet_1.ZIP (https://www.ebi.ac.uk/biostudies/files/S-EPMC7511516/Data_Sheet_1.ZIP) holds figures from an unrelated study; use the Europe PMC supplementary archive.

Channel assignments were not reconstructed from reporter intensities against the published ratios.
