# PXD083089 (iProX IPX0019132000): BLOCKED — run→sample map not deposited

Reviewed 2026-12-02 from the [iProX project](https://www.iprox.cn/page/project.html?id=IPX0019132000), the PX record/Description, the Spectronaut export, and the deposited tar.

## What the study is
DIA proteomics of Masson pine (*Pinus massoniana*) kernels/tissue; **Test vs CK at 0/2/7 days** (n=3 each = 18 samples); timsTOF Pro (Pro 2), Spectronaut Pulsar 17.5; iRT-spiked.

## What is resolvable (annotated here)
- 18 Bruker `.d` runs `DZLM2023060764-1..18` (Slot2-19..36), recovered by tar-header enumeration from `DZLM2023060764-4D-DIA.tar` (~77 GB).
- Design (Test/CK × 0d/2d/7d × R1-3) from the Spectronaut `Protein quantitation.xlsx` columns.
- timsTOF Pro, DIA, label-free, trypsin (Trypsin/P per deposit), no PTMs (MS:1002864).

## BLOCKED: why this is in `sandbox/`, not `datasets/`
- The mapping from each `.d` run to the Spectronaut sample label (Test_0d_1 … CK_7d_3) is an **order-preserving inference** (run/acquisition order ↔ column order). No deposited source (tar, PX XML, iProX API, xlsx, .d metadata) states which `.d` is which Test/CK/timepoint/replicate.
- This is an unverifiable sample→file map, so the record belongs in `sandbox/` until the submitter confirms the assignment.

## What would unblock
A sample sheet / Spectronaut experiment setup mapping `DZLM2023060764-<n>_Slot...d` → Test/CK / 0d-2d-7d / replicate. Then this can move to `datasets/IPX0019132000/`.

## Validation
- parse_sdrf validate-sdrf (ms-proteomics + plants + dia-acquisition): exit 0 (0.1.6 & 0.1.7)
- sdrf-tools structure OK; check CLEAN; score 88/100 (Design 100); reconcile agrees; convert-openms SUCCESS
