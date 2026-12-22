# BLOCKED: IPX0007684000 — no sample or data processing protocol

No SDRF is provided. Three runs are present but both protocol fields are empty.

## What the deposit contains

- 3 raw files `Labfree5-1.raw`, `Labfree5-2.raw`, `Labfree5-3.raw` on a Q Exactive HF-X.
- *Oreochromis niloticus* tilapia hydrolysate, flavour-active peptide analysis.
- sampleProcessingProtocol and dataProcessingProtocol are empty; no enzyme, acquisition or search settings.

## Why no SDRF

`comment[cleavage agent details]` is required and cannot be `not available`; the peptidomics/digestion protocol is absent, and `Labfree5` does not define the sample design.

## Unblock

The sample preparation and acquisition protocol, and the identity of the three runs.
