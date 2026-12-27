# PXD006139-lfq-human

Status: REVIEW_PENDING_EXTERNAL (repair after review FAIL of the combined PXD006139.sdrf.tsv).

Label-free kinase-inhibitor competition in live H2228 cells (Orbitrap Elite).

- Size: 17 rows x 44 columns; 17 RAW files.
- Templates: ms-proteomics 2.0.0, human 1.1.0, cell-lines 1.1.0.
- Groups (compound, dose: rows): DMSO, not applicable: 3; trametinib, 30 nM: 3; BMS-777607, 6 uM: 3; dasatinib, 1 uM: 3; palbociclib, 6 uM: 2; abemaciclib, 6 uM: 3.
- Files: MA1373_H2228_DMSO_MIBMS_Emily.raw, MA1375_H2228_DMSO_MIBMS_Emily.raw, MA1377_H2228_DMSO_MIBMS_Emily.raw, MA1400_H2228_Trametinib_MIBMS_Emily.raw, MA1401_H2228_BMS777607_MIBMS_Emily.raw, MA1402_H2228_Dasatinib_MIBMS_Emily.raw, MA1403_H2228_Palbociclib_MIBMS_Emily.raw, MA1404_H2228_abemaciclib_MIBMS_Emily.raw, MA1405_H2228_Trametinib_MIBMS_Emily.raw, MA1406_H2228_BMS777607_MIBMS_Emily.raw, MA1407_H2228_Dasatinib_MIBMS_Emily.raw, MA1408_H2228_Palbociclib_MIBMS_Emily.raw, MA1409_H2228_abemaciclib_MIBMS_Emily.raw, MA1410_H2228_Trametinib_MIBMS_Emily.raw, MA1411_H2228_BMS777607_MIBMS_Emily.raw, MA1412_H2228_Dasatinib_MIBMS_Emily.raw, MA1414_H2228_abemaciclib_MIBMS_Emily.raw.

## Checks
- validate-sdrf (all declared templates), structure, convert-openms, check, schema-check, manifest-coverage: exit 0.
- sdrf-tools rules: label blocker (exit 1), not worked around.
- sdrf-tools reconcile: exit 1, see limitations.

## Limitations
- Precursor mass tolerance is not recorded in parameters.txt and is left out.
- MaxQuant search tables name several runs with a suffix or older compound code (e.g. MA1373 ..._B, MA1377 ..._C) relative to the deposited file names; identity with the deposited files was not checked by hash or scan counts.
- sdrf-tools rules reports a label blocker because the PRIDE record registers TMT for the project. These runs are the non-TMT experiments: the paper separates them (Orbitrap Elite) from the TMT experiments, and the search has multiplicity 1.
- sdrf-tools reconcile: Trypsin/P is kept because it is the enzyme in summary.txt (the record says trypsin); the record also lists TMT and the Fusion Lumos, which belong to the TMT runs of this accession.
