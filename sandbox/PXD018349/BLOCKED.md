# PXD018349 - BLOCKED

Reason: `sdrf-tools rules --record` raises a label blocker on three label-free SDRFs, and it cannot be cleared without changing correct metadata.
Unblock: a curator grants an exception, or the rule learns to accept run-level evidence that a subset of a TMT study is unlabelled; then have the two revised SDRFs re-reviewed.

## Detail
The PRIDE record lists a TMT6plex reagent for the project as a whole. The runs in celllines-glyco-labelfree,
dg75-proteome-labelfree and igm-labelfree are not labelled: the deposited results of the glyco and IgM runs contain
no TMT modification. For the DG75 proteome runs this is inferred from the paired enriched runs. The rule blocks any
file whose rows are all label free when the record names a labelling reagent. The labels were left as they are.
The whole accession (eight SDRFs, 186 raw files) is held together.

## Review state
- Independent review passed: celllines-glyco-labelfree, dg75-2ff-glyco-ms2, dg75-2ff-glyco-sps-ms3,
  dg75-2ff-proteome, dg75-proteome-labelfree, igm-tmt (minor findings only, not changed).
- Failed, then repaired once, not re-reviewed: igm-labelfree (Glu-C added to the 8.* runs), igm-yeast-tmt6
  (factor value[acquisition setting] separates the SPS-MS3 and MS2 runs).
