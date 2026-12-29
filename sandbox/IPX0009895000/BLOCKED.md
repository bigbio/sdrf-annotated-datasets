# IPX0009895000 (PXD068459)

- iProX: IPX0009895000 - https://www.iprox.cn/page/project.html?id=IPX0009895000
- ProteomeXchange: PXD068459 - https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD068459


## Status
**BLOCKED — no SDRF generated or submitted.** Two independent facts cannot be resolved from the accessible record.

## Dataset
- **Title:** Gut microbial genetic variation prolongs host healthy longevity and remodels metabolome and proteome in Drosophila melanogaster
- **Repository:** PXD068459, iProX **IPX0009895000**, subproject IPX0009895001
- **Publication:** *Advanced Science* 2025, doi:10.1002/advs.202505469 (PMC12713025, OA)
- **Files:** 74 Sciex `.wiff` runs (plus `.wiff.scan`/`.wiff.quant` companions), 5 replicates per yeast-strain group.

## Why it is blocked
1. **Instrument contradiction.** The PX record lists **LTQ** (MS:1000447, a Thermo instrument), but every deposited raw file is a Sciex `.wiff` containing a Sciex Analyst method header. The actual Sciex model (TripleTOF/QTRAP) is not recorded in the file header and is not stated in the proteomics methods. No defensible `comment[instrument]` value is available.
2. **Opaque strain mapping.** The run names encode 14 yeast strain codes (`321C3`, `6A9`, `8B1`, `8B3`, `15D3`, `2F1`, `3B9`, `ID2`, `2A3`, `2A6`, `2A9`, `2C10`, `2G6`, `3A12`) plus four `BY` control runs. The paper text never mentions these codes, and the supporting-information xlsx files (which likely map codes to deletion genes and control status) are not retrievable (Wiley returns 403; Europe PMC does not expose them).
3. The sampled non-intestinal tissue is not specified beyond "non-intestinal tissues".

## What would unblock it
- The Sciex instrument model (from the lab or raw metadata), and
- The strain-code table (supplementary xlsx or the YKOC deletion list), or permission to use the codes as opaque strain labels with a non-Sciex/instrument-unknown sentinel.

The dataset is otherwise a clean 5-replicate-per-group design and could be annotated quickly once those two facts are available.
