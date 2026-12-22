# IPX0007362000 (PXD046306) — BLOCKED

- iProX: IPX0007362000 — https://www.iprox.cn/page/project.html?id=IPX0007362000
- ProteomeXchange: PXD046306 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD046306

## Status

**BLOCKED — no SDRF generated.** The runs exist only inside monolithic archives, so no run can be
named, and the sample count in the record does not match the deposited analysis.

## Dataset

Metaproteomics of a thiocyanate-degrading microflora; microflora sampled at 10, 20 and 30 h of
degradation with three parallel samples per timepoint (9 samples). timsTOF Pro; MaxQuant label-free
subproject (IPX0007362002) and SpectroDive PRM subproject (IPX0007362001).

## Why it is blocked

1. **No run-level file names.** The two acquisition subprojects deposit `4D-PRM.tar` (~12.2 GB) and
   `Label free.zip` (~25.6 GB) as their only RAW entries; neither the iProX record nor PROXI lists
   individual raw runs, and an SDRF row must name one deposited run file.
2. **The deposited analysis does not match the described design.** `Peptide groups.xlsx` was fetched
   and parsed: its MaxQuant experiment columns are `GM1-3`, `GA1-3`, `TP1-3`, `TM1-3`, `TA1-3` and
   `GP1-3` — **18 experiments**, while the record describes 9 samples at 10/20/30 h x 3. Nothing maps
   those six experiment triplets to timepoints, and the raw-file column that would bind them lives only
   in `summary.txt` inside the 25.6 GB archive.
3. **No publication found** to supply the timepoint-to-run mapping (PROXI publication field empty).

## What would unblock it

Individual run files, or `summary.txt` (raw file to experiment) together with a statement of which
experiment triplet is which timepoint and condition.
