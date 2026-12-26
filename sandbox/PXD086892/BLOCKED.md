# PXD086892 — BLOCKED

`PXD086892` is held in `sandbox/PXD086892/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

**Status:** ANNOTATED — **repair round 1 complete; independent re-review pending the maintainer review**.

## Open items / limitations after repair

- **281 deposited raw files / 843 rows absent from Meta_data** (48 SN-like, 212 siRNA-like, 21 Y-plate) are represented only with sentinels; per-run identity/fraction/condition/knockdown cannot be established from accessible evidence (Additional file 2 XLSX HTTP 503; MassIVE FTP timeout). This is the dominant remaining limitation.
- **Standard `characteristics[biological replicate]` omitted globally**; documented Meta replicate grouping preserved in source names and extra `characteristics[biological replicate batch]` (`1–17`), unassigned rows `not available`.
- **`sdrf-tools structure` exit 1** for reviewer-directed per-row technical replicate mixing across plex channels (215 files); no other structural findings.
- **`characteristics[treatment]` = `untreated and lipopolysaccharide`** for 168 WC `Both` rows; sampling time remains `not available` (

## Files

- `sandbox/PXD086892/BLOCKED.md` — this note
- `sandbox/PXD086892/PXD086892.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD086892/PXD086892.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD086892/PXD086892.provenance.json` — local draft artifact, preserved for reference only
