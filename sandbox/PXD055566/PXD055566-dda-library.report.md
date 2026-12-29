# PXD055566-dda-library

Pooled DDA library runs for the two DIA experiments.

- Rows x columns: 16 x 35
- Templates: ms-proteomics 2.0.0 (yeast has no organism-specific template)
- Run map: File_List.xlsx, one run per row, no fractions; acquisition method and instrument checked in raw headers.
- Validation: parse_sdrf validate-sdrf passes with warnings (ontology cache only; free-text treatment values; technical replicate absent; values-list warning on SN= pooled sample entries in the library file). Structure and curation rules: no finding.
- sdrf-tools reconcile reports the digest enzymes (Lys-C, proteinase K, Trypsin) as differing from the record, which names only trypsin; Methods support them (the Trypsin/P search rule is noted in the evidence manifest only).
- Review status: REVIEW_PENDING_EXTERNAL

## Groups (factor values or condition)

- wild type | proteinase K limited proteolysis: 6
- wild type | no proteinase K digestion: 5
- gcn5-E173A | proteinase K limited proteolysis: 2
- gcn5-E173A | no proteinase K digestion: 2
- not available | not available: 1

## Open items

- Publisher supplementary files (Supplementary Information and tables) could not be downloaded; the run-to-sample map comes from the deposited File_List.xlsx.
- Precursor and fragment mass tolerances are Spectronaut/SpectroMine dynamic defaults with no numeric value, so the columns are omitted.
- sdrf-tools curated could not enumerate the community repository (GitHub truncated the listing); the local checkout holds no PXD055566 directory.
- 210830_LU1_doerichr_10_29.raw is not in File_List (which lists _30, not deposited); its sample type, strain and treatment are not available, and the third cleavage-agent position reads not available because proteinase K use is not established for it.
- Which library runs entered which hybrid library is not listed in the deposit; assignment follows File_List.
- Raw headers label _25 and _27 as TC although File_List lists them as LiP libraries; File_List is followed.
