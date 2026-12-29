# PXD043580-macs-phospho

MM.1S CD138 MACS sorted versus unsorted, DDA phosphoproteome, 8 runs.

Templates: ms-proteomics, human, cell-lines, oncology-metadata.

- parse_sdrf validate-sdrf (cached ontologies): passed with warnings only (terms or parents not verifiable from the cache).
- sdrf-tools schema-check and manifest-coverage: passed. sdrf-tools rules: no finding.
- sdrf-tools reconcile: reports label-free versus TMT (TMT belongs to the patient cohort of the same study), a protocol instrument mismatch where applicable (raw headers followed) and enzyme not named in the record (named in the paper). Treated as false positives.
- Not independently reviewed (external review).

Limitations: see the evidence manifest.
