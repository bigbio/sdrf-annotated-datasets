# PXD062623: not ready for datasets/

The text below is the annotating agent's report.

# PXD062623: BLOCKED

Aquarana (Lithobates) catesbeiana premetamorphic tadpoles; acid-extracted nuclear proteins from blood, liver and tail fin; TMTpro 16plex, two plexes per tissue, Orbitrap Fusion. Templates ms-proteomics 2.0.0, vertebrates 1.1.0.

## Why blocked
- Blood-1 TMT126: the sample sheet says NA, but the external review found reporter-ion signal there (median 0.78 of the other channels; not re-measured in this repair pass). No source says what was loaded, so the row cannot be written without guessing.
- pool01/pool02: the sheet names them only; no source gives their composition, tissue, or whether one pool is shared across tissues.
- The SDRF in this directory (95 rows) is incomplete, asserts unsupported tissue-specific pool sources, numbers biological replicates inconsistently across tissues, and must not be published.
- To unblock: the submitter or the paper (returned HTTP 403) needs to identify Blood-1 126 and the pools.

## Design
- Channel map from the deposited TMT-sample-information.csv. 18 groups (3 tissues x 3 temperature conditions x T3/control) of 5 animals each, plus 5 pool channels. Blood-1 channel 126 has no row (see above).
- Factors: treatment, temperature condition.

## Validation
- parse_sdrf cache-only, structure, rules, schema-check and manifest-coverage: exit 0. The online parse_sdrf run is appended to PXD062623.validation.txt (one earlier attempt hit a 900 s time limit).
- Warnings: two free-text values (treatment, developmental stage); no technical replicate column.
- sdrf-tools reconcile exits 1 with run_names_name_another_organ. This is a false positive: organism part differs by plex and matches the run names.

## Inferences and open items
- Pool composition is unknown; pool01/pool02 are recorded as separate sources per tissue.
- Blood-2 pool02 has no channel in the sheet; it is placed on 126, the only unassigned channel.
- The same animal code in different tissues is read as the same animal.
- Fragment tolerance 5 ppm (deposited pepXML) against 20 ppm (PRIDE text).
- The paper (doi:10.1016/j.cbd.2025.101513) and the university repository copy returned HTTP 403 and were not read.
- Tailfin-1 acquisition settings were not read.
