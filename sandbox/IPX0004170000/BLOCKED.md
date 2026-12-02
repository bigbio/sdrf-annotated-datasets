# IPX0004170000 (PXD032125)

BLOCKED: this is a TMT multiplexed dataset and the TMT channel -> sample map is not available in any
accessible source. No SDRF is provided.

- iProX: IPX0004170000 — https://www.iprox.cn/page/project.html?id=IPX0004170000
- ProteomeXchange: PXD032125 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD032125
- Publication: Ren G, Yang P, Cui J, et al. *Multiomics Analyses of Two Sorghum Cultivars Reveal the
  Molecular Mechanism of Salt Tolerance.* Front Plant Sci 2022;13:886805. PMID 35677242,
  doi:10.3389/fpls.2022.886805 (open access, PMC9168679).
- Organism: Sorghum bicolor. Organ: root. Instrument (PX): Q Exactive.
  Acquisition/chemistry: TMT-based proteomics; 54 raw runs.

## What is known

- Paper Methods: two cultivars (HN, GZ) x four treatments (C = 0 h, S = 24 h, M = 48 h, L = 72 h
  under 120 mM NaCl) x three biological replicates; root proteomes by TMT labeling, SCX
  fractionation into 18 fractions, and Q Exactive LC-MS/MS; MASCOT/Proteome Discoverer 1.4.
- Supplementary Table S1 confirms the design (8 conditions x 3 biological replicates) but contains
  phenotype data only; it has no TMT channel information.
- Deposited files: 54 raw = 3 TMT runs (`P20201103494_{1,2,3}`) x 18 SCX fractions (`F1..F18`),
  plus a single 18.9 GB `P20201103949.zip`. The iProX subproject XML (IPX0004170001) declares
  Sorghum bicolor, Q Exactive and "No PTMs", with no protocol or channel map.

## Why blocked

1. **No TMT channel -> sample map.** The paper says only "labeled with a tandem mass tag (TMT)
   reagent"; it does not state the TMT plex (6/10/16), the channel labels used, or which channel
   carries which cultivar/treatment. The raw names encode only TMT run and SCX fraction.
2. **The only likely design/search artefact is a 18.9 GB ZIP** (`P20201103949.zip`) that cannot be
   downloaded from iProX from this environment. Its contents would be needed to recover the study
   design (e.g. a PD study/channel table).
3. A multiplexed SDRF cannot be written without the channel map; inventing channels or assigning
   them by position would be fabrication.

## Unblock

The author's TMT channel -> sample table (or the design/channel sheet inside `P20201103949.zip`),
including the TMT plex and the treatment/cultivar assignment per channel. Do not infer the channel
map from file order.
