# IPX0004776000 (PXD035608)

BLOCKED: the protein subproject is a dimethyl 2-plex in which every raw file contains both the light
(control) and heavy (silica-treated) channel, and the SDRF builder cannot encode two channel rows per
file for this chemistry. No SDRF is provided.

- iProX: IPX0004776000 — https://www.iprox.cn/page/project.html?id=IPX0004776000
- ProteomeXchange: PXD035608 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD035608
- Publication: Chen J et al., *PLoS One* 2023;18(4):e0273034, doi:10.1371/journal.pone.0273034
- Organism: Homo sapiens, BEAS-2B bronchial epithelial cells. Instrument: LTQ Orbitrap Elite.

## What is known

- Protein subproject IPX0004776001: six `.raw` files `20190521_T1_1`, `20190522_T1_2/T2_1/T2_2/T3_1/T3_2`.
- Phospho subproject IPX0004776002: `CJ-1`…`CJ-3`.
- Paper: cells treated with 50 µg/mL crystalline silica for 24 h; proteins were **dimethyl-labelled**
  — "samples without and with silica treatment were labeled with light (CH2O) and heavy (CD2O)
  dimethyl isotopic reagents, respectively … The samples were mixed". Search: dimethyl Lys0/N-term0
  (light) and Lys4/N-term4 (heavy), carbamidomethyl C fixed, oxidation M and N-acetyl variable.

## Why blocked

1. **Two samples per raw file.** Each run is a light/heavy mixture: the control and the
   silica-treated sample are the two channels of one acquisition. A correct SDRF needs two rows per
   file (one per channel).
2. **The builder cannot express dimethyl channels.** `sdrf-tools build` only recognises
   TMT/iTRAQ/SILAC channel labels (`CHANNEL_RE`), so two rows sharing a file for DIMETHYL0/DIMETHYL4
   are refused as "file claimed by both sources"; the skill forbids hand-writing the SDRF.
3. **The phospho subproject is unusable as-is.** `CJ-1`–`CJ-3` have no documented group semantics and
   there is no matching treated/control phospho pair.

## What would unblock it

- Either support for dimethyl channel labels in `sdrf-tools build`, or per-channel raw files, plus a
  documented sample sheet for the `CJ` phospho runs.
