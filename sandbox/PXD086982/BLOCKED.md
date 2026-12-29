# PXD086982

Reason: no source admissible under the annotation skill states which bait, input amount or delivery mode the plate wells hold (most of the 3571 runs).
Unblock: get the plate layouts from the preprint supplement (doi 10.64898/2026.06.03.729763) or the authors' code repository (MannLabs/HIP-MS, found by search, not read), or decide that the submitter-deposited sdrf.tsv in the PRIDE deposit may be used as a source.

## Checked
- PRIDE record and file list: 3571 raw files, 78 other files, no publication linked; supersedes PXD079184 per the record.
- DIA-NN log files (some settings lines), pg_matrix headers (run file names only), first lines of the rapamycin Spectronaut report (has R.Condition; phospho runs only).
- bioRxiv preprint: abstract only; full text returned HTTP 429 twice. Europe PMC: no full text or supplement.
- GitHub API for MannLabs/HIP-MS: refused (not enabled for this session); not pursued by another route.

## Note on the deposited sdrf.tsv
It was opened during triage, before the skill rule excluding deposited SDRFs was read. It has one row for each of 3571 data files and lists bait, treatment, time, input amount, delivery, capture format and sample type. It was not checked against an independent source.
Issues seen if it is used: treatment holds plate identifiers for the edge-effect runs; time is "not applicable" for the TNF time course although treatment states the minutes; runs marked as technical replicates have different source names; one bait label carries a dagger (BECN1-ALFA†); factor values such as "PBS", "untreated" and "no-bait" appear as bait.
