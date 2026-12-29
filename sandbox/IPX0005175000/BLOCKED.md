# PXD040714 / IPX0005175000 - BLOCKED

**Project:** Comparison of proteomic analysis of the effects of iron and bacterial cell density on the growth of *Vibrio splendidus* (paper: "Proteomic analysis reveals the adaptation of Vibrio splendidus to an iron deprivation condition", PMID 36922441, doi:10.1007/s00253-023-12460-0; not open access).
**Subprojects:** IPX0005175001 (iron effect) and IPX0005175002 (cell-density effect), both *Vibrio splendidus* ATCC 33789, Q Exactive HF-X.

## What the deposit contains
- The same nine RAW files (`HFX1_FPEP220015951-1A.raw` ... `HFX1_FPEP220015959-1A.raw`) are listed in both subprojects.
- Protocols define three conditions: group A (normal 2216E, OD600 0.4), group B (2216E + 2,2'-bipyridine, iron deprivation, OD600 0.4) and group C (normal 2216E, OD600 0.8). Subproject 1 compares A vs B, subproject 2 compares A vs C.
- A Proteome Discoverer PeptideGroups table exists only for the first run; its columns are `Abundances ... F1: Sample` ... `F9: Sample`, i.e. the nine RAW files are treated as nine fractions named only by channel/fraction number, with no condition labels.

## Why no SDRF is proposed
The nine run names (`HFX1_FPEP22001595x-1A`) carry no group letter, and neither subproject record, the PD output, nor the accessible paper abstract gives a run-to-group table. With three conditions and nine runs the plausible layouts (3 replicates per group, or 9 fractions of one multiplexed sample) cannot be distinguished from the deposit.

An SDRF would have to invent the A/B/C assignment for every run, which determines both comparisons, and duplicating the same nine runs across the two subprojects would represent one experiment as two different ones without evidence.

## What would unblock it
A run-to-group table for the nine HFX1 files (which runs are A, B and C; whether they are replicates or fractions), and confirmation of how the two subprojects relate to the same file set.
