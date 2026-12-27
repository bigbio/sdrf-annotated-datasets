# PXD055566-apms

Ada3-3xFLAG AP-MS, DDA: tagged and untagged strain, control and hydroxyurea, 4 replicates.

- Rows x columns: 16 x 32
- Templates: ms-proteomics 2.0.0 (yeast has no organism-specific template)
- Run map: File_List.xlsx, one run per row, no fractions; acquisition method and instrument checked in raw headers.
- Validation: parse_sdrf validate-sdrf passes with warnings (ontology cache only; free-text treatment values; technical replicate absent). Structure and curation rules: no finding.
- sdrf-tools reconcile reports the digest enzymes (Lys-C, proteinase K, Trypsin/P) as differing from the record, which names only trypsin; Methods and the deposited report support them.
- Review status: REVIEW_PENDING_EXTERNAL

## Groups (factor values or condition)

- ADA3-3xFLAG | untreated: 4
- ADA3-3xFLAG | 200 mM hydroxyurea for 2 h: 4
- wild type | untreated: 4
- wild type | 200 mM hydroxyurea for 2 h: 4

## Open items

- Publisher supplementary files (Supplementary Information and tables) could not be downloaded; the run-to-sample map comes from the deposited File_List.xlsx.
- Precursor and fragment mass tolerances are Spectronaut/SpectroMine dynamic defaults with no numeric value, so the columns are omitted.
- sdrf-tools curated could not enumerate the community repository (GitHub truncated the listing); the local checkout holds no PXD055566 directory.
- No AP-MS search output or parameter file is deposited; modifications are the SpectroMine defaults.
