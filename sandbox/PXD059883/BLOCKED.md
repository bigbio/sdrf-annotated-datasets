# PXD059883: incomplete (sandbox)

## Reason
9 of the 24 runs cannot be annotated: E2_ColID498_3206_04-06, 10-12 and 16-18.

- The deposit has 18 sample runs, but the only sample table (Supplementary Table 5) has 9
  wild-type samples: runs 01-03 (15 C), 07-09 (20 C) and 13-15 (25 C).
- The PRIDE record, the paper, the DIA-NN log and report, and the raw headers name no
  genotype, treatment or temperature for the other 9 runs.
- Raw headers show one sample per plate position (01-18 on GE4 to GF9) and an acquisition order that
  runs through runs 01, 04, 07, 10, 13, 16 and then 02, 05, ... This fits six groups of three.
- CAT-4 (a cold-induced protein) in the DIA-NN report suggests that 04-06, 10-12 and 16-18
  resemble the 15, 20 and 25 C groups, but their profiles differ from the wild-type groups.
  A second strain or condition is possible. This is a hint only and was not used for annotation.
  The paper also studies trpa-1(ok999) worms, but nothing links them to these runs.

## What would unblock it
A run-to-sample list for runs 04-06, 10-12 and 16-18 (genotype or treatment, temperature, replicate)
from the submitting facility or the authors.
