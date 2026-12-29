# PXD029073 - BLOCKED (draft SDRF, one review missing)

Fission yeast, time courses of S-CDK and M-CDK induction, two TMTpro 16-plexes, 48 raw files (PMC9279155, PMID 35676478, doi 10.1038/s41586-022-04798-8).

## Why blocked

The draft failed three independent reviews (`failed-review`), which is the limit for this work. Each round found something new, and each finding was corrected. The last corrections have not been reviewed:

- Channel 126 of Experiment 4 is now a reference of unknown culture. Before, it was written as the eighth time point of the cut12 wild type. The published values (MOESM5) are scaled by this channel.
- The genotype of strain SB228 is written as in the strain table.
- Three statements of the evidence manifest were corrected.

## What is supported

- Files, experiments, fractions and methods: the sample names in the raw headers.
- Channels of Experiment 1: exact match of MOESM4 with the deposited Perseus session.
- Channels 127N to 134N of Experiment 4: numerical match of MOESM5 with the deposited Perseus session.

## Open questions for the authors

- Which culture is in channel 126 of Experiment 4?
- What are the times of the samples of Experiment 4?
- Was the restrictive temperature 36 or 36.5 °C?

## What would unblock it

One more independent review that ends with PASS. Then remove `blockers` from the evidence manifest and move the folder to `datasets/`.
