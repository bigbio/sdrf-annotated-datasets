# BLOCKED: IPX0004358000 (PXD033567) — instrument model not stated

No SDRF is submitted. The stress design is clear, but the required instrument cannot be identified.

## What the deposit contains

- 12 DIA/SWATH runs in four subprojects of three replicates each: `yan1..3` (saline), `jian1..3` (alkaline), `dan1..3` (fresh water), `yanjian1..3` (saline-alkaline).
- Organism: naked carp (Gymnocypris przewalskii).
- Protocol: Spectronaut X, DDA library then DIA, trypsin digestion, carbamidomethyl (C) fixed, Met oxidation variable, 1% FDR.
- The PX XML and subproject fields give only "orbitrap" — no instrument model, and the raw-file header range read returned no instrument string.

## Why no SDRF

`comment[instrument]` requires an NT/AC pair for a specific instrument model; "orbitrap" is a mass-analyzer class, not an instrument. Writing MS:1000449 (LTQ Orbitrap) or another model would be a guess. Every other part of the SDRF (groups, enzyme, modifications, organism) is supported.

## Unblock

The mass spectrometer model used for the 12 runs, or a raw header/XML that names it.
