# BLOCKED: IPX0005249000 (PXD037634) — no digestion protocol and no group structure

No SDRF is provided. The deposit has nine runs and a one-sentence protocol.

## What the deposit contains

- 9 raw files: `HFX6_FPEP210059252-{1,2,3}A.raw`, `…253-{1,2,3}A.raw`, `…254-{1,2,3}A.raw`.
- Description: proteomics of dry-fermented grass carp inoculated with Lactobacillus plantarum.
- Protocol, in full: "Protein in various fish samples was extracted and digested. The samples were analyzed by using LC-MS/MS." No enzyme, no reduction/alkylation, no design, no per-file group.

## Why no SDRF

`comment[cleavage agent details]` is required and cannot be `not available`; no source names the protease. The three sample IDs (252/253/254) and their three suffixes cannot be mapped to fermentation batches, replicate or treatment without a sample sheet.

## Unblock

The digestion protocol (enzyme and conditions) and a sample sheet giving the fermentation batch/condition and replicate behind each file.
