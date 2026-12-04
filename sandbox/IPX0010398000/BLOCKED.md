# BLOCKED: IPX0010398000 (PXD058500) — no protocol, no enzyme, no biological system

No SDRF is provided. The deposit carries only raw files and a Spectronaut library, with no protocol, sample sheet or publication.

## What the deposit contains

- 9 DIA runs on an Orbitrap Astral (raw header `...Orbitrap Astral...`), file names `Ha30FMH_Con_1..3`, `Ha30FMH_LVEEY_1..3`, `Ha30FMH_QVPLW_1..3` — three groups of three replicates (control and two egg-white peptides).
- One Spectronaut `.sne` library (6.7 GB). Range probes show human protein groups and Carbamidomethyl (C) as the fixed modification, `directDIA`, but no readable enzyme/sample settings.
- iProX subproject title is only the institution ("Jilin University"); experiment/informatics protocol fields are empty. PX XML: Homo sapiens, instrument field "LTQ Orbitrap" (contradicted by the raw header's Orbitrap Astral), no PubMed id. No matching publication was found for the dataset title.

## Why no SDRF

`comment[cleavage agent details]` is a required column that permits only `not applicable` as a reserved word — it cannot be `not available`. No source in the deposit states the protease (the `.sne` does not expose it and there is no protocol), so the column cannot be filled honestly. The biological system is also unstated: no cell line, tissue, disease or material type is deposited, so `characteristics[organism part]/[material type]/[cell line]` cannot be derived either. The three treatment groups and the instrument are the only verified facts.

## Unblock

Protocol or publication stating the cell/tissue model, the protease and digestion conditions, and the peptide treatment design (dose/time), plus a definition of the `Con` / `LVEEY` / `QVPLW` groups.
