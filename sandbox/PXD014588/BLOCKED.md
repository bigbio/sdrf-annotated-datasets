# PXD014588 — BLOCKED

**Status:** author / depositor needed — cannot be recovered from public evidence. Do not re-queue for another public re-screen until a spot→biology key appears. This file is the campaign source of truth.

## Dataset

- **Title:** Biological strategies for mitigating Escherichia coli enterohemorragic (EHEC) colonization in meat and meat products
- **PRIDE:** [PXD014588](https://www.ebi.ac.uk/pride/archive/projects/PXD014588)

## Checked (2026-12-03, argentina-15)

- PRIDE project/file list; CONICET manuscript; deposited `LIST-<spot>-<coordinate>` files.
- Built `spot_coordinate_map.tsv`: all 34 gel coordinates ↔ manuscript spot numbers and Analysis I/II/III comparisons.
- 388 RAW-category files (mostly MALDI `.t2d` spectra); multiple spectra per gel spot.

## Why blocked

Spot numbers map to **analysis comparisons** only. No public key maps each spot to biological gel / culture condition (pure vs co-culture vs mixture) / time point (T1/T2) / replicate. Treating each spectrum as a biological sample would invent topology.

## Exact unblock requirement

Authoritative table: gel spot (or LIST coordinate) → culture condition + time + biological replicate (and which gel). Then emit SDRF with one source per spot (spectra as technical/MSMS of that spot).
