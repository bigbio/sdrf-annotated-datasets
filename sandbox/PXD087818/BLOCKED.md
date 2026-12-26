# PXD087818 — BLOCKED

`PXD087818` is held in `sandbox/PXD087818/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

**Status:** ANNOTATED (draft) — **44 rows × 38 columns** · `parse_sdrf validate-sdrf` exit 0 with 2 warnings · independent review **pending maintainer review** (this producer did not run `review-gate track`, did not dispatch `producer`, did not commit/push, and did not open a PR).

## Values marked `not available` / `not applicable` (open items)

| Column | Value | Rows | Reason |
|---|---|---|---|
| `characteristics[age]` | `not available` | all 44 | Required by human/clinical-metadata; no per-patient ages in PRIDE or abstract; full text/supplement inaccessible (RSC 403 / no PMCID). |
| `characteristics[sex]` | `not available` | all 44 | Required by human/clinical-metadata; no per-patient sex in PRIDE or abstract. |
| `characteristics[ancestry category]` | `not available` | all 44 | No ancestry/ethnicity data available. |
| `characteristics[cell type]` | `not applicable` | all 44 | Cell-free blood serum; completed recommended column without asserting a cell type. |
| `characteristics[disease]` | `not available` | rows 13-44 | Specific diagnoses of the 11 S-prefixed "related immune disease" patients are not given; DDA library runs have no documented patient/group i

## Files

- `sandbox/PXD087818/BLOCKED.md` — this note
- `sandbox/PXD087818/PXD087818.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD087818/PXD087818.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD087818/PXD087818.provenance.json` — local draft artifact, preserved for reference only
