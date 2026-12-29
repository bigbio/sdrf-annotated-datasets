# PXD042834: not ready for datasets/

Sample identity is not resolved. No source says which run is which sample.

## What the deposit contains

- 12 diaPASEF runs (`..._S1_...` to `..._S12_...`, timsTOF Pro) and the DIA-NN 1.8.1 output.
- Design in the record: Arabidopsis thaliana Col-0 and atg2-1, each with solvent (control) or NAA for 30 minutes.

## What is unknown, and why

- **Genotype and treatment per run.** The run names have only the numbers S1 to S12. The sample tables in the raw files have the same text for all 12 runs ("GPP arabidopsis seedling extract sample").
- These sources do not give the map either: the record, the DIA-NN log, statistics and report, and the paper with its supplementary files (EMBO Rep 2024, doi:10.1038/s44319-024-00142-5).
- **Replicates.** No source gives replicate numbers per run, so both replicate columns are left out.

## What the data suggest (not in the SDRF)

- NBR1 is about 2.4 log2 units higher in S7 to S12 than in S1 to S6. NBR1 accumulates when autophagy is blocked, so S7 to S12 are probably atg2-1. No source confirms this.
- The treatment cannot be recovered. We tested every split of the six runs per group into 3 + 3. No split gives the published numbers of changed proteins.

## Source conflicts

- **Method.** The record gives S-Trap, Evosep and timsTOF Pro. The paper gives a FASP protocol and an Exploris 480. The draft follows the record and the raw files.
- **Variable modifications.** The record names oxidation (M) and protein N-terminal acetylation. The DIA-NN log shows only the fixed carbamidomethylation (C). The draft has oxidation (M) as variable, as in the record.
- **Mass tolerances.** DIA-NN set them itself, so they are `not available`.

## What would unblock it

A list from the authors with the genotype, the treatment and the replicate of S1 to S12.
