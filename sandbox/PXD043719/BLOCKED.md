# BLOCKED: PXD043719


L02 hepatocyte line, palmitate-treated, NC siRNA vs siCAND1, 3 replicates each, one Orbitrap Fusion run per sample (6 rows). File-to-sample map confirmed by cross-validation: in PeptideGroups.xls the 'Not Found' flags of Found-in-Sample S1-S6 coincide with the empty abundance cells of NC_PA1-3, SI_PA1-3 in the same order for every row, and file names _1_F1 ... _6_F1 correspond to F1-F6.

Rows: 6; columns: 36; templates: ms-proteomics@2.0.0, human@1.1.0, cell-lines@1.1.0. Validation exit 0, rules exit 1 (commands in PXD043719.validation.txt).

Review status: REVIEW_PENDING_EXTERNAL.

Open items:
- The Cullin1 co-IP reading of the dataset comes from the Fig. 4 legend; the PRIDE protocol describes whole-cell lysates. Treat enrichment process as a point to confirm.
- Search tolerances, missed cleavages and whether carbamidomethyl is fixed are not deposited (only PD result tables).
- Cellosaurus accession for L02 not verified (Cellosaurus unreachable): not available.
- L02 disease not asserted.


Status: blocked on rules/reconcile blockers only (label vs iTRAQ in PRIDE record; organism prose mentions mouse). Evidence for label free: 6 raw files, 6 abundance columns, no iTRAQ mod in PeptideGroups.xls. Human evidence: PRIDE organism field NEWT:9606, OX=9606 accessions, L02 cells.
