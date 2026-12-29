# IPX0003855000 (PXD032114) — BLOCKED

- iProX: IPX0003855000 — https://www.iprox.cn/page/project.html?id=IPX0003855000
- ProteomeXchange: PXD032114 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD032114

## Status

**BLOCKED — no SDRF generated.**

## Dataset

Candida albicans isolates from VVC patients (SWATH-MS)

20 entries: `...wiff` plus `...wiff.scan` pairs for strains 2284C, 5257B, 9470A, ATCC, E424B and others.

## Why it is blocked

Each acquisition is split into a `.wiff` and a `.wiff.scan` file, so the run set has to be reconstructed; the strain identifiers carry no group (VVC isolate versus ATCC reference) and no replicate structure, and the record does not define them.

## What would unblock it

A sample sheet or search-output table that maps each deposited run to its sample, condition and
replicate (and, for isobaric experiments, each channel to its sample).
