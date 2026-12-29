# BLOCKED: IPX0012794000 (PXD066642) — raw data is a single tar with no per-run names

No SDRF is provided. The only raw object is `3-DZLM2023030393-raw.tar`; the deposit exposes no per-run file names or sample table.

## What the deposit contains

- One `SEARCH` object `3-DZLM2023030393-raw.tar` (raw + search bundle), no individual `.raw`/`.d` names in the iProX file list.
- Description: "The study of the RNF130 gene induces valve calcification in HVIC, which correlates the proteome"; protocol: total protein extracted, concentration measured, SDS-PAGE.
- PX: timsTOF Ultra, no publication id.

## Why no SDRF

An SDRF row is one MS run, so per-run file names are mandatory. They are only inside the tar, and the deposit gives no sample sheet for the HVIC (human valve interstitial cell) conditions or the RNF130 perturbation design, so the number of runs, groups and replicates cannot be established.

## Unblock

The tar's file list (individual run names) and the design table: HVIC condition/treatment, RNF130 perturbation, replicates and the group each run belongs to.
