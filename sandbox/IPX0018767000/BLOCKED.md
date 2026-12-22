# IPX0018767000 (PXD082052) — BLOCKED

- iProX: IPX0018767000 — https://www.iprox.cn/page/project.html?id=IPX0018767000
- ProteomeXchange: PXD082052 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD082052

## Status

**BLOCKED — no SDRF generated.** The deposit exposes no file list, so no run can be named.

## Dataset

Integrated N- and O-glycoproteomics of human serum: normal controls (n = 10), mild cognitive
impairment (n = 10) and Alzheimer's disease (n = 9).

## Why it is blocked

1. **No subprojects and no files.** The iProX API returns the project record (title and description)
   but lists **no subproject**, so there is no file list of any kind: no run names, no search outputs,
   no sample sheet. An SDRF row must name a deposited file, and none is exposed.
2. **The design is only a cohort summary.** The description gives group sizes (10/10/9) but, without
   the run list, individual samples cannot be tied to a group, and no accession-level metadata is
   available to do it.

## What would unblock it

A populated subproject with the run list (and ideally the sample sheet mapping each serum sample to
its group), after which the usual three-group design can be annotated.
