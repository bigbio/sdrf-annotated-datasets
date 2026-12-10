# BLOCKED: IPX0013899000 (PXD069764) — no protocol and no enzyme

No SDRF is provided. The three-group design is readable but there is no protocol text at all.

## What the deposit contains

- 9 raw files `1031_17_{1,2,3}`, `1031_117_{1,2,3}`, `1031_M_{1,2,3}` on an Orbitrap Fusion Lumos.
- Description: "proteomic data of SADS-CoV GDS04 P17 and P117 strain infection IPI-FX cells" — so P17, P117 and mock (M), three replicates each.
- Sample-processing and data-processing protocol fields are both empty; no publication id is given.

## Why no SDRF

`comment[cleavage agent details]` is required and cannot be `not available`; with both protocol fields empty, the protease, modifications, tolerances and acquisition type are all unknown. The group tokens (P17/P117/M) are readable, but a valid SDRF needs the digestion and search settings.

## Unblock

The proteomics protocol (enzyme, modifications, tolerances, DDA/DIA) and confirmation that M is the mock control.
