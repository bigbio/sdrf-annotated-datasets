# PXD068148 - BLOCKED (no SDRF built)

Reason: the TMTpro channel-to-sample map cannot be established.

- Design: two TMTpro sets, each 14 carotid plaque samples (28 specimens from 27 patients, 14 vulnerable and 14 non-vulnerable) plus a pooled reference, 12 basic-pH fractions per set (24 raw files).
- Which channel holds which plaque, which class it belongs to, which channel is the pool and which is unused is not given anywhere read:
  - both deposited pdResult files (StudyInformation, StudyDefinition XML): 16 channels per set with no factors, no sample names, no sample types other than "Sample";
  - paper (PMC12865546) and supplementary tables mmc1-mmc3: cohort summaries and protein-level results only;
  - PRIDE record.
- `sdrf-tools channel-evidence` failed on a network timeout; the sources it covers were read by hand.
- Assigning channels from abundance patterns would be a guess.

To unblock: the submitters' channel sheet for both sets (sample ID, vulnerable/non-vulnerable, pool channel, unused channel; which two specimens are from the same patient).
