# PXD036478 - BLOCKED

**Project:** Adenosine-rich extract of Ganoderma lucidum in high-fat-diet ApoE-/- mice; liver proteome, acetylome and
crotonylome (Bruker timsTOF Pro, label-free). https://www.ebi.ac.uk/pride/archive/projects/PXD036478
Publication: https://pmc-oa-opendata.s3.amazonaws.com/PMC9586985.1/PMC9586985.1.txt

## What is established
- 18 raw files: sample codes s1, s2, s3, z5, z6 and z7, each in three arms (`HD242LQ` proteome, `HD242LPAc` acetylome,
  `HD242LPCr` crotonylome). The same codes are the MaxQuant experiment names in the deposited searches.
- The paper compares two groups of male ApoE-/- mice on a high-fat diet: distilled water, or the extract (AEGL).

## Why no SDRF is proposed
Neither the deposit nor the paper says which codes belong to which group. The only route found was comparing the
deposited LFQ values of the proteome arm with the direction of change that paper Table S1 prints per protein: z = AEGL
and s = water agrees for all 19 proteins listed. That is an inference from abundance, so it is not used to assign
samples.

It would also be assumed that a code means the same animal in all three arms.

## What would unblock it
A statement from the authors, or a sample sheet, saying which of s1-s3 and z5-z7 received the extract.
