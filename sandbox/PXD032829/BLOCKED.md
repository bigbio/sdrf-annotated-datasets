# PXD032829 — BLOCKED

`PXD032829` is held in `sandbox/PXD032829/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- `other`: The deposit has 36 SWATH runs and 6 DDA runs, and the draft covers only the SWATH runs. DIA and DDA runs cannot share one SDRF file. To unblock: annotate the DIA and the DDA runs in two separate SDRF files.
- `replicates-unknown`: The study has three biological and three technical replicates per treatment. The file names carry two numbers (SWA01 to SWA03 and _01 to _03), and no source says which one is the biological replicate. The draft assumes that it is the last number. To unblock: a statement of which number in the file name is the biological replicate.
- `review-pending`: The draft SDRF has had no independent review. To unblock: an independent review of the split files.

## Files

- `sandbox/PXD032829/BLOCKED.md` — this note
- `sandbox/PXD032829/PXD032829.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD032829/PXD032829.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD032829/PXD032829.provenance.json` — local draft artifact, preserved for reference only
