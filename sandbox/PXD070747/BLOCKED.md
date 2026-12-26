# PXD070747 — BLOCKED

`PXD070747` is held in `sandbox/PXD070747/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- **Status:** REPAIRED after independent review FAIL (review round 1); awaiting fresh independent re-review

## Values marked `not available` (open items)

All 900 reserved cells are explained in the manifest limitations:

- `characteristics[passage number]` (100 rows), `characteristics[culture medium]` (100 rows), `characteristics[sample storage temperature]` (100 rows) — not reported for the commercial Pierce HeLa digest standard/study.
- `comment[dissociation method]` (100 rows) — not stated in paper, supplement or PRIDE; raw method uses a collision cell but no source names CID/HCD.
- `comment[precursor mass tolerance]` and `comment[fragment mass tolerance]` (100 rows each) — DIA-NN 1.9.2 logs show only initial 20 ppm calibration and per-run auto-optimised mass accuracy (11.4071–17.7376 ppm), with no fixed configured tolerance in the logs, paper or PRIDE; set to `not available` per review finding 2 (convert-openms cannot read a tolerance of `not available`).
- `comment[collision energy]` (10

## Files

- `sandbox/PXD070747/BLOCKED.md` — this note
- `sandbox/PXD070747/PXD070747.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD070747/PXD070747.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD070747/PXD070747.provenance.json` — local draft artifact, preserved for reference only
