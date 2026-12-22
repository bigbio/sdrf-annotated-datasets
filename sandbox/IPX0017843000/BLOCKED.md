# IPX0017843000 (PXD081242) — BLOCKED

- iProX: IPX0017843000 — https://www.iprox.cn/page/project.html?id=IPX0017843000
- ProteomeXchange: PXD081242 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD081242

## Status

**BLOCKED — no SDRF generated.**

## Dataset

Six runs in two shRNA arms (`shNC`, `shZDHHC5`).

## Why it is blocked

The arms are readable, but the deposit names no instrument (PROXI has no record and the protocol stops before the MS section), and `comment[instrument]` is required with no sentinel.

## What would unblock it

A sample sheet or search-output table that maps each deposited run to its sample, condition and
replicate (and, for isobaric experiments, each channel to its sample).
