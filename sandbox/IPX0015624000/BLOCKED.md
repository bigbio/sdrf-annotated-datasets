# IPX0015624001 (PXD074133)

BLOCKED: the six runs fall into two batches (`FPEP240153926`, `FPEP240153927`) with no deposited
mapping to the metformin-treated versus control EVs, and the subproject has no protocol. No SDRF is
provided.

- iProX: IPX0015624000 — https://www.iprox.cn/page/project.html?id=IPX0015624000
- ProteomeXchange: PXD074133 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD074133
- Organism: Rattus norvegicus. Instrument: Orbitrap Astral.

## Why blocked
1. The description says "EVs isolated from metformin treated adipose-derived stem cells", but the runs
   are `Astral-2_8_FPEP240153926-1A..3A` and `Astral-2_8_FPEP240153927-1A..3A`. Nothing states which
   batch is the metformin arm.
2. The subproject has no experiment or informatics protocol and no detail object beyond the species, so
   the cleavage agent is also unrecorded.
3. The DIA-NN `report.pg_matrix.tsv` columns are the raw file names; no group labels are deposited.

## What would unblock
- A sample sheet mapping `FPEP240153926` and `FPEP240153927` to the metformin/control arms, and the
  digestion protocol.
