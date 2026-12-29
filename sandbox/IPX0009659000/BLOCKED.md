# IPX0009659000 (PXD055569)

- iProX: IPX0009659000 - https://www.iprox.cn/page/project.html?id=IPX0009659000
- ProteomeXchange: PXD055569 - https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD055569


## Status
**BLOCKED — no SDRF generated or submitted.** The run→sample/group mapping is not recoverable from the accessible record.

## Dataset
- **Title:** Bone-protective effects of neutralizing angiopoietin-like protein 4 monoclonal antibody in rheumatoid arthritis
- **Repository:** ProteomeXchange **PXD055569**, iProX project **IPX0009659000**, subproject **IPX0009659001**
- **Publication:** Ke et al., *Molecular Therapy* 2024, doi:10.1016/j.ymthe.2024.09.031 (PMID 39367607). Subscription-only; full text and supplementary were not retrievable (Europe PMC returned HTTP 500, NCBI blocked). Two supplementary PDFs (mmc1/mmc2) were retrieved from the Elsevier CDN and contain no sample-to-run table.
- **Organism:** Rattus norvegicus (male Lewis rats, AIA model)
- **Instrument / method:** timsTOF Pro, Pro-DIA, Spectronaut Pulsar 18.4
- **Files:** 15 raw `.d` runs are packed inside a single **61 GB** `蛋白组.zip`. The ZIP contains four split tar parts; the archive's `contents-split.txt` lists 15 raw directories named `12480-1` … `12480-15`.

## Why it is blocked
- The proteomics group labels are available: `Protein quantitation.xlsx` / `Peptides.xlsx` have 15 sample columns — CON-2, CON-7, CON-11, CON-14, CON-17 (5 controls), AIA-5, AIA-13, AIA-18, AIA-19, AIA-23 (5 AIA), Ab-3, Ab-9, Ab-10, Ab-12, Ab-21 (5 anti-cANGPTL4 Ab).
- The mapping from those sample columns to the raw run names `12480-1` … `12480-15` exists only in `MSMS/raw_data/DZLM2024012480-b1-ConditionSetup.tsv` inside tar part 004.
- Tar part 004 is a **27 GB compressed / 49 GB uncompressed** deflate stream inside the ZIP. It is not randomly addressable: reaching `ConditionSetup.tsv` requires downloading and decompressing the multi-GB prefix, which is not feasible in this environment. No other copy of the mapping (iProX API, XML, search tables, supplement) was found.
- The run numbers are not group-coded, and assigning 1–5/6–10/11–15 to CON/AIA/Ab would be an invented map; the skill forbids inventing a sample/channel map.

## What would unblock it
- The contents of `DZLM2024012480-b1-ConditionSetup.tsv`, or
- A table mapping `12480-1` … `12480-15` to the CON/AIA/Ab sample IDs, or
- A smaller deposit that exposes the raw files individually instead of one 61 GB ZIP.

Once the map is available, the design is straightforward: 3 groups × 5 samples, synovial tissue, rheumatoid arthritis AIA model, DIA on a timsTOF Pro.
