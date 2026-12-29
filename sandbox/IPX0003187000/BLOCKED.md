# IPX0003187000 (PXD026737)

- iProX: IPX0003187000 - https://www.iprox.cn/page/project.html?id=IPX0003187000
- ProteomeXchange: PXD026737 - https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD026737


## Status
**BLOCKED — no SDRF generated or submitted.** The deposited raw files do not correspond to the multi-sample design.

## Dataset
- **Title:** Legionella pneumophila life stage-specific proteins regulated via ClpP-dependent
- **Repository:** PXD026737, iProX **IPX0003187000**, subproject IPX0003187001
- **Publication:** PMID 35427813
- **Files:** two `.RAW` files (`LP02XP02pdResult.RAW`, `CHCTpdResult.RAW`) plus two `.pdResult`, two mzTab and search tables.

## Why it is blocked
- The study design is multi-condition: WT vs ΔclpP, RP vs TP life stages, plus a ClpP-trapping substrate experiment, each in biological triplicates (stated in the protocol).
- The deposit contains only **two** raw files whose names are not sample-level (`...pdResult.RAW`), and the accompanying `.pdResult`/mzTab files are combined search outputs. There is no mapping from the two runs to the WT/ΔclpP, RP/TP or trap samples, and the run count (2) cannot represent a triplicate multi-condition design.
- Annotating two opaque runs with a fabricated multi-sample design would misrepresent the dataset.

## What would unblock it
- The individual raw files (or a manifest) with the sample/condition/replicate for each run.
