# IPX0005229001 (PXD037538)

BLOCKED: the fifteen raw files are TMT fractions of one multiplexed serum experiment and no
reporter-channel → sample table is deposited. No SDRF is provided.

- iProX: IPX0005229000 — https://www.iprox.cn/page/project.html?id=IPX0005229000
- ProteomeXchange: PXD037538 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD037538
- Organism: Homo sapiens (serum). Instrument: Q Exactive.

## Why blocked
1. Every raw file is `LM2021-18789-F1` … `F15`, i.e. fifteen fractions of a single TMT acquisition
   series, not fifteen samples. The protocol says sixteen labelled peptide mixtures were analysed.
2. The design is 4 serum pools per group (8 serum samples per pool), each pool labelled with a TMT
   channel; neither the record nor the Proteome Discoverer/quantitation exports maps a channel to a
   pool or to the dapagliflozin versus control arm.
3. `sdrf-tools build` requires an explicit channel → sample map per file; it cannot be derived.

## What would unblock
- The TMT plex/channel table (channel → pool → treatment group) and the fraction list.
