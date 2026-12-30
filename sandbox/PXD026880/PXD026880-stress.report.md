# PXD026880-stress

98 rows x 36 columns. BONCAT stress profiling: DMSO (2 sets), sodium arsenite (2 sets), etoposide, DTT. 94 numbered ERLIC fractions and 4 "10 percent" aliquot runs. LTQ Orbitrap Velos.

Templates: ms-proteomics v2.0.0, human v1.1.0, cell-lines v1.1.0.

Repair after the first review (FAIL): fraction numbers taken from the raw sample names (79 changed); blank run VOT16-2490 removed; the four "10 percent" runs have their own source names, fraction identifier 1 and fractionation "not applicable"; dose and exposure duration added.

Checks after repair: parse_sdrf validate-sdrf passed (warnings only); schema-check, manifest-coverage, rules, term check and provenance check passed. --require-review fails only because no PASS review is recorded.

Status: BLOCKED. VOT16-2625 (161128akCONTROL1) and VOT19-0338 (190825_DMSO_10_15) are deposited DMSO runs whose fraction status no source states. The fraction identifier must be an integer, so they are left out rather than given a made-up number, and the file is incomplete.

Unblock: the submitter states whether each is unfractionated, a numbered fraction or a pool, and which DMSO sample it comes from.

Open items:
- Fraction identifier 1 on the "10 percent" runs is an interpretation (run name; paper loads 50 of 55 uL onto ERLIC).
- The etoposide series has fractions 2-17 only.
- Biological vs technical status of the two DMSO and arsenite sets is not stated: biological replicate omitted.
