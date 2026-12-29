# BLOCKED: IPX0006470000 (PXD042487) — file tokens and design undefined

No SDRF is provided. The 24 runs use several undefined name families and the deposit has no sample sheet or protocol.

## What the deposit contains

- 24 raw files: `wt1..4`, `wt_chu1..4`, `3078_1..4`, `shuangqiao3077_chu1..4`, `shuangqiao3078_chu1..4`, `qiaochu3078_chu1..4` (DIA on an Orbitrap Fusion Lumos, DIA-NN against P. aeruginosa PA14).
- Description: CprRS two-component system, LL-37 sensing, cprS/cprR mutants.
- Sample-processing protocol field is empty; data-processing gives only LC-MS/DIA-NN settings, no groups, no enzyme, no sample table.

## Why no SDRF

The file families (`wt`, `wt_chu`, `3078`, `shuangqiao3077/3078`, `qiaochu3078`) are not defined: it is unclear which are wild type, cprS/cprR mutants, LL-37-treated or untreated, or which number is a strain/replicate. Without a mapping the factor cannot be built, and the required enzyme is also unstated.

## Unblock

A sample sheet giving strain/genotype and LL-37 treatment per file, the replicate structure, and the digestion enzyme.
