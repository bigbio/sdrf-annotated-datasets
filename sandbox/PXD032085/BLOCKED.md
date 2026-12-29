# PXD032085 — BLOCKED

`PXD032085` is held in `sandbox/PXD032085/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- `other`: The draft puts 39 DIA study runs and 25 DDA library runs in one file, which sdrf-tools structure rejects. Three blank DDA runs have no rows. DIA and DDA runs cannot share one SDRF file. To unblock: annotate the DIA and the DDA runs in two separate SDRF files.
- `validation-error`: sdrf-tools reconcile reports a label blocker, because the PRIDE protocol describes SILAC. That text belongs to a ubiquitination experiment whose raw files are not in this deposit. The deposited runs are label free. To unblock: a curator decision to accept label free for these runs.
- `review-pending`: The draft SDRF has had no independent review. To unblock: an independent review of the split files.

## Files

- `sandbox/PXD032085/BLOCKED.md` — this note
- `sandbox/PXD032085/PXD032085.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD032085/PXD032085.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD032085/PXD032085.provenance.json` — local draft artifact, preserved for reference only
