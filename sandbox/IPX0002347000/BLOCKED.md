# BLOCKED: IPX0002347000 (PXD020569) — SILAC design and sample map missing

No SDRF is provided. Seventy-four runs across four subprojects are SILAC-labelled but the label/channel design is not deposited.

## What the deposit contains

- 74 raw files with tokens such as `TG5+TG6_SILAC_1..n` across four subprojects.
- Protocol: SILAC-based proteomics of HBV surface antigen models; no sample sheet, no per-file label state, no group map.

## Why no SDRF

The file tokens (`TG5+TG6`, SILAC replicate numbers) are not defined, and the SILAC heavy/light assignment per run is absent. A factor and comment[label] cannot be built without guessing which files are which condition and label.

## Unblock

A per-file table giving condition, SILAC label state and replicate for each run.
