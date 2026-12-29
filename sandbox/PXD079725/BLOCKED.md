# PXD079725 — BLOCKED

- PRIDE: https://www.ebi.ac.uk/pride/archive/projects/PXD079725

## Status

**BLOCKED — no SDRF generated.** The condition of each mouse sample (S01-S10) is not public.

## Dataset

Mouse liver diaPASEF study of the E3 ligase FBXO21: whole-proteome (`total`) and K-GG enriched (`glygly`) runs for
samples S01-S10, 20 Bruker `.d` folders deposited as `.d.7z`, one DIA-NN 2.3.2 search archive.

## What was checked

- PRIDE record and protocols: the study mentions knockout, overexpression, obesity and fasting-feeding
  experiments, but does not say which of these the proteomics samples come from. No publication is linked and a web
  search found no article or preprint.
- `analysis_DIANN_20_samples.7z`: report matrices (xlsx headers), `report.stats`, `report.log.txt` and the
  manifest name runs only as `S-01` ... `S-10`; no group or condition labels.
- One deposited `.d.7z` listed (not extracted): it holds `SampleInfo.xml` and `analysis.tdf`; these were not read.

Group membership was not inferred from the sample numbers or from protein abundances.

## Notes for the annotation

- `report.log.txt` shows the search used 30 ppm for MS1 and MS2 and a scan window of 30; the PRIDE text says
  20 ppm and 10. Trypsin (`--cut K*,R*`), 1 missed cleavage, carbamidomethyl (C) fixed, GG (K, UniMod:121)
  variable, N-terminal Met excision.

## What would unblock it

A sample sheet or the publication table giving genotype (and diet or feeding state) for samples S01-S10.
