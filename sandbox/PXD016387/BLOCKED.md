# PXD016387: not ready for datasets/

**Why it is held:** MS1-only MALDI profiling; required acquisition-method column has no honest value

The text below is the annotating agent's report from before review.

# PXD016387

Status: REVIEW_PENDING_EXTERNAL. 30 rows x 25 columns.

- 30 Colombian Candidozyma (Candida) auris clinical isolates, one Bruker zip each, MALDI-TOF Biotyper protein profiling (microflex LT), reference-library construction. No factor value.
- Template: ms-proteomics 2.0.0.
- Excluded: BTS.zip (calibration standard), BibliotecaCaurisColombiaBTMSP.zip (derived library).
- Validation: parse_sdrf (online and cache-only), structure and rules pass. convert-openms FAILS (cannot read "not applicable" tolerances), expected for MS1-only profiling.
- Caveats: acquisition method written as Data-dependent acquisition by repository convention (no MS1-only term; no MS/MS acquired); no per-isolate clinical source; Figure S1 labels VLL 958 twice and omits 0945.
- The MDPI supplement link returned 403; Europe PMC supplied the supplement.
