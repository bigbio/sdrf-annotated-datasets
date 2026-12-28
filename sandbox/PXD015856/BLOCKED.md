# PXD015856 - sandbox

Reason: one deposited run, Flam_17.mzXML, cannot be tied to any sample (no-sample-map), so the ASH-Ski2 analysis does not cover every run of the deposit.

Unblock: the submitter states what Flam_17 is (bait, His-tag side, nuclease treatment, replicate), or confirms it is a test or wash run to leave out.

State of the other 52 runs: annotated in PXD015856-aRNaseJ.sdrf.tsv (36 runs) and PXD015856-ASH-Ski2.sdrf.tsv (16 runs).
Their nuclease (and His-tag side) assignments are inferred from the deposited search results checked against supplementary Tables S3 and S4, not from a published run table; an author confirmation is advisable.

Review state (independent agent review):

- PXD015856-ASH-Ski2.sdrf.tsv: PASS.
- PXD015856-aRNaseJ.sdrf.tsv: FAIL after one repair and a second review. Open finding: `comment[dissociation method]` uses `AC=PRIDE:0000590` for HCD; the specification asks for `AC=MS:1000422`. See PXD015856-aRNaseJ.review2.md.
- PXD015856-ASH-Ski2.sdrf.tsv uses the same HCD accession. Change both, and review both again, before promotion to datasets/.
