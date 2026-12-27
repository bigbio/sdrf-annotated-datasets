# PXD050859: blocked, TMTpro channel-to-sample map not public

TMTpro-SP3 proteomics of peritoneal dialysis effluent from a randomized cross-over trial of alanyl-glutamine
(AlaGln) supplemented PD fluid. Publication: https://doi.org/10.1016/j.ekir.2026.106342 (PMC13087715).

## Known

- 108 raw files: three TMTpro 16-plex runs (M888, M889, M890) of 36 high-pH fractions each, Q Exactive.
- 16 channels (126 to 134N) per run in the deposited quantification method.
- The study definition stored in the three deposited `.msf` files has one factor, `AlaGln`, with options
  `AlaGln`, `ctrl` and `ISTD`. In all three runs channel 126 is `ISTD` (internal standard).

## Missing

For the other 45 channels the stored factor value is an option id (`64a78239-...`) that matches none of the three
options, so neither treatment arm, nor patient, period or time point is recorded for any of them.

## Sources checked

- PRIDE project record and file list (no design file, no consensus `.pdResult`).
- `AnalysisDefinition` table of `Run1_P10622`, `Run2_P10623` and `Run3_P10624` `.msf`.
- Article full text and supplements `mmc1.xlsx` (protein comparison table), `mmc2.xlsx` (upstream regulators),
  `mmc3.pdf` (supplementary methods) and `mmc4.pdf`: no sample or channel table.
- A Europe PMC search for the accession and the trial's effluent proteomics found no other paper with the table.

## What would unblock it

A table from the submitters (Kratochwill lab) giving, for each run and TMTpro channel, the patient, treatment
(AlaGln or control), period and PET time point; or the consensus `.pdResult` / study file with factors assigned.
