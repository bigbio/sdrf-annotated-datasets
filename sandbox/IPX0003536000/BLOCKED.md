# IPX0003536000 (PXD028689) — BLOCKED

- iProX: IPX0003536000 — https://www.iprox.cn/page/project.html?id=IPX0003536000
- ProteomeXchange: PXD028689 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD028689

## Status

**BLOCKED — no SDRF generated.**

## Dataset

THEMIS as SHP1 substrate (PEPSI, HDX, phospho)

Five subprojects: PEPSI IPs (6+6+6 runs), HDX (four single-file zips), phospho (4 runs).

## Why it is blocked

This is five different experiments with incompatible designs (immunoprecipitation substrate screens, hydrogen-deuterium exchange, and a phosphosite comparison). The HDX arms are single archives whose contents are not listed, and the phospho runs (`EV`, `The`, `IVK1`, `IVK2`) are not defined, so neither a single SDRF nor a per-assay split can be completed without the missing maps.

## What would unblock it

A sample sheet or search-output table that maps each deposited run to its sample, condition and
replicate.
