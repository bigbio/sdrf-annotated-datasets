Reason: the treatment of one of the four site-identification runs (EF_ELB00482_F.raw) is not stated by any source.
Unblock: the submitter confirms what EF_ELB00482_F.raw is (READ_ME says "_D"; no _D file is deposited), or the paper states it.

Sources checked: PRIDE record and file list; READ_ME.txt; both screen metadata sheets; the four Spectronaut setup files;
listings of both raw zips; the headers of the four Thermo raw files; the Scaffold file Elliot_Comp_191224.sf3;
Europe PMC (no full text, supplement or preprint); the publisher page (HTTP 503, not retried).

Drafts (not for datasets/): PXD073412-click.sdrf.tsv (24 rows), PXD073412-global.sdrf.tsv (28 rows),
PXD073412-siteid.sdrf.tsv (4 rows; treatment of F written as 'not available').
The click and global runs are each mapped to a well in the deposited metadata sheets.

Checks on the drafts (each has its own .evidence.json and .provenance.json with an annotate entry; none is reviewed):
- schema-check, manifest-coverage and provenance check pass for all three.
- sdrf-tools rules: click and global have no finding. siteid has one BLOCKER (organism-part, rows 1-4):
  'not applicable' on Homo sapiens. The runs are of a recombinant protein, so no anatomical part applies and
  'multicellular organism' would be wrong too; a curator has to settle it.
