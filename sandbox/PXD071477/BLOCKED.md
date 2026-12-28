Reason: `sdrf-tools rules` reports a blocker on PXD071477-HEK293.sdrf.tsv (label.label-free-but-labelled, from the project-level PRIDE quantification method TMT), and no independent review has been done on either file.
Unblock: A maintainer decides whether label free is accepted for the HEK293 runs (or PRIDE is corrected), then both files get an independent review.

- PXD071477-MEF.sdrf.tsv passes the deterministic checks (parse_sdrf, schema-check, manifest coverage, rules, provenance check).
- TMT applies only to MEF: the sample processing protocol labels only the MEF peptides, the deposited summary spreadsheet assigns channels only to the MEF files, and the HEK293 summary.txt shows a standard (non-reporter) run type.
