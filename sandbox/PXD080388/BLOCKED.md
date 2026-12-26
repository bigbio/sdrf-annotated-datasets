# PXD080388 — BLOCKED

`PXD080388` is held in `sandbox/PXD080388/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- **Status:** Repair round 1 complete after independent review FAIL; **re-review pending maintainer review**. No new reviewer was dispatched, no `review-gate track` was run, no commit/push and no PR (by instruction). The producer did not approve its own work.

## Uncertain / flagged values and open items (unattended; for reviewer/submitter)

1. **Biological replicate source assignment:** MS1 replicates numbered 1–3 by chronological filename order in extra `characteristics[MS1 biological replicate]`; targeted MS2 (26 runs) and bottom-up thermolysin (3 runs) use selected-workflow source names (`*_targeted_selected`, `PXD080388_WT_bottomup_selected`) with `characteristics[MS1 biological replicate]` = `not available` because the paper does not identify which replicate was selected. Standard `characteristics[biological replicate]` is omitted (template accepts only integer or pooled). `characteristics[MS1 biological replicate]`, `source name`, `comment[technical replicate]` are flagged as uncertainties in the manifest.
2. **Missing mouse metadata:** cell type, developmental stage, strain or breed, sex = `not available` (not reported).
3. **Acquisiti

## Files

- `sandbox/PXD080388/BLOCKED.md` — this note
- `sandbox/PXD080388/PXD080388.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD080388/PXD080388.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD080388/PXD080388.provenance.json` — local draft artifact, preserved for reference only
