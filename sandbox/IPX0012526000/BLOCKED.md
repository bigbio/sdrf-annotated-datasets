# BLOCKED: IPX0012526000 (PXD065879) — cell vs EV contrast has no template-valid column

No SDRF is submitted. A draft was built and failed independent review because the ADSC vs ADSC-EV factor cannot be encoded with the v1.1.0 columns.

## What the deposit contains

- 6 DIA runs on an Orbitrap Astral: `0113AstralP2_ADSC_1..3.raw` and `0113AstralP2_EV_1..3.raw` — three batches of rat adipose-derived mesenchymal stem cells and three batches of extracellular vesicles purified from their culture medium.
- Protocol: trypsin digestion, DIA, DIA-NN library-free. Search modifications/tolerances are not stated.
- The subproject instrument field says Orbitrap Exploris 480 while the file names carry the Astral platform.

## Why no SDRF

The biological contrast is cell vs cell-derived EV. `characteristics[sample type]` is a PRIDE sample-role field (children of PRIDE:0000895: study sample, control, reference, pooled, blank), so `ADSC` / `ADSC-derived extracellular vesicles` are invalid values (validator error). `characteristics[material type]` has a fixed list without an EV value, and encoding EVs as `cell` contradicts the analyte. A factor therefore cannot mirror a valid characteristic for this contrast, and `factor value[sample type]` with only `study sample` would erase the design.

## Unblock

Guidance or a sample sheet on how the depositor wants cells vs EVs represented (an accepted material/sample term or an EV-specific characteristic), plus confirmation of the Astral vs Exploris instrument and the search settings.
