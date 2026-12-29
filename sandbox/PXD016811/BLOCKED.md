# PXD016811

BLOCKED: the TMT 6-plex channel-to-sample map is not stated in any source that could be read. The label-free arm is six deposited `.mgf` peak lists, which cannot go to `datasets/`.

- Dataset: https://www.ebi.ac.uk/pride/archive/projects/PXD016811
- Publication: Engel et al., Front Microbiol 2019;10:3121. PMID 32117084, doi:10.3389/fmicb.2019.03121
- Nordic batch: `nordic5_20261226_1231`

## Why this is in sandbox

| SDRF | rows | files | status |
|---|---|---|---|
| `PXD016811-tmt.sdrf.tsv` | 12 | 2 RAW | blocked draft; `characteristics[genotype]` is `not available` |
| `PXD016811-labelfree.sdrf.tsv` | 6 | 6 MGF | independent review PASS on this digest; peak lists only |

`datasets/PXD016811/PXD016811.sdrf.tsv` already annotates the two TMT RAW files. That published map assigns TMT126/127 to M145, 128/129 to delta scr5239 and 130/131 to plus scr5239. No paper, supplement, RAW header or deposited table states that assignment. The sandbox TMT draft keeps genotype `not available` rather than inventing the map.

The six MGF files are named WT1, WT2, delta1, delta2, plus1 and plus2. Their RAW files were not deposited. Data files in `datasets/` must be vendor RAW.

This folder previously held only a blocked note. The published `datasets/` annotation is left unchanged.

## What would unblock it

1. The TMT6 channel layout from the submitters, or a Proteome Discoverer file with named channels.
2. Vendor RAW files for the 2013 label-free runs, if they exist.
