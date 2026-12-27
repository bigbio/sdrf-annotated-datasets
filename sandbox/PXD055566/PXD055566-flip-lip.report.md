# PXD055566-flip-lip

FLiP marker library, DIA: 4 ultrafiltration retentates x 4 replicates x LiP/tryptic control.

- Rows x columns: 32 x 40
- Templates: ms-proteomics 2.0.0, dia-acquisition 1.1.0 (yeast has no organism-specific template)
- Run map: File_List.xlsx, one run per row, no fractions; acquisition method and instrument checked in raw headers.
- Validation: parse_sdrf validate-sdrf passes with warnings (ontology cache only; free-text treatment values; technical replicate absent). Structure and curation rules: no finding.
- sdrf-tools reconcile reports the digest enzymes (Lys-C, proteinase K, Trypsin) as differing from the record, which names only trypsin; Methods support them (the Trypsin/P search rule is noted in the evidence manifest only).
- Review status: REVIEW_PENDING_EXTERNAL

## Groups (factor values or condition)

- proteinase K limited proteolysis | 30 kDa retentate: 4
- proteinase K limited proteolysis | 50 kDa retentate: 4
- proteinase K limited proteolysis | 100 kDa retentate: 4
- proteinase K limited proteolysis | 10 kDa retentate: 4
- no proteinase K digestion | 30 kDa retentate: 4
- no proteinase K digestion | 50 kDa retentate: 4
- no proteinase K digestion | 100 kDa retentate: 4
- no proteinase K digestion | 10 kDa retentate: 4

## Open items

- Publisher supplementary files (Supplementary Information and tables) could not be downloaded; the run-to-sample map comes from the deposited File_List.xlsx.
- Precursor and fragment mass tolerances are Spectronaut/SpectroMine dynamic defaults with no numeric value, so the columns are omitted.
- sdrf-tools curated could not enumerate the community repository (GitHub truncated the listing); the local checkout holds no PXD055566 directory.
- FLiP replicates are four parallel ultrafiltration replicates; whether each started from a separate culture flask is not stated unambiguously.
