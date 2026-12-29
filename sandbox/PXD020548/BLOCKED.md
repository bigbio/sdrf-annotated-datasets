# PXD020548

BLOCKED: `sdrf-tools rules` treats the project-level PRIDE TMT flag as a contradiction of these label-free DIA/DDA siblings. The early-stage discovery arm also has no file-to-sample map.

- Dataset: https://www.ebi.ac.uk/pride/archive/projects/PXD020548
- Publication: Lehtiö et al., Nat Cancer 2021;2:1224-1242. PMID 34870237, doi:10.1038/s43018-021-00259-9
- Nordic batch: `nordic5_20261226_1231`

## Why this is in sandbox

| SDRF | rows | files | status |
|---|---|---|---|
| `PXD020548-latestage.sdrf.tsv` | 84 | 84 DIA RAW | repaired for organism part and ms-proteomics v2.0.0; rules exit 1 |
| `PXD020548-library.sdrf.tsv` | 80 | 80 DDA RAW | repaired for ms-proteomics v2.0.0; rules exit 1 |
| `PXD020548-discovery.sdrf.tsv` | 144 | 144 DIA RAW | blocked draft; plate wells have no LU sample IDs |

The three siblings cover all 308 deposited RAW files once. Every row is `label free sample`. File names are DIA or `LC-LIBRARY`; none is named TMT.

PRIDE `quantificationMethods` is TMT and `identifiedPTMStrings` includes TMT6plex-126. The paper Data availability assigns TMT DDA discovery to PXD020191, DIA discovery and late-stage to PXD020548, and DIA validation to PXD025560. Encoding these runs as TMT would make the checker pass and would misstate the deposit.

Latestage and library were independently reviewed on the pre-repair digests. The repaired hashes have not been re-reviewed. Discovery was never reviewed: file names carry only plate wells, Table 2 is keyed by LU IDs, and 144 files do not match 141 tumors.

## What would allow promotion to `datasets/`

A curation-rules path that evaluates labelling per SDRF / per file, or maintainer acceptance of the label-free siblings with the paper and file-name evidence above. Discovery also needs an authors' well-to-LU map, including the three extra runs.
