# IPX0005001005 (PXD036837) — BLOCKED

- iProX: IPX0005001005 — https://www.iprox.cn/page/project.html?id=IPX0005001005
- ProteomeXchange: PXD036837 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD036837

## Status

**BLOCKED — no SDRF generated.**

## Dataset

db/db mouse kidney PRM validation

21 runs mixing `0486-CON1-3`, `0486-DDA-1..6` and `0486-MDL*`.

## Why it is blocked

The deposit mixes a PRM validation set with a DDA set; the CON/DDA/MDL tokens are not defined, and the PRM targets are not listed, so the runs cannot be assigned to groups.

## What would unblock it

A sample sheet or search-output table that maps each deposited run to its sample, condition and
replicate (and, for isobaric experiments, each channel to its sample).
