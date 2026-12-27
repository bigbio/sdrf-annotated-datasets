# PXD049421 - BLOCKED (two failed review rounds)

ApoE-knockout mouse liver on high-fat diet, control / trehalose / agmatine (7 + 7 + 7), SWATH on a TripleTOF 6600+.
The SDRF, evidence manifest and provenance record are in this folder. No review has passed the current file.

## Review history
1. FAIL: sex of the agmatine animals was `not available` although the same group's agmatine study (PMC8509476) reports females.
   The producer rejected this (see below), listed the extra sources and added `characteristics[dose]` for trehalose.
2. FAIL: strain `C57BL/6J` was stated for the agmatine animals without a source tied to them (important);
   the group assignment was described as an inference although sources state it, and `comment[technical replicate]` was missing (minor).

## Fixed after the second review, not re-reviewed
- `characteristics[strain or breed]` is `not available` on the 7 agmatine rows.
- The manifest cites the condition assignment of both deposited `.sne` projects (all 21 runs; the 7 control runs are shared)
  and the MOESM2 legend (C - control, T - trehalose).
- `comment[technical replicate]` 1 added (one SWATH run per animal).

## For a maintainer to decide
- Agmatine animals: whether sex (female), strain (C57BL/6J), age and dose (20 mg/kg/day) may be taken from PMC8509476.
  It matches diet, duration and group size, but cites no accession, animal IDs or proteomics, and was run under
  ethics approval 67/2014 with its own 7 controls, while this deposit has one control set for both treatments
  (the trehalose study cites approval 73/2011). Confirmation from the submitter would settle it.
- The 12 spectral-library DDA runs (`Lib_01.wiff` - `Lib_12.wiff`, high-pH fractions of a pool of all groups) are not
  included: one SDRF cannot mix DDA and DIA runs. They would need a second SDRF.
- PRIDE lists the instrument as TripleTOF 6600; the run metadata and the paper say 6600+, which is used.

## What would unblock it
A passing independent review of the current file, then a move to `datasets/PXD049421/`.
