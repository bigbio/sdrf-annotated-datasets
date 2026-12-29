# PXD016803

BLOCKED: `datasets/PXD016803/` already holds a published 276-row SDRF covering all 46 RAW runs. These sandbox files are the Nordic drafts. They are not a replacement for the published file.

- Dataset: https://www.ebi.ac.uk/pride/archive/projects/PXD016803
- Publication: Emmerich et al., Front Pharmacol 2020;11:196. PMID 32231562, doi:10.3389/fphar.2020.00196
- Nordic batch: `nordic5_20261226_1231`

## Why this is in sandbox

| SDRF | rows | files | status |
|---|---|---|---|
| `PXD016803.sdrf.tsv` | 132 | 22 RAW (`P1_*`, `P2_*`) | independent review PASS on this digest |
| `PXD016803-sets34.sdrf.tsv` | 144 | 24 RAW (`P3_*`, `P4_*`) | blocked draft; not reviewed |

The two siblings cover all 46 deposited RAW files once. The published `datasets/PXD016803/PXD016803.sdrf.tsv` already annotates those 46 files in one table. Promoting the 132-row file would drop the 24 P3/P4 runs.

TMT sets 3 and 4 are not described in the paper, supplements, or PRIDE record. Table 1 maps two plexes only (soluble and microsomal). CELF1 reporter 127/126 is 1.95 in pool 3 and 0.81 in pool 4, unlike the knockdown seen in sets 1 and 2 (0.47 / 0.22). The sets-3/4 draft therefore leaves treatment and cellular component `not available` and writes no factor columns.

## What would allow promotion to `datasets/`

Do not replace the published file unless a maintainer asks for an update. Sets 3 and 4 need the submitters to state the channel-to-sample map and the subcellular fraction of each set.
