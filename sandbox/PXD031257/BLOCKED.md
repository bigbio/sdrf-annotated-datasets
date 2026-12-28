# PXD031257 — BLOCKED

`PXD031257` is held in `sandbox/PXD031257/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- Reason: 8-channel TMT shotgun proteomics (10 fractions × 8 channels = 80 rows; 10 raw files `HFX2_FFRA21H000070-1A.raw`–`…079-1A.raw` in `FL-RAW.rar`) with **no channel→sample map**. PD result (`FL-Search.rar`, `Proteins.txt`/`PeptideGroups.txt`) labels channel 126 only as `Control` and 127N–130N only as `Sample` (PD defaults), fractions `F1.1`–`F1.10`; no patient IDs or POD24 / long-term-remission assignments. Paper (PMC9830372, full text read) gives only cohort counts (64 FL patients: 34 POD24 / 30 long-term) and 4 heatmap labels (`POD24_1`, `POD24_2`, `Long-term remission_1`, `Long-term remission_2`) that do not map to the 8 channels; supplement has only Table S1 (IMC antibody panel) and Table S2 (clinical correlation) plus figures — no proteomics sample table. PRIDE has only the two RARs; Data Availability cites no external repository; Europe PMC supplementaryFiles returned HTTP 500, BioStudies 404, full supplement recovered via PMC OA S3 (18 files, all read); `channel-evidence` timed out on EBI. Unblock with authors' per-channel sample/group sheet (and clarify role of channel 126 and fraction→raw-file mapping). No SDRF/provenance produced; report at `annotations/PXD031257.report.md`.

## Files

- `sandbox/PXD031257/BLOCKED.md` — this note
- No SDRF was built (see reason above).
