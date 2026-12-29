# PXD008071 blocked

Reason: no-channel-map. No public source assigns a plasma sample (subject, stage, meal time point) to a TMT6 channel of any set. The paper says only that samples were randomized labeled with six-plex TMT. Deposited search output names experiments by set and fraction (1, 3, 4, 5, 6, 8, 9, 10, 12, 14, 15, 16, 17, 18, 24, 25, 27, 28, 30; 19 sets, 114 channels) with no sample annotation, while Table S1 reports 228 sample columns (19 subjects x 4 stages x 3 meal time points). The set numbers are not tied to subjects, and the content of the four 20141021 EqVol reporter-ion runs is not described.

Unblock: Submitter or authors provide, for every TMT set (including what the EqVol runs contain), the sample in each of channels 126-131 (subject, group, stage, meal time point, or pool), and how the 228 Table S1 samples relate to the 19 sets.

## Checked

- PRIDE record and file list (114 fraction raw files plus txt.rar): https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD008071
- Paper (PMC5835566): https://doi.org/10.1016/j.ebiom.2018.01.018
- Supplements mmc1.pdf (methods), mmc2.xlsx (Table S1), mmc3.xlsx (Table S2, headers): https://ars.els-cdn.com/content/image/1-s2.0-S2352396418300227-mmc1.pdf
- txt.rar members summary.txt, parameters.txt and the proteinGroups.txt header: https://ftp.pride.ebi.ac.uk/pride/data/archive/2017/12/PXD008071/txt.rar
- Header strings of four raw files (no sample or channel information seen).
- Europe PMC supplementaryFiles returned HTTP 500; the same supplements were read from the publisher CDN.

## Notes for a later annotation

- Deposited parameters.txt reports MaxQuant 1.5.2.8 and 20 ppm FTMS fragment tolerance; PRIDE and supplement report MaxQuant 1.3.0.5 and 0.5 Da.
- PRIDE protocol describes CID ion-trap MS2 on the Velos; the supplement and the raw method name indicate HCD.
- Only raw-file headers were read, not full instrument methods.
- Each set was run in three fractions on both instruments; MaxQuant merged the Q Exactive runs into the Velos experiment names, so both are the same labeled mixture.
