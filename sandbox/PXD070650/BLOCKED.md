# PXD070650 — BLOCKED

`PXD070650` is held in `sandbox/PXD070650/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

## Uncertain / conflicting values (recorded in the evidence manifest)

1. **Manganese treatment versus raw header `Mg` (conflict, resolved; flagged for author confirmation).** Rows 2, 9, 16 (`SYJMX250108_RE_02`, `SYJMX250108_RE_11`, `SYJMX240522_16`): the deposited design workbook labels the condition `500 µM Mn`, Methods lists manganese acetate tetrahydrate, and Figure 5F source data columns are `+Mn`; however all three raw `_HEADER.TXT` Sample Descriptions say `Mg 500 uM` / `+ 500 uM Mg`. The SDRF uses **manganese (500 µM)** by the sample-metadata source order (authors' design workbook and paper > raw sample description) and records the conflict (`rule: sample`, `resolved`, raw header rejected).
2. **Acquisition method (`comment[proteomics data acquisition method]`, unresolved conflict).** Every raw file contains a single MS1 TOF MS function (no MS2 function, no precursor selection); t

## Files

- `sandbox/PXD070650/BLOCKED.md` — this note
- `sandbox/PXD070650/PXD070650.sdrf.tsv` — local draft artifact, preserved for reference only
- `sandbox/PXD070650/PXD070650.evidence.json` — local draft artifact, preserved for reference only
- `sandbox/PXD070650/PXD070650.provenance.json` — local draft artifact, preserved for reference only
