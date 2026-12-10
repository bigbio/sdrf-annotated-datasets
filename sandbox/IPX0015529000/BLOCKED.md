# BLOCKED: IPX0015529000 — TMT channel map missing

No SDRF is provided. The CART vs control design is described, but the TMT channel assignment is absent.

## What the deposit contains

- 10 raw files `TEclipse_FAIMS_TMT_DBBMK330_F1.raw` … `F10.raw` on an Orbitrap Fusion Lumos.
- Protocol: bovine ovarian granulosa cells treated with 0 or 0.1 μmol/L CART55-102, three biological replicates per group; trypsin digestion and TMT labelling.
- No TMT plex and no channel-to-sample table.

## Why no SDRF

TMT rows are per channel; without the plex and channel assignment the six biological samples cannot be mapped to the ten runs/channels.

## Unblock

The TMT plex and channel-to-sample table for the runs.
