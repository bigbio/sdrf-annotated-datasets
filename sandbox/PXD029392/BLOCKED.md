# PXD029392: not ready for datasets/

The text below is the annotating agent's report.

# PXD029392 - BLOCKED

No SDRF was built. 42 raw files, two MaxQuant searches (Flemr et al., RNA 2023, PMC10351895).

## What is established
- F1_190930 set (12 runs): the file names give the bait genotype (Nrde2WT, Nrde2d100, Nrde2d200, Nrde2D174R; three each). The searched untagged-control runs F1 ctrl S01-S03 are named in 1841_mqpar.xml but are not in the deposit.
- L2_200828 set (30 runs): 15 samples S01-S15, each injected twice. The raw headers of the S04 pair give the same vial position (B4) and method loads of 6 and 22 ul (the longer-load files are labelled 18uL), so the pairs read as technical replicates.

## What blocks
- The L2 file names, the MaxQuant parameter file, proteinGroups.txt column names and the S04 raw headers identify the samples only as S01-S15. The record and the article text give no table linking S numbers to bait or genotype. The supplementary tables listed in the article XML are CRISPR targets, Y2H hits, oligos and primers by their use in the text (S1-S4; files not opened).
- Europe PMC supplementaryFiles failed (server errors), so the supplement, including the legends document, was not read.

## Hint for the submitters (inference from protein intensities, not used as a mapping)
S01-S03 show no NRDE2 or CCDC174 (consistent with untagged control); S13-S15 are CCDC174-dominated; S04-S12 are NRDE2 pull-downs in three triplets that look consistent with WT, Delta200, D174R in that order.

To unblock: an S01-S15 to bait/genotype table from the authors.
