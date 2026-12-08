# IPX0012055000 (PXD064319)

BLOCKED: the subproject is a TMTpro-labelled, fractionated experiment but deposits no channel →
sample map, and the raw list is the 14 fractions F1–F14. No SDRF is provided.

- iProX: IPX0012055000 — https://www.iprox.cn/page/project.html?id=IPX0012055000
- ProteomeXchange: PXD064319 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD064319
- Organism: Mus musculus, liver. Instrument: Orbitrap Astral per the informatics protocol
  (the subproject field says LTQ Orbitrap).
- Publication: none linked.

## What is known

- Subproject IPX0012055001 declares `fixedModiVal = "Carbamidomethyl (C), TMTpro (K), TMTpro
  (Peptide N-term)"` and `variableModiVal = "Oxidation (M), Acetyl (Protein N-term)"`.
- The informatics protocol describes Proteome Discoverer/CHIMERYS on an Orbitrap Astral; the protocol
  says livers were pooled from 12 individuals, and the sample list contains 14 RAW fractions
  `F1.raw` … `F14.raw` (an earlier file listing showed only F1–F12).

## Why blocked

1. **TMTpro but no channel map.** A TMTpro experiment assigns one sample per channel; the deposit
   never states the plex design (how many samples, which channel holds which, whether the pooled
   liver is one channel or spread over channels). Without it no row can be attributed.
2. **Fraction series and sample count conflict.** 14 fractions for one pooled sample cannot be
   reconciled with a TMTpro plex design without the design file.
3. **No design document.** The record has no sample/replicate/quantification fields and no
   publication.

## What would unblock

- The TMTpro channel → sample table (or the Proteome Discoverer study file) and the fraction list.
