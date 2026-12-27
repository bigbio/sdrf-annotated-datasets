# PXD086822 — BLOCKED

`PXD086822` is held in `sandbox/PXD086822/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

**Status:** `ANNOTATED` (draft pending independent review by the maintainer review). The producer built the SDRF, evidence manifest, validation log and provenance record (one `annotate` entry, actor `producer`, producer, , with `qc/1`). It did **not** run `review-gate track`, did **not** dispatch an independent reviewer, did **not** commit/push and did **not** open a PR; the maintainer review handles those.

## `not available` / `not applicable` values (open items)

| Column | `not available` | `not applicable` | Reason |
|---|---:|---:|---|
| `characteristics[organism part]` | 86 | 81 | HEK293/melanoma carrier+reference are 1:1 cell-line mixtures (no single anatomical part); negative controls contain no cells |
| `characteristics[cell type]` | 637 | 81 | HEK293 and WM989 have no Cellosaurus cell-type term; human carrier/reference mixtures; negative controls no cells |
| `characteristics[disease]` | 86 | 81 | HEK293/melanoma mixture includes melanoma + HEK293 (not available); negative controls no cells |
| `characteristics[cellosaurus accession]` / `[cellosaurus name]` | 895 each | 0 | primary mouse BMDMs, mixed-cell carrier/reference pools and negative controls have no single cell line |
| `characteristics[cells per well]` | 0 | 264 | SQC channels are serially diluted bulk standards (cell-e

## Files

- `sandbox/PXD086822/BLOCKED.md` — this note
- `sandbox/PXD086822/PXD086822.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD086822/PXD086822.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD086822/PXD086822.provenance.json` — local draft artifact, preserved for reference only
