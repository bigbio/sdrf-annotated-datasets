# PXD017450 - BLOCKED for unresolved TMT-11plex channel mappings and unmapped pilot runs

Moved from `datasets/PXD017450/` to `sandbox/PXD017450/` because the published SDRF mislabelled multiplexed TMT-11plex fractions as single-row `label free sample` runs and lacked channel-to-sample mappings.

## What was checked
- PRIDE project record `PXD017450` (*High-Throughput Stool Metaproteome Pipeline*) and publication (`doi:10.1128/msystems.00200-20`, Gonzalez et al., *mSystems* 2020; `PMC7329322`): `sampleProcessingProtocol` states *"samples are resolubulized, lysed, and processed using S-trap and robot desalting. The resulting peptides are then isobarically labeled"*, and PRIDE `quantificationMethods` explicitly declares `TMT`.
- Deposited files: the 29 `FL0026651_F1.raw`..`FL0026715_F29.raw` Orbitrap Fusion Lumos runs are TMT-11plex high-pH fractions from the 290-sample dietary intervention study (which require 11 channel rows per fraction with sample-to-channel mappings, not 1 `label free sample` row per file), while the 18 `e028537.raw`..`e033530.raw` Orbitrap Elite pilot runs lack public run-to-sample vs peptide-standard attribution and were misattributed to `Orbitrap Fusion Lumos`.

## What is missing
1. Per-plex TMT-11plex channel-to-sample mapping table for the `FL*` fraction runs.
2. Explicit sample vs peptide-standard identity and labelling status for the 18 `e0*` Orbitrap Elite pilot runs.
