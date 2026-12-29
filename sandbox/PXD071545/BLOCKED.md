# PXD071545: blocked, two failed review rounds

A draft SDRF (60 rows, one per deposited raw file) is here with its evidence manifest and provenance record.
`parse_sdrf`, `sdrf-tools rules` and the repository review gate pass. It is not approved.

## Review rounds
1. FAIL: `individual` was `not available` for `13.raw` and `25.raw` although supplement mmc4 identifies both.
   Repaired (patients `experiment2_5s` and `experiment2_6s`).
2. FAIL: no wrong SDRF value was found. The manifest marks the `25.raw` disagreement between the submitter's
   `Metadata.csv` (patient 5s) and supplement mmc4 (6s) as `resolved`, although the source order does not settle it.

## What would unblock it
A short manifest fix, keeping all SDRF values, then a new independent review:
- set the status of claim `c10` to `unresolved`;
- give the `25.raw` source name its own claim with an `unresolved` conflict (rule `design`);
- in both notes, state that the paper has 8 patients, 4 with a single SP3 run, and `Metadata.csv` has no 6s.

Minor points from the second review: no preservation column (FFPE, laser-capture microdissection); the
instrument conflict (`c23`) should also name the PRIDE record and supplement S3 as giving Eclipse; the last
`limitations` entry overstates the agreement of Experiment 1 counts with mmc4; eight `T`/`D` paired names are
each one of two acquired runs according to supplement mmc2; claim `c25` does not match the cell text.
