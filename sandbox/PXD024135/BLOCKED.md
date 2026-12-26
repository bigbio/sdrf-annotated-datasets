# PXD024135: not ready for datasets/

67 runs cannot be mapped to the 65 patients.

## Annotator report
# PXD024135

Status: READY (with caveat). 67 rows, 27 columns. Templates: ms-proteomics 2.0.0, human 1.1.0.
All rows: ischaemic cardiomyopathy, left ventricle, ECM-enriched GuHCl extract, label-free DDA. No compared groups, so no factor value.

Open items:
- 67 files but the paper reports n=65. The two extra files are not identified; if they are repeats or pools, two source names are wrong.
- source name is plate and well, not a patient identifier; age, sex and beta-blocker use are not mapped to files.
- sdrf-tools reconcile reports one BLOCKER (labelled_annotated_as_label_free, "18O water"). This is a false positive: H2(18O) marks deglycosylated asparagines and is not a quantitative label. sdrf-tools rules has no finding.

Validation: parse_sdrf validate-sdrf (with and without --use_ols_cache_only), structure, convert-openms and rules pass; reconcile exits 1 on the point above. See PXD024135.validation.txt.
Review status: REVIEW_PENDING_EXTERNAL.

