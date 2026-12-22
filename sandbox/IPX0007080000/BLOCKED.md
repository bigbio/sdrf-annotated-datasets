# IPX0007080001 (PXD045683)

BLOCKED: the five runs are chemistry/method-development reactions with reagent codes (`Halo_1y`,
`RB2`, `IAacid_TBTA_TCI`) and no defined sample groups. No SDRF is provided.

- iProX: IPX0007080000 — https://www.iprox.cn/page/project.html?id=IPX0007080000
- ProteomeXchange: PXD045683 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD045683
- Organism: Homo sapiens (cell proteome). Instrument: Orbitrap Exploris 480.

## Why blocked
1. The subproject is "Pyridinium-based protein profiling for cysteine proteome": runs are
   `Halo_1y_02-20230731`, `Halo_1y_02-20230801` (two technical repeats), `RB2_1_20230905` and
   `IAacid_TBTA_TCI_20230906/07`. `RB2` and `IAacid_TBTA_TCI` are reagent/control codes that the
   deposit never defines, and there is no biological comparison or replicate structure.
2. The accompanying tables (`global.modsummary.xlsx`, `CETYSDHK_modification sites.xlsx`) are mass-shift
   summaries from open/offset searches, not a sample-level quantitative design.
3. A truthful factor cannot be stated: the runs differ in labelling chemistry, not in a defined
   experimental condition.

## What would unblock
- A sample sheet defining each run's reagent/condition and the intended comparison (if any).
