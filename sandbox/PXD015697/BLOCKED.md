# PXD015697: blocked by a repository check

The SDRF passed `parse_sdrf validate-sdrf` and an independent review. It is here because the review gate
(`.github/scripts/sdrf_review.py`, check `instrument_cannot_write_data_file`) rejects a Bruker instrument with
data files ending in `.raw`.

The 14 `.raw` files are genuine: they are Bruker `fid` time traces that the submitter renamed. Each deposited peak
list matches exactly one trace (correlation 0.995 to 1.000). Changing the instrument or the file names would make
the SDRF wrong.

To unblock: an exception for renamed Bruker files in the review gate. Then remove `blockers` from the evidence
manifest and move the folder to `datasets/`.
