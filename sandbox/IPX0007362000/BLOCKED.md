# IPX0007362000 (PXD046306) — BLOCKED

- iProX: IPX0007362000 — https://www.iprox.cn/page/project.html?id=IPX0007362000
- ProteomeXchange: PXD046306 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD046306

## Status

**BLOCKED — no SDRF generated.** The runs are deposited only inside monolithic archives, so no run
can be named, and the archives are not retrievable from here.

## Dataset

Metaproteomics of a thiocyanate-degrading microflora; microflora sampled at 10, 20 and 30 h of
degradation with three parallel samples per timepoint (9 samples). timsTOF Pro; MaxQuant label-free
subproject (IPX0007362002) and SpectroDive PRM subproject (IPX0007362001).

## Why it is blocked

1. **No run-level file names.** The two acquisition subprojects deposit `4D-PRM.tar` (~12.2 GB) and
   `Label free.zip` (~25.6 GB) as their only RAW entries; neither the iProX record nor PROXI lists
   individual raw runs, and an SDRF row must name one deposited run file.
2. **The archives cannot be read here.** `download.iprox.org` and `download.iprox.cn` fail from this
   host and the www.iprox.cn file endpoint redirects to a CAS login, so `Peptide groups.xlsx` (the
   MaxQuant output carrying the raw-file column) is equally unavailable.
3. **No publication found** to supply the timepoint-to-run mapping (PROXI publication field empty).

## What would unblock it

Individual run files, or the raw-file names from `Peptide groups.xlsx` plus a statement of which
timepoint and replicate each run belongs to.
