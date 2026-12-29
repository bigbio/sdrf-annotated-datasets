# BLOCKED: IPX0011807000 — raw files bundled in per-comparison archives

No SDRF is provided. The deposit delivers each comparison as a single archive rather than per-run files.

## What the deposit contains

- Archives `EV vs NIB1 raw.zip`, `EV vs NIB1 search.zip`, `EV vs NVR1 raw.zip`, `EV vs NVR1 search.zip` on a timsTOF Pro.
- Protocol: *Nicotiana benthamiana*, YFP-tagged NVR1/NIB1 vs EV, GFP-bead enrichment, TCEP/CAA reduction-alkylation, overnight trypsin digestion, DIA.
- The number and identity of raw runs inside each archive are not exposed.

## Why no SDRF

`comment[data file]` must name each acquired run; the archive-only delivery hides how many runs exist and which sample each belongs to, so rows cannot be mapped to files.

## Unblock

A per-run raw file list with the sample (EV, NVR1, NIB1) and replicate of each.
