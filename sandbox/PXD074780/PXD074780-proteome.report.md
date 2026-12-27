# PXD074780: SWATH global proteome

18 rows x 41 columns, Homo sapiens, HTR-8/SVneo (CVCL_7162). Templates: ms-proteomics 2.0.0, human 1.1.0, cell-lines 1.1.0, dia-acquisition 1.1.0.

Design: 10 uM BPA for 24 h versus mock; 3 samples per condition x 3 injections (A, B, C), unfractionated, label free. Each run is a .wiff (with .wiff.scan) inside one of 6 zip archives.

## Open items

- BLOCKED: biological replicate 1-3 and technical replicate A/B/C are not established by any source read. The bioRxiv preprint (doi:10.64898/2026.03.04.709712) could not be read (HTTP 429; Europe PMC HTTP 500).
- Not stated: mock vehicle, culture medium, passage number, dissociation method (not available).
- Mass tolerance columns omitted: Spectronaut system-default (dynamic) tolerances.
- Isolation window width omitted: 65 variable windows. Scan limits 349.5-924.5 come from the wiff window table; the method name says 350-950.
- comment[file uri] is an extra column outside the templates. `sdrf-tools build` was run once per archive and the outputs concatenated by script, because the URI differs between archives.
- Age, developmental stage and disease (normal) describe the parental cell line.

## Checks (commands, exit codes and output: PXD074780-proteome.validation.txt)

- parse_sdrf validate-sdrf --use_ols_cache_only (declared and explicit templates): pass, warnings only (free-text terms not in the OLS cache; the acquisition-method parent could not be checked offline).
- sdrf-tools structure, rules (no finding), reconcile, convert-openms: exit 0.
- schema-check, manifest-coverage, provenance check: pass.

## Review status

REVIEW_FAILED (unapproved draft; do not contribute). Both replicate findings are open (deferred); see BLOCKED.md. The two minor record findings are fixed in the manifest. The SDRF is unchanged.
