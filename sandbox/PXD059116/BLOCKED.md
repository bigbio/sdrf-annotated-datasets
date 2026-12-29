# PXD059116 - BLOCKED for 7 of 32 TMT channels

21 samples and the two reference channels are annotated in `datasets/PXD059116/` for all 90 raw files. These channels are not:

- plex 1: channels 12, 13, 14 (TMT132N, TMT132C, TMT133N)
- plex 2: channels 11, 12, 13, 14 (TMT131C, TMT132N, TMT132C, TMT133N)

## Why
The deposited design file marks them "not used". The search output shows that they are not empty: their summed reporter intensities are as high as those of the annotated channels. Only channel 15 (TMT133C, not listed in the design file) is empty.

## What was checked
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/02/PXD059116/Experimental_design.txt
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/02/PXD059116/PhosphoSTYSites.txt (reporter intensities, first 6 MB)
- Paper doi:10.1053/j.gastro.2025.08.018 and its Supplementary Materials and Methods: only the four treatments of the annotated samples are described.

## What is missing
The identity (cell line, treatment, time) of the seven samples in these channels.
