# IPX0016429000 (PXD076738)

- iProX: IPX0016429000 - https://www.iprox.cn/page/project.html?id=IPX0016429000
- ProteomeXchange: PXD076738 - https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD076738


## Status
**BLOCKED — no SDRF generated or submitted.** The 46 samples cannot be assigned to the 37 sensitive / 9 resistant groups.

## Dataset
- **Title:** Proteomics for FFPE tissues of ovarian cancer
- **Repository:** PXD076738, iProX **IPX0016429000**, subproject IPX0016429002
- **Files:** 46 FFPE `.raw` runs named by numeric sample IDs (`54186`, `54202`, … `60724`), 46 search `*_gene.txt` files, XML.
- **Publication:** none linked.

## Why it is blocked
- The study is a discovery cohort of 46 EOC patients (37 platinum-sensitive, 9 resistant), but the raw names and the per-sample search text files carry only numeric sample IDs — no response/group column anywhere in the accessible deposit.
- No publication or supplementary table was found to map the IDs to response.
- An SDRF without the response factor would omit the only variable the dataset is built on; inventing a 37/9 split (e.g. by ID ranges) would be fabrication.

## What would unblock it
- A sample-to-response table (sample ID → sensitive/resistant), or the publication/supplement with that mapping.
