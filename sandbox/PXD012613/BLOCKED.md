Reason: the corrected draft has no passing independent review yet; the review rounds allowed for this batch are used up.
Unblock: an independent review with verdict PASS. Then remove `blockers` from the evidence manifest and move the folder to `datasets/`.

PXD012613 compares mouse MII oocytes with an F9 SILAC spike-in standard; the draft covers 57 runs (114 rows) that no other accession holds, and it passes `parse_sdrf validate-sdrf`.

- 20170530_exp0812_Michele_Oo_young_16.raw was removed: every block read from the deposited file holds only zero bytes.
- That removal shifted the fraction numbers of young_17 to young_20 by one, which the last review found. They are corrected from the file names and match summary.txt; this correction is what still needs a review.
- Entry 5 of the provenance record (review, PASS) was recorded from an unfinished report and is not valid; entry 6 holds the final verdict of that review (FAIL).
