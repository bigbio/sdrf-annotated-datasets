# BLOCKED: IPX0003416000 (PXD028182) — mixed sample types and no mapping

No SDRF is provided. The file set mixes host compartments and a tick-saliva phospho run under one tick organism field.

## What the deposit contains

- 19 runs: `control-{plasma,serum,skin}-1..3`, `SPK-{plasma,serum,skin}-1..3`, and one `YS-393-pho.raw`.
- PX XML organism: Haemaphysalis longicornis (tick). The files' plasma/serum/skin compartments read as host material, while `YS-393-pho` is the tick saliva phosphoproteome.
- Description: phosphoproteomic analysis of tick saliva plus RNAi knockdown of SPK (serine/threonine-protein kinase).
- No sample sheet maps the control/SPK × compartment runs to host vs tick material, and the single saliva phospho run has no replicate.

## Why no SDRF

The organism per row (tick vs host), the meaning of plasma/serum/skin for a tick dataset, and the design behind control vs SPK are all undefined; a single organism value for all 19 rows would be wrong for at least one subset.

## Unblock

A sample sheet giving organism, tissue/compartment and group (control/SPK; saliva) per run, and replicate structure.
