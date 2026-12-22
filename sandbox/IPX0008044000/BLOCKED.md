# BLOCKED: IPX0008044000 — no sample or data processing protocol and no TMT map

No SDRF is provided. TMT6 runs are present but both protocol fields are empty.

## What the deposit contains

- 5 raw files `BPI_20833_human_6plex_TMT_1.raw` … `_5.raw` on a Q Exactive.
- Human lysine acetylome, 6-plex TMT named in the file names only.
- sampleProcessingProtocol and dataProcessingProtocol are empty; no enzyme, channel map or search settings.

## Why no SDRF

The enzyme is absent, and the six TMT channels are not assigned to samples or groups. Neither can be inferred from the five serial file names.

## Unblock

The sample preparation/search protocol and the TMT channel-to-sample table.
