# PXD006139-lfq-mouse

Status: REVIEW_PENDING_EXTERNAL (repair after review FAIL of the combined PXD006139.sdrf.tsv).

Label-free trametinib competition in mouse kidney (Orbitrap Elite).

- Size: 9 rows x 38 columns; 9 RAW files.
- Templates: ms-proteomics 2.0.0, vertebrates 1.1.0.
- Groups (compound, dose: rows): DMSO, not applicable: 4; trametinib, 0.3 mg/kg: 5.
- Files: MA1542_JR1030_DMSO_mouse_kidney_MIBMS_Emily.raw, MA1543_JR1031_DMSO_mouse_kidney_MIBMS_Emily.raw, MA1544_JR1032_DMSO_mouse_kidney_MIBMS_Emily.raw, MA1546_JR1034_DMSO_mouse_kidney_MIBMS_Emily.raw, MA1547_JR1045_GSK212_mouse_kidney_MIBMS_Emily.raw, MA1548_JR1046_GSK212_mouse_kidney_MIBMS_Emily.raw, MA1549_JR1047_GSK212_mouse_kidney_MIBMS_Emily.raw, MA1550_JR1048_GSK212_mouse_kidney_MIBMS_Emily.raw, MA1551_JR1337_GSK212_mouse_kidney_MIBMS_Emily.raw.

## Checks
- validate-sdrf (all declared templates), structure, convert-openms, check, schema-check, manifest-coverage: exit 0.
- sdrf-tools rules: label blocker (exit 1), not worked around.
- sdrf-tools reconcile: exit 1, see limitations.

## Limitations
- Precursor mass tolerance is not recorded in parameters.txt and is left out.
- sdrf-tools rules reports a label blocker because the PRIDE record registers TMT for the project. These runs are the non-TMT experiments: the paper separates them (Orbitrap Elite) from the TMT experiments, and the search has multiplicity 1.
- sdrf-tools reconcile: Trypsin/P is kept because it is the enzyme in summary.txt (the record says trypsin); the record also lists TMT and the Fusion Lumos, which belong to the TMT runs of this accession.
