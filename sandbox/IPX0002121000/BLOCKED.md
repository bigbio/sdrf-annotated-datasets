# BLOCKED: IPX0002121000 — TMT channel map missing

No SDRF is provided. The succinylome TMT experiment is named but the channel assignment is not deposited.

## What the deposit contains

- 6 raw files `1.raw`, `2.raw`, `2_1.raw`, `2_2.raw`, `2_3.raw`, `3.raw` on a Q Exactive Plus, plus `mqpar.xml`.
- Protocol: human gastric cancer lysine succinylation; 'TMT labeling, HPLC fractionation, affinity enrichment' and MaxQuant/Andromeda with trypsin/P.
- No TMT plex and no channel-to-sample table.

## Why no SDRF

TMT rows are per channel; the deposit gives neither the plex nor which sample occupies which channel, and the serial file names carry no group identity.

## Unblock

The TMT plex and channel-to-sample table for the runs, with the group design.
