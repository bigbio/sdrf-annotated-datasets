# PXD011300 / IPX0001321000 - BLOCKED

**Project:** Differential proteomic analysis of the larval and adult stages of *Taenia pisiformis* with iTRAQ quantitative proteomics.
**Subproject IPX0001321001:** "Dataset" (*Taenia pisiformis*, whole body BTO:0001489, Q Exactive, iTRAQ).

## What the deposit contains
- Ten RAW fractions `SS1802ITRAQ-F-1.raw` ... `_F-10.raw` (note F-6 is deposited out of order; all ten fractions are present).
- `peptides.txt` and `proteinGroup.txt` search tables.
- Subproject summary: iTRAQ comparison of larval versus adult stages, 1665 differential proteins.

## Why no SDRF is proposed
The ten files are fractions of an iTRAQ experiment, not samples. The deposit gives **no iTRAQ plex size, no channel-to-sample table and no biological-replicate structure** for the larval/adult comparison; the search tables do not define which reporter channel is larva and which is adult (or how replicates are arranged).

An SDRF would need one row per channel per fraction with `comment[label]` (iTRAQ114-121 or the actual plex) and the developmental-stage assignment; both are absent.

## What would unblock it
The iTRAQ design: plex size, channel -> life stage and replicate assignment, and confirmation that F-1..F-10 are fractions of that plex.
