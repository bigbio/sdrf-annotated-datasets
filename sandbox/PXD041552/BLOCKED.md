# PXD041552: held in sandbox, the HepG2 miniTurbo file-to-bait map is missing

## What is here

- `PXD041552.sdrf.tsv`: the mouse liver palmitoyl-proteomics part (TMT, 6 raw files, 36 rows).
- `PXD041552-miniTurbo.sdrf.tsv`: the 15 HepG2 miniTurbo timsTOF runs (`*.d.zip`), bait `not available`.

Each has its evidence manifest and provenance record.

## Why it is not in `datasets/`

- No public source links the sample numbers 01 to 15 in the miniTurbo file names to the bait groups, so those runs
  cannot support a group comparison. No assignment was guessed.
- `sdrf-tools rules` reports a label blocker on the miniTurbo file: the PRIDE record registers TMT for the accession,
  while the methods describe these runs as label-free.
- `parse_sdrf convert-openms` fails on the miniTurbo file: no source states its precursor mass tolerance.
- Without the miniTurbo runs the dataset would be covered only in part.

## Review status

The first independent review of the liver file failed (strain missing for one mouse line; HepG2 runs without rows).
Both were addressed afterwards; the repaired files have **not** had a new independent review.

## What would unblock it

A sample sheet from the authors or the core facility giving the bait of each of the runs 01 to 15.

## Maintainer option

The liver file could be moved to `datasets/` on its own after a new independent review, if partial coverage of the
accession is acceptable.
