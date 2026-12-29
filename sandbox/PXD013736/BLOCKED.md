# PXD013736: in sandbox after two failed review rounds

AT-1 (SLC33A1) mouse liver proteome, DiLeu 4-plex (Dieterich et al., Nat Commun 2019,
doi:10.1038/s41467-019-11945-9). The SDRF here has 480 rows: 120 raw files x 4 channels,
48 samples. The verdicts and findings are recorded in `PXD013736.provenance.json`.

## Round 1: FAIL
- Blocker: 39 of the 120 raw files were missing (the paged PRIDE `/files` endpoint returns 100
  records; `/files/all` is complete).
- The evidence manifest wrongly said those files were not deposited, and that the mitochondrion
  sets had no Excel export.
- Minor: channel label terms, `MM=145.12801` on DiLeu, missed cleavages.

These were repaired (the label terms were rejected, see below) and re-reviewed in round 2.

## Round 2: FAIL
- `characteristics[strain or breed]` was missing although the Reporting Summary says C57BL/6.
- No factor value separated the two wild-type cohorts, so replicate numbers 1-4 appeared twice
  per genotype and fraction.
- Minor: generic label on all channels; supplementary PDFs not listed, age difference between
  Methods (5-7 months) and Reporting Summary (6 months) not recorded, direct genotype headers of
  the Excel exports not cited.

## Fixed after round 2, NOT re-reviewed
- Added strain `C57BL/6` and `factor value[mouse model cohort]`.
- Manifest: added the three supplementary PDFs, the age conflict (Methods range kept) and the
  `AT-1 KI/Wildtype` and `AT-1 TG++/Wildtype` headers.

## What remains
- `comment[label]` is `MS2 based isotope labeling` on every row; the channel is only in the custom
  `characteristics[isobaric channel]`. MS:1002779-MS:1002782 (DiLeu reagent 115-118) exist, but
  `parse_sdrf validate-sdrf` with live ontology lookup rejects them in this column.
  `parse_sdrf convert-openms` therefore fails.
- Channel roles of the sTg mitochondrion set rest on the ratio definition and the study design
  (its export labels every channel `Sample`).
- Replicate numbering within a DiLeu batch is a convention.

## What would unblock
An independent review of the current file that passes. A PRIDE ontology term for each DiLeu
channel (or a maintainer's decision that the generic label is acceptable) would resolve the label
limitation.
