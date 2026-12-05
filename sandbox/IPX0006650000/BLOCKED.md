# IPX0006650000 (PXD043416)

BLOCKED: the ten runs are named `1`…`8`, `29` and `BLANK`, and no source maps them to the study's
groups. No SDRF is provided.

- iProX: IPX0006650000 — https://www.iprox.cn/page/project.html?id=IPX0006650000
- ProteomeXchange: PXD043416 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD043416
- Organism: Rattus rattus, kidney. Instrument: Orbitrap Fusion Lumos.
- Publication: none linked.

## What is known

- Ten label-free `.raw` runs named `1.raw` … `8.raw`, `29.raw`, `BLANK.raw`, searched together in
  one Proteome Discoverer `qxj-pro.msf`.
- Protocol: kidney tissue lysis, DTT/IAA, trypsin digestion; iProX detail objects: Trypsin,
  label free, kidney.
- Project description: Huangxueyishen formula attenuates chronic renal failure via p38/MAPK in rats.

## Why blocked

1. **No run → group map.** The study has at least a model, a treatment and a control arm, but the
   file names carry serial numbers only; `BLANK` and `29` are unexplained.
2. **The PD study has no design.** Range-reading the `.msf` shows `<Factors />` empty and one
   FileSet per raw file, all named by number; no sample or group names exist.
3. **No publication or sample sheet** is linked to recover the assignment.

## What would unblock it

- A run → (group, replicate) table or the PD study design with the model/treatment/control factor
  values, and the meaning of `BLANK` and run `29`.
