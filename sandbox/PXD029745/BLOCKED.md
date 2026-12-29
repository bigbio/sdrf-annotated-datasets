# PXD029745 - BLOCKED (no TMT channel map)

Mouse kidney proteome (db/m and db/db mice, with and without nicotinamide riboside), TMTpro 16-plex,
Orbitrap Fusion Lumos, 24 basic-pH fractions (`Mouse_Kidney_25p_F01.raw` to `F24.raw`).
Paper: https://doi.org/10.1016/j.jbc.2023.104975

## Why no SDRF
No public source says which mouse or group is in which reporter channel.

## Tried
- PRIDE project record and full file list (24 raw files, one .msf, one FASTA; no design file).
- Paper full text and supplements mmc1-mmc3 (no channel table, no proteomics sample sheet).
- First 80 MB and last 60 MB of `Mouse_Kidney_25p_F.msf`: TMTpro 16plex method with 16 channels; samples are
  named only `Mouse_Kidney_25p_F - [126]` ... `[134N]`. The default SampleType "Control" on 126 is not a group assignment.

## What would unblock it
The channel-to-mouse table (channel, genotype, diet) or the Proteome Discoverer study file.
