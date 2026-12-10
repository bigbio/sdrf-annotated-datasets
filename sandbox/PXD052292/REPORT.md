# PXD052292 annotation report

**Status: BLOCKED.** No SDRF was built. See `annotations/PXD052292.BLOCKED.md` for every source checked.

## Why

The deposit holds 12 SCIEX TripleTOF 6600 SWATH runs named `20230908_TAG_Delia_1.wiff` … `_12.wiff`. The paper (Oosthuizen et al., Int J Mol Sci 2024;25:7055, PMC11240931) describes four conditions with three biological replicates each: ACE+/+ THP-1 macrophages, empty-vector (WT) THP-1 macrophages, and each of these treated with 50 µM Lis-Trp. No source maps run numbers 1-12 to these conditions. Every row's factor values (genotype and treatment) would have to be guessed, so the accession is blocked rather than annotated with invented sample identities.

## What would unblock it

A run-to-condition table for `Delia_1..12` (and an explanation of the extra runs `_13..15` in the DIA-NN matrix), for example from the submitters (Blackburn/Sturrock labs, University of Cape Town).

Evidence copies: `annotations/evidence/PXD052292/`. Not committed.
