# PXD032395 — BLOCKED

`PXD032395` is held in `sandbox/PXD032395/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- `no-sample-map`: No source links the seven DIA runs (19P12420001 to 19P12420007) to the samples control1 to control4 and BPH1 to BPH3 of the deposited quantification table. The draft assigns them by file order, so its disease values are not confirmed. To unblock: a table from raw file to the sample names of the quantification table.
- `other`: The deposit has seven DIA runs and seven DDA library runs, and the draft covers only the DIA runs. DIA and DDA runs cannot share one SDRF file. To unblock: annotate the DIA and the DDA runs in two separate SDRF files.
- `validation-error`: sdrf-tools rules reports a label blocker, because the PRIDE record lists iTRAQ. The paper, the quantification table and the raw file headers show label-free runs. To unblock: a corrected quantification method in the PRIDE record, or a curator decision to accept label free.
- `review-pending`: The draft SDRF has had no independent review. To unblock: an independent review of the split files.

## Files

- `sandbox/PXD032395/BLOCKED.md` — this note
- `sandbox/PXD032395/PXD032395.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD032395/PXD032395.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD032395/PXD032395.provenance.json` — local draft artifact, preserved for reference only
