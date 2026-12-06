# IPX0016730000 (PXD077357)

BLOCKED: the subproject deposits a single metaproteomic run and no design or sample metadata. No SDRF is
provided.

- iProX: IPX0016730000 — https://www.iprox.cn/page/project.html?id=IPX0016730000
- ProteomeXchange: PXD077357 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD077357
- Organism: environmental ascomycete sample. Instrument: Orbitrap Astral.
- No publication linked.

## Why blocked
1. One raw only (`MLA1500384_GH2601_1.raw`) with a Spectronaut `.sne`; no groups, replicates or sample table.
2. The protocol describes an extracellular-enzyme metaproteomic analysis of a culture supernatant, so the "sample" is a community, and the record does not define the reactor, time point or condition.
3. `comment[cleavage agent details]` and the isolation source cannot be filled from the record.

## What would unblock
- The reactor/sample design (condition, time, replicate) and the digestion/enrichment protocol.
