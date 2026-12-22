# IPX0002945001 (PXD025147)

BLOCKED: the subproject documents the LC-MS/MS acquisition but never the digestion, so no cleavage
agent can be asserted. No SDRF is provided.

- iProX: IPX0002945000 — https://www.iprox.cn/page/project.html?id=IPX0002945000
- ProteomeXchange: PXD025147 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD025147
- Organism: Arabidopsis thaliana. Instrument: Q Exactive.

## Why blocked
1. The protocol starts from "dried peptides"; the digestion/enzyme step is not described anywhere and
   the subproject has no detail objects beyond the species.
2. The four runs are RDM15-3xFLAG, R5-3xMYC, Col-0-MYC and Col-0-FLAG — a bait versus control AP-MS
   design — but the required `comment[cleavage agent details]` has no evidence.
3. The Proteome Discoverer 2.2 search settings are not deposited (only one .pdResult binary).

## What would unblock
- The digestion protocol (enzyme, alkylation) and the PD search parameter list.
