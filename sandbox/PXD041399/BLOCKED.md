# PXD041399, TMT runs - BLOCKED (failed review)

Ultrasensitive proteomics of mouse oocytes and zygotes. The label-free runs of this project passed review and are in
`datasets/PXD041399/` (`-dda` and `-dia`). This draft covers the six TMT runs (40 rows) and passes `parse_sdrf validate-sdrf`.

## Why it is here
Two independent reviews failed, the limit for this batch. The finding of the first round (the two TMT8plex runs are two
sets, not two injections of one set) is fixed. One important finding is open:

- Rows 1-24 (TMT6plex) give 20 ppm as precursor and fragment tolerance. The paper states 20 ppm only for the calibration
  tolerances of SpectroMine; the main-search tolerance is not stated anywhere.

## What unblocks it
1. Set both tolerance columns to `not available` in rows 1-24, or cite a deposited search setting.
2. Recommended: add `comment[technical replicate]` = 1; every run comes from its own vial.
3. Get a new independent review, remove `blockers` and move the three files to `datasets/PXD041399/`.
