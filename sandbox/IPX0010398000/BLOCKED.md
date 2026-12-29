# BLOCKED: IPX0010398000 (PXD058500) — no protocol, no enzyme, no biological system

No SDRF is provided. The deposit carries only raw files and a Spectronaut library, with no protocol, sample sheet or publication.

## What the deposit contains

- 9 DIA runs on an Orbitrap Astral (raw header `...Orbitrap Astral...`), file names `Ha30FMH_Con_1..3`, `Ha30FMH_LVEEY_1..3`, `Ha30FMH_QVPLW_1..3` — three groups of three replicates (control and two egg-white peptides).
- One Spectronaut `.sne` library (6.7 GB). Range probes show human protein groups and Carbamidomethyl (C) as the fixed modification, `directDIA`, but no readable enzyme/sample settings.
- The record description identifies the biological system: two egg-white peptides (LVEEY, QVPLW) tested in a human skin fibroblast (HSF) scratch assay. Experiment/informatics protocol fields are empty. PX XML: Homo sapiens, instrument field "LTQ Orbitrap" (contradicted by the raw header's Orbitrap Astral), no PubMed id. No publication could be read (the closest match, PMID 38373195, is not open access).

## Why no SDRF

`comment[cleavage agent details]` is a required column that permits only `not applicable` as a reserved word — it cannot be `not available`. No source in the deposit states the protease (the `.sne` does not expose it and there is no protocol), so the column cannot be filled honestly. The cell model is known from the record description (human skin fibroblasts, HSF) and the three treatment groups are explicit, but the required enzyme blocks a valid SDRF.

## Unblock

The protease and digestion conditions (the HSF model and the Con / LVEEY / QVPLW groups are already established by the record description and file names).
