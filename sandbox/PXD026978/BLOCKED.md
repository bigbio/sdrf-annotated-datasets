# PXD026978: not ready for datasets/

The text below is the annotating agent's report.

# PXD026978: BLOCKED (no SDRF built)

Deposit: mouse medial amygdala, Foxp2+/- vs control, male and female, TMT sixplex, Q Exactive HF, 26 raw files. Paper: PMID 34421555, PMC8374433.

## Why blocked
- No channel-to-sample map: the paper only says each sample got one tag.
- The files form three sets (03182019-s1-4, 06282019-b2-S1-6, 11202019-b3-S1-2). The paper describes 8 pooled samples (n=2 per sex and genotype). How samples were distributed over the three sets is not stated; the set names suggest 4, 6 and 2 samples (inference from file names).
- Supplementary Table 1 gives ratio columns for mtF2, mtF3, mtM1, mtM2 and their controls, with no channels or set membership.

## Sources read
PRIDE record and file list; full text; Table_1.xlsx; acquisition headers of one raw file per set.
Not read: the three deposited .msf files (2.7-5 GB each; processing results, not a study design file); the second part of the publisher HTML page.

## What would unblock
An author table of set x TMT channel x pool (genotype, sex).
