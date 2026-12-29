# PXD043429: draft SDRF held in sandbox

Reason: no-sample-map. No source states which raw file belongs to which sample (Rice_N).

Unblock: the submitter confirms the raw file analysed as each of the MaxQuant experiments Rice_1 to Rice_9.

## Review status

The draft SDRF passed independent adversarial review (verdict PASS, three minor findings). It is held here because the
sample-to-file links rest on matching numbers (Rice_N to Riso_N .raw), which no deposited file or public text states.

## What the data-based check showed

Peptides identified by MS/MS in experiment Rice_i (those with MS/MS in at most 1, 2 or 3 experiments; mass and charge
from the deposited Peptides sheet) were matched at 10 ppm to the MS2 precursors of all nine raw files. In all three
sets the best file for Rice_i was Riso_i, for i = 1 to 9. With peptides unique to one experiment, the matching file
reached 59 to 87 percent (only 4 peptides for Rice_2) and every other file 40 percent or lower. This is precursor
matching, not a re-search, and is not a statement by the submitter.

Some original file names in the raw headers carry other numbers: Riso_2 (Latte_4_riso), Riso_3 (Latte_16),
Riso_4 (21), Riso_5 (27) and Riso_8 (Riso_10).

## What the submitter must confirm

- That Riso_1 to Riso_9 .raw are the runs reported as experiments Rice_1 to Rice_9, or the correct file for each.
