# BLOCKED: IPX0007773000 (PXD047978) — no file-to-dose mapping

No SDRF is provided. The dose design is stated, but no file carries a group token.

## What the deposit contains

- 12 raw files `21111503_ZQ_963.raw` … `21111503_ZQ_974_*.raw` (some with timestamp suffixes).
- Protocol: mice divided into control (C), low (1.25 mg/kg), medium (2.5) and high (5 mg/kg) AAI groups, n=6 per group; label-free renal proteomics.
- No sample sheet, and the names contain only lab numbers.

## Why no SDRF

The control/low/medium/high assignment of each numbered file is not deposited, and 12 files cannot encode the stated n=6 per group (24 samples), so the cohort itself is inconsistent. Guessing the dose group of each file would fabricate the design.

## Unblock

A per-file table giving dose group (C/L/M/H) and replicate, and clarification of the discrepancy between 12 deposited runs and n=6 per group.
