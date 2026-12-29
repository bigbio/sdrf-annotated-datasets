# PXD020548

BLOCKED (discovery sibling only): the 144 early-stage discovery DIA runs have no file-to-sample map.

- Dataset: https://www.ebi.ac.uk/pride/archive/projects/PXD020548
- Publication: Lehtiö et al., Nat Cancer 2021;2:1224-1242. PMID 34870237, doi:10.1038/s43018-021-00259-9
- Nordic batches: `nordic5_20261226_1231`, `nordic5_20261229_0957`

| SDRF | rows | files | status |
|---|---|---|---|
| `PXD020548-latestage.sdrf.tsv` | 84 | 84 DIA RAW | published in `datasets/PXD020548/` (#12659) |
| `PXD020548-library.sdrf.tsv` | 80 | 80 DDA RAW | published in `datasets/PXD020548/` (#12659) |
| `PXD020548-discovery.sdrf.tsv` | 144 | 144 DIA RAW | blocked draft: plate wells have no LU sample IDs |

## PRIDE TMT flag (resolved)

PRIDE lists `quantificationMethods` TMT and `identifiedPTMStrings` TMT6plex-126. The paper's Data availability puts the TMT DDA discovery data in PXD020191; PXD020548 holds the DIA discovery and late-stage cohorts. All 308 RAW files are named DIA or `LC-LIBRARY`.

Each evidence manifest records this on its `comment[label]` claim as a resolved conflict: rule `search`, PRIDE "TMT" rejected, and the paper and data-processing protocol (both label-free) chosen. The SDRFs keep `label free sample`. `sdrf-tools rules --record` and `reconcile` still report the PRIDE flag. Without `--record`, `rules` exits 0.

## Discovery

The file names carry only plate wells, and Supplementary Table 2 is keyed by LU ID. A reconstruction from the two result tables gives a reciprocal 1:1 match for all 141 LU IDs and leaves 3 runs unmatched. The cross-checks do not confirm it: 8 files mapped to female patients have male-level EIF1AY. The candidate map is kept with the NordicSDRF annotation, not in this sandbox entry; see `PXD020548-discovery.evidence.json` (`blockers`).

Unblock: an authors' well-to-LU map, or the authors' confirmation of the candidate map, including what P1_B01, P1_D08 and P2_C12 are.
