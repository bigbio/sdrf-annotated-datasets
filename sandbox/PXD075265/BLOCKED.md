# PXD075265 - BLOCKED

Reason: validation-error
Unblock: a repository review rule that accepts Bruker data deposited as tar archives under a `.raw` name, or a deposit of the same runs under Bruker archive names (for example `.d.tar`)

## What fails

The repository review gate (`.github/scripts/sdrf_review.py`) reports
`instrument_cannot_write_data_file` for all 6 rows. It reads the `.raw` suffix
of `comment[data file]` as a format that a timsTOF cannot write.

The annotation is not known to be wrong. The six deposited `ovary_*.raw` files
are tar archives of Bruker `.d` folders (the first bytes of
`ovary_control_1.raw` are a tar header for `B1_S1-B1_1_16314.d/`), and
`analysis.tdf` gives timsTOF Pro 2 in all six runs (see the evidence manifest).

## What is established

The draft SDRF, evidence manifest and provenance record next to this note
passed `parse_sdrf validate-sdrf --use_ols_cache_only` and an independent agent
review. `comment[data file]` keeps the deposited file names.
