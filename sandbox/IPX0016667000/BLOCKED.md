# IPX0016667000 (PXD077180) — BLOCKED

- iProX: IPX0016667000 — https://www.iprox.cn/page/project.html?id=IPX0016667000
- ProteomeXchange: PXD077180 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD077180

## Status

**BLOCKED — no SDRF generated.**

## Dataset

Shank3 knockout rat M1 cortex after early enrichment

Eight `.d.zip` runs: `KC1-3`, `KE1-3`, `WC1`, `WC2`, `WC3`.

## Why it is blocked

The K/W prefix (knockout/wild type) is readable, but the C/E suffix is not defined anywhere, and `WC2` is filed as a non-RAW entry (`timsTOF_HT_DIA_X0061251206-Z01_WC2_GE1_1_57233.d.zip` under 'other'), so even the wild-type group's file set is inconsistent.

## What would unblock it

A sample sheet or search-output table that maps each deposited run to its sample, condition and
replicate (and, for isobaric experiments, each channel to its sample).
