# BLOCKED: IPX0006034000 — TMT channel map missing and search database inconsistent

No SDRF is provided. Six fractions of a TMT experiment are deposited without a channel map.

## What the deposit contains

- 6 raw files `BE124TQ_Fr1.raw` … `Fr6.raw` on a Q Exactive HF.
- Protocol: mouse HNF1A knock-in liver, trypsin digestion, TMT labelling, pooling and high-pH fractionation; MaxQuant search.
- No TMT plex and no channel-to-sample table; the data protocol searches a **human** SwissProt database for mouse samples.

## Why no SDRF

TMT rows are per channel; the six files are fractions, not samples, and the channel assignment plus the biological sample design are not deposited. The human database also conflicts with the mouse organism.

## Unblock

The TMT channel-to-sample table, the sample/group design, and the correct search database.
