# PXD020350: blocked

Reason: contradicting-evidence (then no-channel-map). The only statement of the iTRAQ 8plex channel map is Figure 1 of the paper (doi:10.3389/fmars.2020.00605). The supplementary Scaffold exports and differential protein tables of the same paper do not fit it (39 of 104 matched entries reproduced under the Figure 1 order, 82 under another order; see evidence/channel_check.txt). The alternative rests on undefined column codes and on data content, so it cannot be used either.

Unblock: the submitter states, for each of the two iTRAQ experiments, the treatment and parental phenotype in each channel (113-119, 121) and defines the family and B/C/H codes used in Data_Sheet_2.

Known and ready once unblocked
- 90 raw files = 2 experiments (acquisition prefixes 20160616 and 20160619) x 3 technical replicates (a, b, c) x 15 SCX fractions; 8 channels, 720 rows.
- Each channel is a pool of 3 juvenile brains; the two experiments are the two family lines (biological replicates).
- Check the cysteine modification: the paper says MMTS, the inspected Mascot result says Carbamidomethyl.
