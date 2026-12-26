# PXD052837: SDRF built, held for a maintainer decision

The SDRF, evidence manifest and provenance record are in this folder. `parse_sdrf validate-sdrf` passed.
It has not had an independent review.

## Blocker
`sdrf-tools rules` rejects the `label free sample` label because the PRIDE record registers iTRAQ.

## Why the SDRF says label free
- MS2 starts at a fixed first mass of 120 m/z, so iTRAQ 114-117 reporter ions could not have been recorded.
- The deposited `proteinGroups.txt` has per-run LFQ intensities and no reporter columns.
- The paper states no labelling.

## Other conflict
The methods embedded in all 10 raw files are Top30 data-dependent MS2, while the paper and PRIDE say DIA.
The SDRF says DDA.

## Also open
- `organism part` is `liver` (origin of the Huh-7 line); the samples are subcutaneous xenograft tumours.
- Lys-C and the preparation reagents rest on the PRIDE protocol text alone.
- Mass tolerances are omitted.

## What would unblock it
A maintainer accepting `label free sample` against the PRIDE quantification field (or a corrected PRIDE record),
followed by an independent review and a move to `datasets/PXD052837/`.
