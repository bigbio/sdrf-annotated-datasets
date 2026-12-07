# IPX0005344000 (PXD038056)

BLOCKED: the fifteen runs are TMTpro fractions of one batch with no channel → sample map, so the
YexiangB versus OsMKK3-mutant design cannot be attached to them. No SDRF is provided.

- iProX: IPX0005344000 — https://www.iprox.cn/page/project.html?id=IPX0005344000
- ProteomeXchange: PXD038056 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD038056
- Organism: Oryza sativa. Instrument: Orbitrap Exploris 480.
- No publication linked.

## Why blocked
1. `summary.txt` names every run's Experiment `batch01` with Fraction 1–15 and LC-MS run type
   "Reporter ion MS2", i.e. fractions of one TMTpro plex; the channel → genotype assignment is absent.
2. `parameters.txt` does not carry the TMT design or sample names.
3. Without the channel map, a row cannot be attributed to YexiangB or the mutant.

## What would unblock
- The TMTpro channel → sample table (or the MaxQuant experimental design file).
