# PXD031771

Reason: contradicting-evidence. The PRIDE record states SILAC labelling, so `sdrf-tools rules` reports a label blocker on the draft SDRF. The paper's methods (PMC10148110) and the deposited Mascot parameters show no SILAC labelling, so the draft records the runs as label free.

Unblock: the submitter or a maintainer confirms that the nine runs are unlabelled (or gives the SILAC channel design), and the PRIDE record or the rule check is reconciled.

## Included
- Draft SDRF (9 rows), evidence manifest and provenance record. The draft passes `parse_sdrf validate-sdrf`; it has not been independently reviewed.

## Other open points
- The parental group = MCF7-Mock is inferred by elimination.
- No biological replicate column; the paper states 3 replicates, the PRIDE protocol 4.
- The deposited search covers only the _1 and _2 runs.
