# BLOCKED: IPX0008608000 (PXD051752) — no protocol and no enzyme

No SDRF is provided. The 99 runs have readable group tokens but the protocol fields are empty.

## What the deposit contains

- 99 raw files across three subprojects: proteome WT/H-NS S78A/D/S84A/D (45), secretome WT/S78 mutant (27), proteome WT/H-NS T106A/T106E (27).
- Group tokens are in the file names (`WT-A/B/C`, `T106A`, `T106E`, etc.).
- sampleProcessingProtocol and dataProcessingProtocol are empty; no enzyme, modifications or acquisition settings.

## Why no SDRF

`comment[cleavage agent details]` is required and cannot be `not available`; no source states the protease or search settings. The design is readable but the file cannot validate without the digestion protocol.

## Unblock

The proteomics protocol (enzyme, modifications, tolerances, DDA/DIA) for the three subprojects.
