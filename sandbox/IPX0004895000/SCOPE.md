# IPX0004895000 / PXD036251 — annotation scope

- **Accession:** iProX IPX0004895000 (subproject IPX0004895001) = ProteomeXchange PXD036251, version 2.
- **Study:** He et al. 2022, Front Mol Neurosci, doi:10.3389/fnmol.2022.1004375 (PMC9799235) — NMDAR (Grin1) knockdown and hypoxia/reoxygenation in mouse hippocampal neuron line HT22, iTRAQ proteome.
- **Deposit:** 1 subproject, 101 files = 44 vendor raw `.wiff` + 44 `.wiff.scan` companions + 12 ProteinPilot `.txt` search outputs + 1 iProX XML. No sample sheet, no parameter file.
- **SDRF:** `datasets/IPX0004895000/IPX0004895000.sdrf.tsv` — 132 rows x 40 columns; templates ms-proteomics@1.1.0 + vertebrates@1.1.0 + cell-lines@1.1.0.
- **Row model:** 44 runs x 3 iTRAQ reporter channels (116/117/118) = 132 rows; 9 samples (si-NC / si-NMDAR / si-NMDAR+H/R x 3 independent iTRAQ experiments).
- **Channel map:** not deposited. Decoded from the depositor's own numbers — ProteinPilot ratios vs the direction of every fold change in the paper's Table 1: 116=si-NC, 117=si-NMDAR, 118=si-NMDAR+H/R gives 60/60 (set1), 44/44 (set2), 42/42 (set3) agreement and no other permutation does. See `scratchpad/IPX0004895000/decode_set1.tsv` and the report.
- **Sentinels:** disease, developmental stage, precursor/fragment mass tolerance = `not available`; no collision-energy column (no deposited value).
- **Open points:** instrument 5600 vs paper "5600+"; raw `.wiff` only partially read (host flakiness) so CE and method could not be decoded; convert-openms refuses the sentinel tolerance; set1 has 14 fractions vs 15 stated.
- **Status:** annotation written, `review-gate track` done, independent adversarial review pending. Producer has not approved it.
