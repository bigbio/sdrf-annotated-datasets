# BLOCKED: IPX0010460000 — no sample or data processing protocol

No SDRF is provided. Two runs are present but both protocol fields are empty.

## What the deposit contains

- 2 raw files `23NP19770001.raw` and `23NP19770002.raw` on an Orbitrap Exploris 480.
- Human HCT116 cells, AKR1B10 inhibition and c-Myc/PP2A study.
- sampleProcessingProtocol and dataProcessingProtocol are empty; no enzyme, modifications or search settings.

## Why no SDRF

`comment[cleavage agent details]` is required and cannot be `not available`; the digestion and search protocol are absent, and the two runs have no stated condition mapping.

## Unblock

The sample preparation/search protocol and the file-to-condition mapping.
