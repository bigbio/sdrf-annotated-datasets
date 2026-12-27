# PXD043647: BLOCKED (failed second independent review)

## Reason
All 18 raw files are annotated and validate, but the second independent agent review, after the one repair pass,
failed on one important finding, so the file is not promoted to `datasets/`.

Open finding: `comment[sdrf annotation tool]` says `manual curation` although an agent produced the file.

## What would unblock it
- Set `comment[sdrf annotation tool]` to `NT=sdrf-annotate;VV=v0.3.0` and update the evidence claim.
- Minor, from the same review: record that the deposited search used the Trypsin/P rule; add evidence claims for
  `characteristics[disease]` and `source name`; state that geographical origin means the snakes' lineage.
- Record a revise entry and have the file reviewed again.
