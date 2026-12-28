# PXD030509 — BLOCKED

`PXD030509` is held in `sandbox/PXD030509/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- `no-sample-map`: The 43 DIA-PASEF runs (42 samples, one of them injected twice) are named only PTC-DIA-S1 to PTC-DIA-S42. The paper describes two cell lines, MDA-MB-231 and MCF-10A, and four treatment times, 0, 1, 3 and 6 h. No source links a sample number to a cell line, time or replicate. To unblock: a table from sample number S1 to S42 to cell line, treatment time and replicate.
- `contradicting-evidence`: The sample processing protocol in the PRIDE record describes mouse heart tissue from another study, not the cell lines of the paper. To unblock: a corrected sample processing protocol in the PRIDE record.

## Files

- `sandbox/PXD030509/BLOCKED.md` — this note
- `sandbox/PXD030509/PXD030509.evidence.json` — sources and blockers
- No SDRF was built (see reason above).
