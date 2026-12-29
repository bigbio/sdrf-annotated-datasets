# PXD074780: TiO2 phosphoproteome (DDA)

18 rows x 43 columns, Homo sapiens, HTR-8/SVneo (CVCL_7162). Templates: ms-proteomics 2.0.0, human 1.1.0, cell-lines 1.1.0.

Design: 10 uM BPA for 24 h versus mock; 3 biological replicates per condition x 3 technical replicates, as declared in the deposited FragPipe experiment annotation (CBR = mock, TBR = BPA). Unfractionated, label free. Raw files are .wiff inside 6 zip archives; the mzML conversions also in the archives are not listed.

## Open items

- Cleavage agent is Trypsin (the digest); the search used stricttrypsin (Trypsin/P specificity).
- CBR3.3 (mock sample 3, run 3) has atypical file sizes and very few PSMs in the deposited search.
- Activation and MS1 scan range were read from the mzML of one run.
- Not stated: mock vehicle, culture medium, passage number.
- comment[file uri] is an extra column outside the templates; `sdrf-tools build` was run once per archive and the outputs concatenated by script.
- Age, developmental stage and disease (normal) describe the parental cell line.

## Checks (commands, exit codes and output: PXD074780-phosphoproteome.validation.txt)

- parse_sdrf validate-sdrf --use_ols_cache_only (declared and explicit templates): pass, warnings only (free-text terms not in the OLS cache; the acquisition-method parent could not be checked offline).
- sdrf-tools structure, rules (no finding), reconcile, convert-openms: exit 0.
- schema-check, manifest-coverage, provenance check: pass.

## Review status

REVIEW_PENDING_EXTERNAL.
