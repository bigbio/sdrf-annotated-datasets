# IPX0020149000 (PXD085396) — BLOCKED

- iProX: IPX0020149000 — https://www.iprox.cn/page/project.html?id=IPX0020149000
- ProteomeXchange: PXD085396 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD085396

## Status

**BLOCKED — no SDRF generated.** The run-to-sample map cannot be reconciled with the deposited
search output, and the mouse subproject has no sample map at all.

## Dataset

FABP5 regulation in Alzheimer's disease models. Two subprojects:
- IPX0020149001 — label-free proteomics of APPswe SH-SY5Y cells: 12 runs
  (`SY5Y1..SY5Y6`, `KO91..KO93`, `FABP5OE1..FABP5OE3`) plus `cell_protein.xlsx`.
- IPX0020149002 — hippocampal tissue of 5xFAD mice: 11 runs
  (`A2..A6_DDA90min`, `OE1..OE3_DDA90min`, `sh1..sh3_DDA120min_400ng`) plus `HIP_proteins_20261008.xlsx`.

## Why it is blocked

1. **The cell search output covers only nine of the twelve deposited runs.** `cell_protein.xlsx`
   carries nine samples — FABP5 (x3), KO9 (x3) and SY5Y (x3) — while the deposit holds **six**
   `SY5Y*` runs plus KO9 and FABP5OE triplicates. Nothing states whether SY5Y1-3 or SY5Y4-6 (or all
   six) are the analysed controls, so the control runs cannot be assigned.
2. **The mouse search output does not describe the mouse samples.** `HIP_proteins_20261008.xlsx`
   repeats the same nine cell-line samples (FABP5, KO9, SY5Y x3) and contains no `A*`, `OE*` or `sh*`
   sample, so the eleven hippocampal runs have no group or replicate assignment anywhere in the record.
3. **No protocols and no publication.** Both subprojects have empty experiment and informatics
   protocols, and no publication matching this dataset was found in Europe PMC.

## Sources exhausted

- iProX records for both subprojects (file lists, empty protocols)
- The two deposited PD search outputs (`cell_protein.xlsx`, `HIP_proteins_20261008.xlsx`)
- Europe PMC searches for FABP5 / 5xFAD / APPswe proteomics

## What would unblock it

A sample sheet or PD/MaxQuant report naming the sample behind each raw run in both subprojects
(especially which `SY5Y*` runs were analysed, and the `A*`/`OE*`/`sh*` group assignments).
