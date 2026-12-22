# PXD035914 / IPX0004825000 - BLOCKED

**Project:** Proteomics of the leaves of two different dealt samples of *Stipa grandis* (non-grazed plants vs heavy-grazing-induced dwarf plants).
**Subproject IPX0004825002:** proteomics data of *S. grandis* (leaf, Q Exactive HF-X, TMT6plex, Proteome Discoverer 2.2).

## What the deposit contains
- One `raw_file.tar.gz` (about 5.9 GB) and one `search.tar.gz`; there are no individual RAW entries.
- Inside `search.tar.gz`, the PD result lists ten LC-MS runs `HFX4_plant_1.raw` ... `HFX4_plant_10.raw` (90-min gradients, Q Exactive HF-X), and the ProteinGroups table reports six TMT channels per fraction: `[S1] F1: 126, Control`, `[S2] F1: 127C`, `[S3] F1: 128C`, `[S4] F1: 129C`, `[S5] F1: 130C`, `[S6] F1: 131`.
- The subproject tags are `NG` and `HG`; the informatics protocol states TMTsixplex, trypsin, 10 ppm/0.02 Da, fixed carbamidomethyl C, variable oxidation M and TMT on K/N-term.

## Why no SDRF is proposed
The experiment is a single TMT6plex with two conditions (NG, HG), but the deposit never states **which TMT channel (126-131) holds which condition or replicate**. PD labels the channels only Control/Sample. The ten raw runs are fractions of the same plex, so every row's `comment[label]` and the NG/HG factor would have to be guessed.

In addition, the ten runs exist only inside a 5.9 GB tar archive; their names are known from the PD input list but not exposed as repository files.

## What would unblock it
The TMT6plex channel table (126-131 -> NG/HG and biological replicate 1-3), and confirmation that the ten HFX4_plant runs are fractions of that single plex.
