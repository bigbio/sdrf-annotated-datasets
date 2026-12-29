# PXD028324 - BLOCKED (no-sample-map)

**Study:** Flag-PRMT1 affinity purification from 293T cells against a zsGreen vector control, three
experiments, SDS-PAGE and gel slices (Nat Commun 2021, PMID 34728620, PMC8564520).

## What the deposit contains
- 112 raw files: `AMG5307A1`-`A56` and `AMG5308A1`-`A56`. The names give the plate well only.
- Two MaxQuant `proteinGroups` tables with columns `Lane A`-`D` (AMG5307) and `Lane E`-`H` (AMG5308).

## Why no SDRF is proposed
- No source says which lane is vector or Flag-PRMT1, or which experiment it is. The paper, all supplementary
  files, the gel images, the search tables and the raw headers that were read were checked.
- The paper has six samples; the deposit has eight lanes. Lanes G and H are not described.
- The paper says 10 slices per lane; the deposit has 56 runs for four lanes, so 14.

## Candidate map, for the submitter to confirm
From the similarity of protein profiles with Supplementary Data 1 (bait left out). It is a reconstruction from
protein abundances, so it is not used.

| lane | runs (inferred from the plate layout) | best match | correlation |
|---|---|---|---|
| A | AMG5307 A1-A14 | Flag-PRMT1 Exp 1 | 0.91 |
| B | AMG5307 A15-A28 | Vector Exp 1 | 0.87 |
| C | AMG5307 A29-A42 | Flag-PRMT1 Exp 2 | 0.84 |
| D | AMG5307 A43-A56 | Vector Exp 2 | 0.84 |
| E | AMG5308 A1-A14 | Flag-PRMT1 Exp 3 | 0.86 |
| F | AMG5308 A15-A28 | Vector Exp 3 | 0.88 |
| G | AMG5308 A29-A42 | none (best 0.51) | |
| H | AMG5308 A43-A56 | none (best 0.44) | |

## What would unblock it
The sample, experiment number and runs of lanes A-H, from the submitters.

Counter-evidence to the candidate lane map: the published gel pair (uncropped Supplementary Fig. 1a) runs vector first, then Flag-PRMT1, while the candidate map has Flag-PRMT1 first.
