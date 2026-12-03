# IPX0009602000 (PXD055453)

- iProX: IPX0009602000 - https://www.iprox.cn/page/project.html?id=IPX0009602000
- ProteomeXchange: PXD055453 - https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD055453


## Status
**BLOCKED — no SDRF generated or submitted.** The raw files carry no sample-level metadata and the design cannot be reconstructed.

## Dataset
- **Title:** Clinical response characteristics of salivary proteins in the management strategy of diabetes-associated periodontitis
- **Repository:** PXD055453, iProX **IPX0009602000**, two subprojects:
  - IPX0009602001 — salivary proteome and PRM (Q Exactive HF), 14 raw runs (`SAI_*`, `SBI_*`)
  - IPX0009602004 — salivary proteome and DIAMS (Orbitrap Fusion Lumos), 63 raw runs named `100.raw` … `162.raw` plus DDA runs
- **Publication:** none found (dataset publication pending)

## Why it is blocked
- The design is a test group (supragingival scaling + subgingival scraping/root planing) vs a control group (supragingival scaling only), with saliva sampled around treatment. The deposit contains no group table: subproject 1's `SAI`/`SBI` prefixes are not defined, and subproject 2's raw files are numeric (`133.raw`, …) with no sample/treatment/timepoint link.
- No paper or supplementary sample table is available (publication pending).
- Two different instruments and acquisition modes (PRM vs DIAMS) across subprojects further divide the file set, but the split is not the blocker — the missing sample→group/timepoint map is.

## What would unblock it
- A sample manifest linking each raw file to group (test/control), patient, and sampling timepoint, and ideally the instrument/model per subproject.
