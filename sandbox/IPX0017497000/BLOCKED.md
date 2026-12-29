# BLOCKED: IPX0017497000 — no sample or data processing protocol

No SDRF is provided. The C1QBP comparison is readable from file names, but both protocol fields are empty.

## What the deposit contains

- 5 raw files `…-P1-IgG`, `…-P1-KO-sti`, `…-P1-KO-unsti`, `…-P1-WT-sti`, `…-P1-WT-unsti` on an Orbitrap Exploris 240.
- Mouse C1QBP wild-type vs knockout, with and without stimulation, plus an IgG control.
- sampleProcessingProtocol and dataProcessingProtocol are empty; no enzyme, modifications or search settings.

## Why no SDRF

`comment[cleavage agent details]` is required and cannot be `not available`; the IP/digestion protocol and search parameters are not deposited. The `sti`/`unsti` tokens are also not defined.

## Unblock

The immunoprecipitation, digestion and search protocol, and the meaning of the stimulation tokens.
