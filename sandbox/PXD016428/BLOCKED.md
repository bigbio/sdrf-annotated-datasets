# PXD016428 - BLOCKED

Reason: `sdrf-tools rules` reports a label blocker on all four SDRF files. The PRIDE record field
quantificationMethods says iTRAQ; the annotation is label free. The check cannot be cleared without
changing the record, so the required check "rules without blocker" does not pass.

Checked: PRIDE sample and data processing protocols (no labelling step; no iTRAQ in any search setting);
MaxQuant allPeptides/proteinGroups and pGlyco tables in Results.rar (no iTRAQ modification; per-replicate
label-free intensities); supplement; instrument method of all 54 raw files (MS2 FirstMass 120, above the
iTRAQ 114-117 reporter ions).

Would unblock: a curator accepting the PRIDE field as wrong (or a correction of the record).

Otherwise complete: all 54 raw files are annotated in four files (proteome 36, glycopeptides 6,
deglycopeptides 6, deglycopeptides-18O 6). parse_sdrf validation, schema-check, manifest-coverage and
digest match pass. External review has not been run.
