# PXD062245 / IPX0011486000 - TMTpro subproject BLOCKED (label-free annotated separately)

**Project:** Investigating off-target effects of Pro-BA using label-free and TMTpro quantitative proteomics (H3122 cells, DMSO vs 500 nM Pro-BA 12 h).
**Subprojects:** IPX0011486001 label-free (8 runs, annotated in `datasets/`) and IPX0011486002 TMTpro (6 fractions, blocked here).

## What the TMTpro subproject contains
- Six RAW fractions `C005_20250314_ALK_TMTpro_F1.raw` ... `_F6.raw` and one `ALK_TMTpro.xlsx` result table.
- Subproject summary: TMTpro labelling, off-line fractionation, 2 h gradient per fraction, 4 replicates; ALK not detected.

## Why no SDRF is proposed
The deposit gives no TMTpro plex size and no channel-to-sample table: it does not state which channels hold DMSO versus Pro-BA replicates, nor how the 6 fractions map to the plex. The summary says "4 replicates" but the 16-plex channel arrangement is not deposited.

An SDRF would need one row per channel per fraction with `comment[label]` and the treatment assignment; both are absent.

## What would unblock it
The TMTpro design (plex size, channel -> DMSO/Pro-BA replicate 1-4) and confirmation that F1-F6 are fractions of that plex.
