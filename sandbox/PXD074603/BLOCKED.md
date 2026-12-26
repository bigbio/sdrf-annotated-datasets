# PXD074603 — BLOCKED

`PXD074603` is held in `sandbox/PXD074603/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

**Status:** ANNOTATED (draft) — **157 rows × 46 columns** · `parse_sdrf validate-sdrf` exit 0 (`Everything seems to be fine. Well done.`) · `sdrf-tools reconcile` exit 0 · `sdrf-tools rules` exit 0 · **independent review pending the maintainer review** (producer did not run `review-gate track`, did not dispatch `producer`, did not append a review entry, did not commit/push/open a PR).

## Uncertainties, inferred values and open items (unattended mode — no questions asked)

1. **Mixed acquisition methods (`structure` exit 1).** A single `PXD074603.sdrf.tsv` was produced as requested; DDA and DIA are truthful per row; `dia-acquisition` omitted. For contribution, split into `PXD074603-DDA` and `PXD074603-DIA` SDRFs (DIA part could then declare `dia-acquisition@1.1.0`).
2. **Organism part = `brain` (101 cortex rows) rather than `cerebral cortex`.** The paper and `Files_overview.xlsx` name cerebral cortex; the broad term `brain` (UBERON:0000955) was used because this mixed-tissue file cannot pass `sdrf-tools reconcile`'s run-name tissue check with `cerebral cortex` as the first organism part. Exact region documented here; a curator may prefer splitting by tissue or changing to `cerebral cortex` with a reconcile exception.
3. **No numeric tolerances.** Spectronaut "default B

## Files

- `sandbox/PXD074603/BLOCKED.md` — this note
- `sandbox/PXD074603/PXD074603.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD074603/PXD074603.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD074603/PXD074603.provenance.json` — local draft artifact, preserved for reference only
