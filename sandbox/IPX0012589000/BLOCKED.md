# BLOCKED: IPX0012589000 — TMT channel map missing

No SDRF is provided. The negative-pressure experiment is described, but the TMT channel assignment is absent.

## What the deposit contains

- 10 raw files `0313TMTP5_1.raw` … `_10.raw` on an Orbitrap Fusion.
- Protocol: rat fibroblasts under negative pressure, trypsin digestion, TMT labelling, high-pH fractionation; MaxQuant reporter-ion quantification.
- No TMT plex and no channel-to-sample table.

## Why no SDRF

TMT rows are per channel; without the plex and channel assignment the biological samples cannot be mapped to rows.

## Unblock

The TMT plex and channel-to-sample table for the runs.
