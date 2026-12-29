# IPX0002866000 (PXD025090)

- iProX: IPX0002866000 - https://www.iprox.cn/page/project.html?id=IPX0002866000
- ProteomeXchange: PXD025090 - https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD025090


## Status
**BLOCKED — no SDRF generated or submitted.** The group semantics and the sampled material cannot be resolved.

## Dataset
- **Title:** honeybee biology and Royal jelly functionality
- **Subproject:** IPX0002866001 — "Integrated proteomic and N-glycoproteomic profiling reveal the age-dependent nutritional demand of royal jelly during queen larvae development"
- **Repository:** PXD025090, iProX **IPX0002866000**
- **Files:** 27 raw runs, PEAKS/MZIdentML search outputs
- **Publication:** none found (dataset publication pending; no matching paper in Europe PMC)

## Why it is blocked
- Runs are named `<24|48|70>H_<n>`, `<24|48|70>L_<n>` and `<24|48|70>-T<n>` (three timepoints × three sample classes × three replicates).
- The iProX protocol only says royal jelly was harvested at 24 h, 48 h and 70 h and subjected to proteome and N-glycoproteome analysis. It does not define what `H`, `L` and `T` mean, and no paper/supplementary table explains them. Guessing three sample classes would fabricate the design.
- `royal jelly` has no term in UBERON/BTO, so the required `characteristics[organism part]` cannot be given a verified value either.

## What would unblock it
- A definition of the H/L/T sample classes (e.g. high/low nutrition vs total, proteome vs N-glycoproteome), plus a term or explicit free-text basis for the royal-jelly sample.
