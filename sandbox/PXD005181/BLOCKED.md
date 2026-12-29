# PXD005181 — BLOCKED

`PXD005181` is held in `sandbox/PXD005181/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

- Reason: build does not recognize DIMETHYL channel labels; DIMETHYL4 omitted, only DIMETHYL0 rows emitted; convert-openms exits 1. Held in sandbox.

## Blockers

Structured form: `blockers` in `PXD005181.evidence.json`.

- `other`: Each raw file holds a light and a heavy dimethyl channel, but the draft has only the DIMETHYL0 rows because sdrf-tools build does not emit DIMETHYL channels. Unblock: Add the DIMETHYL4 row of every raw file.
- `no-sample-map`: Which sample is in which dimethyl channel, and the control/experiment roles, are inferred from file and folder names; the paper Methods could not be read. Unblock: The paper Methods or a sample-to-channel table from the authors.
- `contradicting-evidence`: Two pairs of deposited raw files are byte-identical (PRIDE checksums): Figure2_4_2_1.raw = Table1_20150825_standard_proteins_mixture_SM1L2H_Exp_1.raw and Figure2_4_2_2.raw = Table1_20150825_standard_proteins_mixture_SM1L2H_Exp_2.raw. The draft gives the four files different source names in two sample groups, so two acquisitions are counted twice. Unblock: Give each identical pair one source and assay identity, or have the submitters supply the intended files.

## Files

- `sandbox/PXD005181/BLOCKED.md` — this note
- `sandbox/PXD005181/PXD005181.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD005181/PXD005181.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD005181/PXD005181.provenance.json` — local draft artifact, preserved for reference only
