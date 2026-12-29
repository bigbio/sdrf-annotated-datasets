# IPX0011450001 (PXD062153)

BLOCKED: the six runs are named A1-A3 and B1-B3 with no group label; the deposited PD export labels the
samples only Pg_1-Pg_6. No SDRF is provided.

- iProX: IPX0011450000 — https://www.iprox.cn/page/project.html?id=IPX0011450000
- ProteomeXchange: PXD062153 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD062153
- Organism: Mus musculus (bladder cancer cells). Instrument: LTQ.
- No publication linked.

## Why blocked
1. A/B is not defined anywhere; the description compares PGC-1α siRNA versus control, but neither the
   record nor `Groups.xls` maps A or B to either arm.
2. The PD export uses generic `Pg_1`…`Pg_6` columns, so no data-derived assignment is possible either.

## What would unblock
- A run → group table (A = control or siRNA) or the experimental design file.
