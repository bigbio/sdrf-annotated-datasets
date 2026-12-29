# IPX0016608000 (PXD076851)

BLOCKED: the subproject deposits three runs named `c1`, `c2`, `c3` with no protocol, no sample
description and no run → group map. No SDRF is provided.

- iProX: IPX0016608000 — https://www.iprox.cn/page/project.html?id=IPX0016608000
- ProteomeXchange: PXD076851 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD076851
- Organism: Rattus norvegicus, brain. Instrument: Q Exactive Plus.
- Publication: none linked.

## What is known

- Subproject IPX0016608002 "ABPP-based Chemical Proteomic Profiling of Brain Tissues in MCAO/R SD
  Rats": three `.raw` files `c1`, `c2`, `c3`, one `C1pQuant.proteins.list`, one XML.
- Detail objects: Trypsin, brain, Rattus norvegicus. No experiment protocol, no summary, no
  otherinfo.
- Project description mentions global proteomics and chemical proteomics of a calcium
  preconditioning / VDAC1 study.

## Why blocked

1. **No condition labels.** Nothing says whether `c1`–`c3` are replicates of one condition or the
   sham / MCAO / calcium arms; the subproject has no protocol or sample metadata.
2. **Only a protein list.** The deposited search file is a single `C1pQuant.proteins.list`; it
   cannot reveal a design.
3. **The global-proteomics part is not deposited** in this subproject, so the dataset cannot be
   reconstructed from the record.

## What would unblock it

- A sample/condition table for `c1`–`c3` (and the global-proteomics runs if they belong to this
  dataset), plus the ABPP probe/conditions.
