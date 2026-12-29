# PXD011206: blocked

Reason: no-channel-map. No public source assigns the six iTRAQ channels (113, 114, 115, 117, 119, 121) of either 10-fraction set (run2, run3) to strains; biological replicates and the difference between run2 and run3 are not stated either.

Unblock: the submitters supply a channel-to-strain-and-replicate table for run2 and run3 (or the Proteome Discoverer study definition that carries those names) and confirm which strains are in the deposit.

## Checked
- PRIDE record and file list, and README.txt. The record names NNA038, NNA048, YM001, HN016 and HN016_KO_D2.
- PMID 31449567 (PMC6709914, HN016 vs YM001) and its supplementary file S1 (transcriptome statistics only).
- PMID 32423070 (PMC7278441, NNA048 vs NNA038), which also cites PXD011206.
- Proteome Discoverer exports: channel 113 is "Control", the other five are "Sample"; no sample names.
- Raw header of run2_1 and run3_1: instrument method Q Exactive HF-X; no strain or channel information.

## Established for a later annotation
- Streptococcus agalactiae; iTRAQ 8-plex reagents, six channels used; Q Exactive HF-X; two sets of 10 high-pH fractions.
- Search (papers): Proteome Discoverer 2.2, 10 ppm and 0.02 Da, fixed carbamidomethyl, variable oxidation (M), N-terminal acetylation, iTRAQ8plex (Y, K), up to 2 missed cleavages. The exports also show iTRAQ8plex at the N-terminus. The enzyme (trypsin) is given in the PRIDE record.
