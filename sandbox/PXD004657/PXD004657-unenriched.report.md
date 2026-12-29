# PXD004657-unenriched

Status: REVIEW_PENDING_EXTERNAL

- Size: 24 rows x 32 columns; 24 raw files; 16 source names.
- Template: ms-proteomics v2.0.0. SDRF specification v2.0.0.
- Organism: Saccharomyces cerevisiae (W303 and BY4741 backgrounds).
- Split of the 48 deposited runs: TiO2-enriched versus unenriched, and SILAC runs (Exp6, Exp7, Exp8) kept apart from label-free runs.
- Rows per source: Exp10 (1), Exp12 (1), Exp14 (1), Exp15 (1), Exp16 (1), Exp17 (1), Exp18 (1), Exp1 (6), Exp24 (1), Exp25 (1), Exp26 (1), Exp27 (1), Exp40 (2), Exp41 (2), Exp42 (2), Exp9 (1).
- Search settings: trypsin digestion (MaxQuant specificity Trypsin/P, 2 missed cleavages), CID, ion-trap MS2 at 0.5 Da.

## Checks
- parse_sdrf validate-sdrf (ontology cache only): pass with warnings (no biological replicate column; 'alpha-factor' and 'untreated' not in NCIT/EFO).
- sdrf-tools structure and rules: pass. convert-openms: succeeds (assumes 10 ppm precursor tolerance).
- sdrf-tools reconcile: blocker labelled_annotated_as_label_free, judged a false positive because the SILAC mention applies only to Exp6/Exp7, which are in the -SILAC files.
- Evidence manifest: schema-check and manifest-coverage pass; digest matches; provenance check OK (no review entry yet).

## Revision after review
- Removed chromatography duration comment and factor columns.
- Added characteristics[dose]: 100 nM alpha-factor, not available for Exp40-42.

## Limitations
- characteristics[biological replicate] omitted: no source states which experiment numbers are biological replicates.
- comment[precursor mass tolerance] omitted: MaxQuant parameters.txt does not list it and the paper says standard settings only.
- The curated-repository lookup (sdrf-tools curated) failed on a truncated GitHub listing; datasets/ and sandbox/ of the local checkout and the raw main-branch paths showed no PXD004657 file.
- Raw headers were read only partially (first 4 MiB); comment[chromatography duration] is omitted (observed retention-time span not computed).
- The journal supplemental tables S1 and S2 were not read (publisher returned HTTP 403).
- Experiment numbers 2, 19, 28 and 29 are not deposited. Exp8 is deposited but absent from the supplemental table and from the MaxQuant searches.
- The curation check sdrf-tools reconcile reports labelled_annotated_as_label_free because the record mentions SILAC; SILAC applies only to Exp6/Exp7 (and Exp8), which are in the -SILAC files.
- Exp1 raw header sequence names read 080919_Fabian_TiO2_18 to 26, while the supplemental table and file names describe gel-purified samples without TiO2; kept as unenriched.
- Whether Exp40, Exp41 and Exp42 (gel1-gel3) are slices of one sample or separate samples is not stated; they are kept as separate sources. The paper describes a GFP-trap purification of Far1-Venus, the table says STRP + gel.
