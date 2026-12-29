# BLOCKED: IPX0008130000 — no sample or data processing protocol

No SDRF is provided. TurboID runs are present but both protocol fields are empty.

## What the deposit contains

- 9 raw files: three Turbo controls, three PARP1-Turbo DMSO runs and three PARP1-Turbo biotin runs on a Q Exactive HF.
- Human cells, PARP1 proximity labelling by TurboID.
- sampleProcessingProtocol and dataProcessingProtocol are empty; no enzyme, modifications, acquisition or search information.

## Why no SDRF

`comment[cleavage agent details]` is required and cannot be `not available`; neither protocol field names the protease or the search settings.

## Unblock

The TurboID sample preparation and LC-MS/MS search protocol.
