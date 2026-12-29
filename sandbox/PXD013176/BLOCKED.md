# PXD013176: blocked (failed-review)

SWATH runs of gene-edited zebrafish, mouse cells and butterfly wings (PMID 31645615), in three SDRF files.

- `PXD013176-vertebrates-dda` (14 rows) and `PXD013176-bicyclus-dia` (6 rows) passed the independent review.
- `PXD013176-vertebrates-dia` (25 rows), the main experiment, did not pass within three review rounds. The last round
  found no wrong value in the SDRF. It found that the manifest called a conflict resolved that is open: the paper has
  three wild-type replicates per group, the deposit has four wild-type runs for batch IS521 (AB1 to AB4).

The manifest now records this conflict as unresolved, but nobody has reviewed that change. The dataset stays together
here because the main experiment is missing without this file.

**To unblock:** one more independent review of `PXD013176-vertebrates-dia`; then remove `blockers` from its manifest and
move the folder to `datasets/`. The submitters could say whether AB4 is a fourth pool or a repeat injection.
