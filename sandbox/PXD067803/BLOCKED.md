# PXD067803 - BLOCKED (failed review)

Dataset: Mat2a knockdown in mouse skin pericytes (PRIDE, label-free DDA-PASEF). 6 raw files, all assigned to a sample.

## Why blocked
- Two independent reviews failed, both on `characteristics[sex]`. The first asked for `female`, because the Reporting Summary of the paper says that all animals were female.
- The second found that the data contradict this: the Y-linked proteins Ddx3y (Q62095) and Eif2s3y (Q9Z0N2) are quantified in all six runs of the deposited `proteinGroups.xlsx`.
- The column is now `not available`. The corrected file passes validation but has not been reviewed again, because the batch allowed two failed rounds.

## Needed to unblock
An independent review of the current SDRF. No other finding is open. Then remove `blockers` from the evidence manifest and move the folder to `datasets/`.

Public evidence: https://www.ebi.ac.uk/pride/archive/projects/PXD067803, https://doi.org/10.1038/s41467-025-65659-2.
