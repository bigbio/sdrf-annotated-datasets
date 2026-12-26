# PXD037007: held in sandbox after two failed independent reviews

The SDRF here is complete (204 rows) but has not passed review. The changes made after the second round
have **not been independently reviewed**.

## Review round 1 (FAIL)

- `comment[chromatography duration]` was a flat 1260 s; the runs span about 1258.2 to 1259.2 s. Replaced
  with the observed value of each run.

## Review round 2 (FAIL)

- Important: `characteristics[biological replicate]` was 1 on all 204 rows although each is a different
  donor. Now numbered within each study group (not reviewed).
- Minor: `comment[technical replicate]` was absent. Added as 1 (not reviewed).
- Minor: the PRIDE instrument field (timsTOF) differs from the raw files (timsTOF Pro). Recorded as a
  limitation (not reviewed).
- Minor: some manifest claims rest on the first reviewer's reading of the raw files and cite a per-run
  table that is not shipped here. Not changed. The second reviewer re-read all 204 runs and the values matched.

## For a maintainer

- The deposited run `..._1_S1-A1_1_2165` has no row in the patient table and therefore no row here.
- A further review could promote this file to `datasets/`.
