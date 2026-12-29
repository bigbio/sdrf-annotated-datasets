# PXD001880

Status: draft SDRF, not ready for `datasets/`. It passes `parse_sdrf validate-sdrf`, but failed two
independent reviews. No value is disputed after the second one.

Open finding of the second review:

- The column name `characteristics[affinity bait]` is not an ontology or controlled vocabulary term,
  as the specification requires. The review proposes `characteristics[bait]` (MI:0496).
- Minor: the second supplementary file of the paper is not listed as a source.

The findings of the first review are fixed. The main one was the fragment tolerance: the deposited
searches used 0.4 Da, the paper says 0.8 Da.

The seven `wh120723_W29` runs are CLC2-GFP purifications although W29 is the name of the RABD2a
line. The evidence manifest gives the spectrum counts.

To unblock: rename the column, add the source, and pass a new independent review. Then remove
`blockers` and move the folder to `datasets/`.
