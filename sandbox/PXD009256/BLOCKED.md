# PXD009256: BLOCKED (review failed)

C. elegans RNAi (mrps-5 alone and with drp-1, eat-3 or fzo-1), SWATH, 30 TripleTOF 6600 runs. The draft SDRF is complete and passes `parse_sdrf validate-sdrf`. It is here because the independent review failed twice, the limit for this batch.

Open finding (all 30 rows):
- `comment[scan window upper limit]` is `1200.5`. The method in all 30 `.wiff` files has 100 windows. Window 99 ends at m/z 1200.5, and window 100 (1199.5-1249.5) ends at 1249.5.

Repaired after the first review: the MS1 scan range is 360-1460 (raw method), not 399.5-1200.5 (PRIDE protocol).

To unblock: set the column to `1249.5`, record the difference to PRIDE as a conflict in the evidence manifest, remove `blockers`, get a new independent review, and move the folder to `datasets/`.

Not blocking, listed in the evidence manifest: the strain is not stated, the nine L4 runs are not described in the paper, and the group of each run comes from its name.
