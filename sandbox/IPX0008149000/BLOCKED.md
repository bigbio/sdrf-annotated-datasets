# BLOCKED: IPX0008149000 — no sample or data processing protocol

No SDRF is provided. Six runs are present but both protocol fields are empty.

## What the deposit contains

- 6 raw files: `Ctrl_1/2/3.raw` and `H2O2_1/2/3.raw` on a Q Exactive HF-X.
- *Drosophila melanogaster* tracheal cells, control vs H2O2, three replicates per group.
- sampleProcessingProtocol and dataProcessingProtocol are empty; there is no enzyme, modification, acquisition or search information.

## Why no SDRF

`comment[cleavage agent details]` is required and cannot be `not available`; no source names the protease or any search parameter. The group labels alone are not enough for a valid SDRF.

## Unblock

The sample preparation and search protocol (enzyme, modifications, tolerances, acquisition mode).
