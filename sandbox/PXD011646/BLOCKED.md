# PXD011646: held in sandbox (both SDRFs passed independent review)

Reason: spec-limitation - `sdrf-tools rules` raises a label blocker on PXD011646-swath.sdrf.tsv because the PRIDE record states TMT labelling; TMT was applied to the DDA runs only and the reviewer judged label free correct for the SWATH runs.

Unblock: a maintainer confirms the label-free SWATH file may be kept despite the rule; then move the folder's SDRFs, evidence and provenance files to datasets/PXD011646/ and drop `blockers`.

PXD011646-tmt.sdrf.tsv passed review round 2 and has no rules blocker. The TMT channel map is reconstructed from deposited data (reproduced uniquely by the reviewer), not stated by the authors.
