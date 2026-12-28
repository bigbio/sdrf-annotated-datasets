# PXD011167: BLOCKED

Reason: no public source gives the sample (genotype, H89 dose) in 4 of the 30 TMT channels: replicate 1 TMT130N, replicate 2 TMT130C and TMT131, replicate 3 TMT127N (the authors excluded them for low reporter intensity).

Unblock: the submitter provides the channel-to-sample table (at least for those 4 channels). Alternatively, a maintainer may decide to accept the partial SDRFs, which mark those 4 channels "not available".

## What is established

The other 26 channels are recovered from the deposit and the paper: the published per-site H89 betas (Supplementary dataset S2) are reproduced from txt/Phospho (STY)Sites.txt to within 1e-6 for both genotypes.

| set | 126 | 127N | 127C | 128N | 128C | 129N | 129C | 130N | 130C | 131 |
|---|---|---|---|---|---|---|---|---|---|---|
| R1 (TMT_) | I 0 | I 0 | N 0 | N 0 | N 0 | I 0.1 | I 10 | ? | N 10 | N 0.1 |
| R2 (TMT2_) | I 0 | I 0 | N 0 | N 0 | N 0 | I 1 | I 10 | N 1 | ? | ? |
| R3 (TMT3_) | I 0 | ? | N 0 | N 0 | N 1 | I 0.1 | I 1 | N 1 | N 10 | N 0.1 |

I = PKA-intact, N = PKA-null, numbers are H89 in uM (0 = DMSO control).

## Partial files

PXD011167-total.sdrf.tsv and PXD011167-phospho.sdrf.tsv (360 rows each) pass parse_sdrf; their evidence manifests are alongside. No provenance record and no review.

## Public sources checked

- PRIDE record and file list of PXD011167
- Limbutara et al. 2019, Sci Rep, PMC6391403, full text and supplementary files (PMC open-access copy)
- deposited txt.zip: parameters.txt, summary.txt, proteinGroups.txt, Phospho (STY)Sites.txt
- https://esbl.nhlbi.nih.gov/H89/ (interactive site; no channel table on its pages)
