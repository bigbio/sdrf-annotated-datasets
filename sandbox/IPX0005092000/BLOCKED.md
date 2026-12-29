# IPX0005092000 (PXD036870) — BLOCKED

- iProX: IPX0005092000 — https://www.iprox.cn/page/project.html?id=IPX0005092000
- ProteomeXchange: PXD036870 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD036870

## Status

**BLOCKED — no SDRF generated.**

## Dataset

Chlamydomonas reinhardtii CC125 under cadmium stress

20 runs `CC125_110umolCd_<0|12|24|48|72>h_Bio<1|2>_<1|2>`, i.e. five time points x two biological replicates x two injections.

## Why it is blocked

The design is fully readable from the names, but the record never states the acquisition mode (no DDA/DIA statement, no search-engine or DIA analysis file), and `comment[proteomics data acquisition method]` is a required column with no sentinel; asserting DDA or DIA would be an unverified guess.

## What would unblock it

A sample sheet or search-output table that maps each deposited run to its sample, condition and
replicate (and, for isobaric experiments, each channel to its sample).
