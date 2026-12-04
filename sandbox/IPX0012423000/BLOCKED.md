# IPX0012423000 (PXD065542) — BLOCKED

- iProX: IPX0012423000 — https://www.iprox.cn/page/project.html?id=IPX0012423000
- ProteomeXchange: PXD065542 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD065542

## Status

**BLOCKED — no SDRF generated.**

## Dataset

CAT-seq and synchronous labelling proteome data

Four subprojects (HeLa 3 runs, CD8 T cells 3, RAW 264.7 5, naive/cytotoxic T 3), dimethyl-labelled, light/heavy ratios quantified in MaxQuant.

## Why it is blocked

Every run is dimethyl-labelled and quantified as a light/heavy ratio within the run; the SDRF needs one row per channel with the sample identity of that channel, and neither the deposit nor a publication maps the light and heavy channels.

## What would unblock it

A sample sheet or search-output table that maps each deposited run to its sample, condition and
replicate (and, for isobaric experiments, each channel to its sample).
