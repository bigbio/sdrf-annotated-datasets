# PXD052292 — annotation blocked

## Blocking issue

The deposit holds 12 SCIEX TripleTOF 6600 SWATH runs named `20230908_TAG_Delia_1.wiff` … `_12.wiff`. The paper (Oosthuizen et al., Int J Mol Sci 2024;25:7055, PMC11240931) describes four conditions with three biological replicates each: ACE+/+ THP-1 macrophages, empty-vector (WT) THP-1 macrophages, and each of these treated with 50 µM Lis-Trp. No source maps run numbers 1-12 to these conditions. Every row's factor values (genotype and treatment) would have to be guessed, so the accession is blocked rather than annotated with invented sample identities.

## Sources checked

1. **Paper Methods and Results** (full text, `annotations/evidence/PXD052292/manuscript.txt`). The design is described, but there is no run or sample table.
2. **PRIDE record and files.** The sample and data protocols give no run map. The deposited `report.pg_matrix.tsv` (DIA-NN) lists its columns only as file paths, `\\researchdata\...\20230908_TAG_Delia_1.wiff` … `_15.wiff`. That is 15 runs, three more than are deposited, again with no condition labels.
3. **Europe PMC supplementary** (`ijms-25-07055-s001.zip`). It holds only Figures S1-S4 (workflow, PCA scores plot, t-test and comparison figures). The PCA plot colours points by group but does not label runs.
4. **Data availability.** Only PXD052292 is cited, with no external repository.

## Evidence needed

A run-to-condition table for `Delia_1..12` (and an explanation of the extra runs `_13..15` in the DIA-NN matrix), for example from the submitters (Blackburn/Sturrock labs, University of Cape Town).
