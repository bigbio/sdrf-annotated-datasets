# BLOCKED: IPX0008000000 — no sample or data processing protocol

No SDRF is provided. Twenty-four runs are present but both protocol fields are empty.

## What the deposit contains

- 24 raw files with `C1-F`, `C1-M`, `C2-F`, `C2-M`, `C3-F`, … tokens on an Orbitrap Fusion.
- Mouse placenta, intrauterine hyperglycaemia study.
- sampleProcessingProtocol and dataProcessingProtocol are empty; no enzyme, modifications or search settings.

## Why no SDRF

`comment[cleavage agent details]` is required and cannot be `not available`; the digestion and search protocol are absent. The `F`/`M` tokens are also not defined.

## Unblock

The sample preparation/search protocol and the definition of the sample tokens.
