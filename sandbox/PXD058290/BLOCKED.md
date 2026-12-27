# BLOCKED: PXD058290

Reason: metadata-missing, failed-review
Unblock: the submitters say what the `DMT1` and `DMT2` samples are, or a maintainer decides to leave their two rows out

## Open point
- No source describes `DMT1` and `DMT2`, so their organism part is `not available`. The curation rules of this repository (`sdrf-tools rules`) require an organism part, so the SDRF cannot move to `datasets/` as it is.
- Checked: PRIDE record and file list, the paper and its supplementary text and spreadsheets (figure images not inspected), the RNA-seq sample titles for GSE282539 (ENA), `txt.rar`, and the run metadata inside the two archives (sample ID only, empty description).

## Open findings of the last independent review (FAIL)
The review agreed with `not available` for `DMT1`/`DMT2`. It left these open:
- `liver` on the 28 iPSC-line rows (day-0 iPSCs in particular) has no source for a tissue of origin.
- The search settings on the `DMT2` row are copied from the other runs; `DMT2` is absent from the deposited `summary.txt`.
- The article text and `txt.rar` were not available to that review, so values resting on them were not re-verified.

## Also noted
- `DMT1` identifies far fewer protein groups (675) than the other runs (about 2,750-3,360) and is dominated by laminins and nidogen, so it may be matrix with little cell material. This is an inference, not a source.
- The deposited `.RAW` files are RAR archives of Bruker `.d` folders; names are kept as deposited.
