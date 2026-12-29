# PXD055566-hu-lip

LiP-MS, DIA: wild type and gcn5-E173A, control and 200 mM hydroxyurea, 4 replicates, LiP/tryptic control.

- Rows x columns: 32 x 40
- Templates: ms-proteomics 2.0.0, dia-acquisition 1.1.0 (yeast has no organism-specific template)
- Run map: File_List.xlsx, one run per row, no fractions; acquisition method and instrument checked in raw headers.
- Validation: parse_sdrf validate-sdrf passes with warnings (ontology cache only; free-text treatment values; technical replicate absent). Structure and curation rules: no finding.
- sdrf-tools reconcile reports the digest enzymes (Lys-C, proteinase K, Trypsin) as differing from the record, which names only trypsin; Methods support them (the Trypsin/P search rule is noted in the evidence manifest only).
- Review status: REVIEW_PENDING_EXTERNAL

## Groups (factor values or condition)

- wild type | proteinase K limited proteolysis | untreated: 4
- wild type | proteinase K limited proteolysis | 200 mM hydroxyurea for 2 h: 4
- wild type | no proteinase K digestion | untreated: 4
- wild type | no proteinase K digestion | 200 mM hydroxyurea for 2 h: 4
- gcn5-E173A | proteinase K limited proteolysis | untreated: 4
- gcn5-E173A | proteinase K limited proteolysis | 200 mM hydroxyurea for 2 h: 4
- gcn5-E173A | no proteinase K digestion | untreated: 4
- gcn5-E173A | no proteinase K digestion | 200 mM hydroxyurea for 2 h: 4

## Open items

- Publisher supplementary files (Supplementary Information and tables) could not be downloaded; the run-to-sample map comes from the deposited File_List.xlsx.
- Precursor and fragment mass tolerances are Spectronaut/SpectroMine dynamic defaults with no numeric value, so the columns are omitted.
- sdrf-tools curated could not enumerate the community repository (GitHub truncated the listing); the local checkout holds no PXD055566 directory.
- For gcn5-E173A HU replicate 2 the deposited Spectronaut analysis used re-acquisitions 121210_LU1_doerichr_014_03 and _19, which are not deposited; the deposited 121203 files _03 and _19 are assigned per File_List.
