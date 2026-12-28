# PXD051926 - BLOCKED

## Reason
Biological replicates cannot be established for eight of the 14 runs: ControlEDTA t=0 (3 runs), Control t=0 (3) and Copper t=0 (2).

- The paper (Methods 2.5) states triplicate suspensions only for Control and Cu 5 mg/L after 4 h. It never describes a ControlEDTA proteomics group.
- The statement that the whole process was repeated three or four times (Methods 2.2) concerns the inactivation and viability experiments and ties no run to a repeat.
- The deposited study design (msf) has one "Sample" (BiologicalReplicate) value per condition group, not one per culture.
- Run suffixes and separate autosampler vials do not show independent cultures.

## What would unblock it
A statement from the authors or a public source saying, for each t=0 and ControlEDTA file, which culture it came from (independent suspensions or repeated preparations or injections of one). Saying what ControlEDTA is (EDTA concentration) would also help.

## Partial files
The SDRF, evidence manifest and provenance record are otherwise corrected after external review.

- In the SDRF, `characteristics[biological replicate]` is `not available` in the eight t=0 rows. Read it as unknown: these rows must not be treated as biological or technical replicates. Their source names carry the run suffix only (`_run01`), and distinct names do not prove independent cultures.
- The 4 h rows carry replicates 1-3 (stated triplicates; order follows the run suffix).
- `validate-sdrf` fails on these files with one error, because the column does not accept `not available`. The files are not ready to submit.

## Second review

The second independent review failed the files and confirmed the block. The `characteristics[biological replicate]`
column is kept rather than omitted: omitting it would read each source name as a separate biological sample,
which is equally unsupported. The deposited study design says nothing about cultures, so read "one value per
condition group, not one per culture" above only as: it does not identify cultures.

One minor point is open: the evidence manifest cites the mzIdentML for modification settings, which holds only
modification hits; the msf supports the values.
