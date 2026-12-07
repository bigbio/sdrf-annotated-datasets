# IPX0016139000 (PXD075827)

BLOCKED: the 16 runs are numbered `LM2021-25098_01`…`_16` with no sample or group label, and no
source maps them to the static versus laminar-shear-stress arms. No SDRF is provided.

- iProX: IPX0016139000 — https://www.iprox.cn/page/project.html?id=IPX0016139000
- ProteomeXchange: PXD075827 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD075827
- Organism: Homo sapiens (HAECs). Instrument: Q Exactive. Search: Proteome Discoverer 2.4.
- No publication is linked.

## What is known

- Project description: proteome of static-culture versus laminar-shear-stress-treated human aortic
  endothelial cells (HAECs).
- Subproject IPX0016139001: 16 Thermo `.raw` files named `LM2021-25098_01`…`_16`, one PD `.msf`,
  one XML. Protocol describes protein extraction, SDS-PAGE, trypsin digestion.

## Why blocked

1. **No run → condition map.** The file names carry only a serial number. The description names two
   conditions but never says which numbers are static and which are sheared, nor whether a third
   condition exists (16 runs could be 8+8, but no source says so).
2. **The Proteome Discoverer study has no design.** Range-reading the `.msf` header shows
   `<Factors />` empty and a single `FileSet Name="LM2021-25098_"` containing all runs; the sample
   names are the serial numbers.
3. **No publication or sample sheet.** PX lists no publication, and the subproject has no other
   metadata file.

Any split would be a guess that mislabels every row of one arm.

## What would unblock it

- A run → (condition, replicate) table, or the PD study design with the static/LSS factor values,
  plus a statement of how many conditions the 16 runs represent.
