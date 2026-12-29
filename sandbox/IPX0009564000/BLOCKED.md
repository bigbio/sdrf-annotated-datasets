# PXD055219 / IPX0009564000 - BLOCKED

**Project:** Epigenetic reader ZMYND11 noncanonical function restricts HNRNPA1-mediated stress granule formation and oncogenic activity (Signal Transduct Target Ther 2024, PMID 39341825).
**Subproject IPX0009564001:** Co-IP / MS analysis of ZMYND11 in prostate cancer cells (Homo sapiens, Orbitrap Fusion, label-free).

## What the deposit contains
- Twelve RAW runs `20221123-LianCheng-1.raw` ... `20221123-LianCheng-12.raw`.
- One Proteome Discoverer result `20221123-LianCheng-LFQ.pdResult` and the iProX submission XML.

## Why no SDRF is proposed
The subproject summary says gel bands were excised, destained, trypsinized and analysed by LC-MS/MS, and the project description says Co-IP and MS of ZMYND11. The deposit does not state what the twelve numbered runs represent: whether they are ZMYND11 immunoprecipitates, IgG/vector controls, different gel bands, different transfection conditions, or replicates, and in what grouping. There is no sample sheet, no group definition and no channel/condition map anywhere in the record or XML.

An SDRF needs one row per run with a sample identity and a defensible sample-level factor. With twelve sequentially numbered runs of an immunoprecipitation and no statement of which are bait versus control (or how many replicates per arm), any assignment - e.g. treating 1-6 as IP and 7-12 as control, or calling all twelve replicates - would invent the study design.

## What would unblock it
A sample sheet mapping each numbered run to its sample type (ZMYND11 IP, control IgG, input, gel band), cell line/transfection condition, and biological replicate, plus the number of gel bands per lane if the runs are band-level fractions.
