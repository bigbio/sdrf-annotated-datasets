# PXD004657-TiO2-SILAC

Status: REVIEW_PENDING_EXTERNAL

- Size: 4 rows x 31 columns; 2 raw files; 2 source names.
- Template: ms-proteomics v2.0.0. SDRF specification v2.0.0.
- Organism: Saccharomyces cerevisiae (W303 and BY4741 backgrounds).
- Split of the 48 deposited runs: TiO2-enriched versus unenriched, and SILAC runs (Exp6, Exp7, Exp8) kept apart from label-free runs.
- Rows per source: Exp7_light (2), Exp7_heavy (2).
- Search settings: trypsin digestion (MaxQuant specificity Trypsin/P, 2 missed cleavages), CID, ion-trap MS2 at 0.5 Da.

## Checks
- parse_sdrf validate-sdrf (ontology cache only): pass with warnings (no biological replicate column; 'alpha-factor' and 'untreated' not in NCIT/EFO).
- sdrf-tools structure and rules: pass. convert-openms: succeeds (assumes 10 ppm precursor tolerance).
- sdrf-tools reconcile: no finding.
- Evidence manifest: schema-check and manifest-coverage pass; digest matches; provenance check OK (no review entry yet).

## Revision after review
- Removed the chromatography duration column(s).

## Limitations
- characteristics[biological replicate] omitted: no source states which experiment numbers are biological replicates.
- comment[precursor mass tolerance] omitted: MaxQuant parameters.txt does not list it and the paper says standard settings only.
- The curated-repository lookup (sdrf-tools curated) failed on a truncated GitHub listing; datasets/ and sandbox/ of the local checkout and the raw main-branch paths showed no PXD004657 file.
- Raw headers were read only partially (first 4 MiB); comment[chromatography duration] is omitted (observed retention-time span not computed).
- The journal supplemental tables S1 and S2 were not read (publisher returned HTTP 403).
- Experiment numbers 2, 19, 28 and 29 are not deposited. Exp8 is deposited but absent from the supplemental table and from the MaxQuant searches.
- What distinguishes the SILAC light and heavy cultures of Exp6/Exp7 is not stated anywhere. The table gives one condition per file (SILAC labeling, 15 min alpha factor), so treatment and sampling time are not available per channel. Strain WR484 is the table value for the file and is applied to both channels. In MQsearch2 the Ste5 phosphopeptide H/L ratios of Exp7 are about 0.3-0.4 against a median of 0.8, which suggests the channels differ, but no assignment was inferred from intensities.
- Exp8 is treated as a second acquisition of the Exp7 sample (inference): its raw header sequence name is 090807_Ste5Far1TiO2test5%, acquired on the LTQ XL the same day as Exp7, and its file name equals the Exp7 pattern. It inherits the Exp7 sample attributes.
