# BLOCKED: IPX0010644000 (PXD059207) — recompiled multi-source dataset, per-run search settings vary

No SDRF is provided. The subproject is a re-analysis of public CPTAC/PRIDE datasets with one representative raw per cancer type and no sample sheet.

## What the deposit contains

- 12 raw files named only by TCGA cancer type: `BRCA.raw`, `COAD.raw`, `GBM.raw`, `HNSC.raw`, `KIRC.raw`, `LIHC.raw`, `LUSC.raw`, `OV.raw`, `PAAD.raw`, `STAD.raw`, `UCEC.raw`, `LUAD.raw`.
- Description: proteomic data from 2,404 samples and transcriptomic data from 7,xxx samples compiled across CPTAC/PRIDE and "recomputed through a standard pipeline".
- Protocol: MaxQuant 2.0.2.0; enzyme "Trypsin/P or Trypsin/P + LysC ... according to corresponding publication"; 7 ppm precursor / 20 ppm fragment; carbamidomethyl fixed; N-terminal acetylation, deamidation (NQ), methionine oxidation variable.

## Why no SDRF

The twelve files are re-derived representatives of many source studies, not twelve samples of one design. The record does not say what each file is (pooled cohort? one selected run? which CPTAC cohort), gives no replicate structure, and states that the protease differs per source publication (`Trypsin/P` vs `Trypsin/P + LysC`), which cannot be resolved per file. A factor over cancer types would describe file labels without a real sample design, and the enzyme column cannot be filled honestly for all rows.

## Unblock

A per-file table giving the source study/cohort, what the file represents (pooled vs single run), the protease used, and the sample design; or the original per-sample data rather than the recompiled representatives.
