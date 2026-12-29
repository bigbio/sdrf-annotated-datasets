# BLOCKED: IPX0012694000 (PXD066351) — no digestion enzyme and no replicates

No SDRF is provided. The layers are readable but the deposit has no protocol and only one run per condition/layer.

## What the deposit contains

- 6 Bruker `.d.zip` runs on a timsTOF Pro: `B1DA` (proteome), `B1DPLa` (lactylome), `B1DPAc` (acetylome), each for `NC116` (HCT116 control) and `R116` (co-cultured with Roseburia intestinalis).
- Description: 4D-Fast DIA acetylated and lactylated proteomes combined with proteomics in HCT116 cells co-cultured with R. intestinalis.
- Sample-processing protocol names no protease, no reduction/alkylation, no modifications; data-processing gives no search parameters.

## Why no SDRF

`comment[cleavage agent details]` is required and cannot be `not available`; the enzyme is unstated. In addition, each layer has only one run per condition (n=1), so no replicate structure can be recorded.

## Unblock

The digestion/search protocol (enzyme, modifications, tolerances) and confirmation of whether additional replicates exist for each layer.
