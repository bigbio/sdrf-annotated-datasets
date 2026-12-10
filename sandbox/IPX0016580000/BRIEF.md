# PXD076840 (iProX IPX0016580000): BLOCKED — method-development phosphoproteomics, no protocol

Reviewed 2026-12-02 from the [iProX project](https://www.iprox.cn/page/project.html?id=IPX0016580000) and the PX record/Description.

## What the study is
O-phosphoproteomic workflow development in *Corynebacterium glutamicum* ATCC 13032: Ti-IMAC phosphopeptide enrichment, offline RP prefractionation, EThcD/HCD on an Orbitrap Eclipse. The 33 unique runs span method optimization (IMAC material comparison, incubation time, protein input, Hf/Ti-IMAC, N-starvation vs N-replete).

## What is resolvable (annotated here)
- 33 unique Thermo `.raw` runs (PX lists 66 entries = each run twice); organism *C. glutamicum*; Orbitrap Eclipse; DDA; label-free; Phospho(S,T,Y) variable (PX MOD:00696).
- Per-run `condition` read from the descriptive run names.

## BLOCKED: why this is in `sandbox/`, not `datasets/`
- No experiment/informatics protocol or search-parameters file is deposited (iProX subProjectInfo null); no paper (PX publication pending). Only phospho(S,T,Y) is asserted; the enzyme (trypsin) is best-effort, tolerances and other mods are not claimed.
- It is a method-development dataset with no single biological design and no replicate grouping; biological replicate = 1 for all runs (no indices invented), no factor asserted.
- PX lists each run twice (duplicate listing).

## What would unblock
A search-parameters file (full modifications, tolerances) and a defined experimental design; then this could move to `datasets/IPX0016580000/`.

## Validation
- parse_sdrf validate-sdrf (ms-proteomics): exit 0
- sdrf-tools structure OK; check CLEAN; score 83/100 (no design factor — expected for BLOCKED); reconcile agrees; convert-openms SUCCESS
