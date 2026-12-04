# IPX0011653000 (PXD070970) — BLOCKED

- iProX: IPX0011653000 — https://www.iprox.cn/page/project.html?id=IPX0011653000
- ProteomeXchange: PXD070970 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD070970

## Status

**BLOCKED — no SDRF generated.** Forty serum runs are named only by a cohort index and no file maps
them to subjects or groups.

## Dataset

PEA_BC multi-omics project, serum proteomics subproject IPX0011653001: 40 DIA runs named
`20241025_DIA_peabc_<n>.raw` (n is a sample index), Q Exactive HF-X.

## Why it is blocked

1. **The run names carry only an index.** `peabc_204` … `peabc_218` and the neighbouring numbers give
   no group, subject or replicate. The subproject contains the raw files and the XML only — no sample
   sheet, no search output, no clinical table.
2. **The project description is multi-omics, not per-sample.** It names serum proteomics, gut
   bacteriome, gut mycobiome and faecal lipidomics, but not which subject belongs to which arm, so the
   proteomics rows cannot be grouped.

## What would unblock it

A sample sheet mapping each `peabc_<n>` run to subject, group and timepoint.
