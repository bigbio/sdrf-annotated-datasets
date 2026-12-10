# BLOCKED: IPX0003638000 — TMT channel map and protocol missing

No SDRF is provided. The TMT comparison is named but neither the plex nor the channel assignment is deposited.

## What the deposit contains

- 11 raw files `1.raw` … `11.raw` on a Q Exactive.
- Protocol: rabbit stellate ganglia after myocardial infarction vs control, analysed by TMT quantitative proteomics; data processed in Proteome Discoverer 2.2.
- No TMT plex, no channel-to-sample table, no enzyme or modification settings.

## Why no SDRF

TMT rows require a channel map, and the serial file names carry no group identity. The enzyme is also absent, so the required cleavage-agent column cannot be filled from evidence.

## Unblock

The TMT plex and channel-to-sample table, plus the digestion and search protocol.
