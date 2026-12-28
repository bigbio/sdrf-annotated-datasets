# PXD075165 - BLOCKED

Reason: no-channel-map. No public source says which TMT10 channel holds which of the ten samples.
Unblock: the submitter supplies the channel (126 to 131) of each of samples 1-10, and ideally the identities of Compounds 1-3.

## What was checked

- PRIDE record and file list (https://www.ebi.ac.uk/pride/archive/projects/PXD075165): samples are numbered 1-10 (1-2 Compound 1, 3-4 Compound 2, 5-6 Alpibectir, 7-8 Compound 3, 9-10 DMSO); no channels. No design or sample sheet is deposited.
- Paper (PMC13234193, doi:10.1038/s41467-026-71460-6): TMT10 labelling, alpibectir and DMSO cultures in duplicate; no channels, no Compounds 1-3.
- Supplementary Information, Supplementary Data 1 and its description, reporting summary, peer review file, Source Data: no channel assignment found. Supplementary Data 1 has ratio columns for alpibectir n=1, n=2 and DMSO n=1, n=2 only.
- ArrayExpress E-MTAB-16253: transcriptomics, a different experiment.
- The ten Mascot result files: each names one of the ten fractions (C01-C10) and gives the search settings. Reporter ions were not found in the peak list of F405161.dat, so the published ratios could not be traced back to channels from it. Raw archives (about 4.7 GB in total) were not downloaded.

Assigning sample n to the n-th channel would be a guess from listing order and was not done.
Even with the raw reporter intensities, the data could at most single out alpibectir and DMSO channels, not tell Compounds 1-3 apart.

## Partial files

- samples.tsv: the ten samples as described, channel left empty.
- technical.tsv: acquisition and search settings for a later build.
