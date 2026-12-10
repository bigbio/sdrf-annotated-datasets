# PXD061945 (iProX IPX0008349000): BLOCKED — run→patient/group map not deposited

Reviewed 2026-12-01 from the [iProX project](https://www.iprox.cn/page/project.html?id=IPX0008349000), the
paper [10.1167/iovs.66.3.19](https://doi.org/10.1167/iovs.66.3.19) (PMC11905629), the deposited DIA-NN matrix, and the raw headers.

## What the study is
Human plasma proteome (DIA, Orbitrap Astral, DIA-NN) comparing **XFG (exfoliation glaucoma, n=10)**, **XFS (exfoliation syndrome, n=12)**
and **ARC (age-related cataract controls, n=12)** — 34 plasma samples.

## What is resolvable (annotated here)
- 34 deposited Thermo `.raw` runs `Astral-2_15_FPEP2301386xx/7xx-1A.raw`; organism *Homo sapiens*; organism part blood plasma.
- Orbitrap Astral; DIA; label-free; trypsin; DTT reduction; iodoacetamide alkylation; carbamidomethyl(C) fixed.

## BLOCKED: why this is in `sandbox/`, not `datasets/`
No deposited/public source maps an individual run id (`FPEP2301386xx/7xx`) to a patient or to the XFG/XFS/ARC group:
- iProX `subdatafilesInfo`: no sample/group fields.
- Thermo `.raw` headers (checked): only `OriginalRawFileNameWithoutExtension` and `DisplayRowNumber`; no sample name/group.
- `report.pg_matrix.tsv`: run-id columns only, and it lists 42 runs vs the 34 deposited raws.
- Paper and supplement: aggregate counts only (XFG 10 / XFS 12 / ARC 12); no run-level sample table; Europe PMC full-text/supplement endpoints returned HTTP 500/503.

So `characteristics[disease]` and `factor value[disease]` are `not available`; the file documents the runs and technical metadata only.

## What would unblock
A submitter sample sheet mapping FPEP run ids → patient/diagnosis (XFG/XFS/ARC). Then this could move to `datasets/IPX0008349000/` with full factors.

## Validation
- parse_sdrf validate-sdrf (ms-proteomics + dia-acquisition): exit 0
- sdrf-tools structure OK; check CLEAN; reconcile agrees; score 88/100 (Design 100); convert-openms SUCCESS
