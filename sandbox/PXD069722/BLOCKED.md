# PXD069722 - not ready for datasets/

The draft SDRF here (8 rows) failed two independent review rounds, so it stays in sandbox. It has no review approval.

## Round 1
No `comment[file uri]` column, so the `.d` folder names could not be traced to the deposited RAR files. Repaired in the draft.

## Round 2 (open)
`comment[modification parameters]` probably lacks `Acetyl (Protein N-term)` (variable) on all 8 rows:

- In `peptides.txt`, `AGGEAGVTLGQPHLSR` starts at protein position 2, has no M, K or C, and still has two modified forms.
- Matching peptide masses to precursors in `analysis.tdf` (10 ppm, same charge), 11 of 284 protein N-terminal peptide/charge pairs matched only at +42.0106 Da, against none of 3469 internal pairs.

This is an inference: no search parameter file is deposited.

## Also uncertain
- What `blk` means is assumed (blank control); those runs have intensities and peptide counts at or above the EU runs.
- Whether runs 1 and 2 are biological replicates is not stated.
- Only the Hep3B half of the study is liver (AGS is gastric).

## What would unblock it
Add the N-terminal acetylation (ideally confirmed by the submitters or a deposited parameter file) and run a fresh independent review.
