# PXD006192: BLOCKED

Reason: no-channel-map. The TMT10 phosphoproteome experiment (38 of 66 raw files) has no channel-to-sample assignment.
Unblock: submitter provides the TMT channel table for both replicate sets and states what the protein and pooled runs contain.

Sources checked: PRIDE record and file list; article full text (PMC5940180); Supporting Information S1 Text (no channel table); supplement tables s004, s005, s009, s010; deposited phosphosite workbooks (sample columns without channel names; their column order is not a channel map); partial raw headers of some TMT runs (no channel annotation seen). The paper's GitHub repository is not readable from this session.

Partial draft: the 28 label-free co-IP runs have a clear map and are annotated in PXD006192-coip.sdrf.tsv (with evidence and provenance). It passes validate-sdrf, but sdrf-tools rules and reconcile report a label blocker caused by the project-level PRIDE TMT entry, which needs a curator decision. It has not been reviewed.
