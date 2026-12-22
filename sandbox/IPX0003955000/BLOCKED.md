# IPX0003955001 (PXD030874)

BLOCKED: the fifteen raw files are TMT fractions of a single plex and no reporter-channel → sample map
is deposited. No SDRF is provided.

- iProX: IPX0003955000 — https://www.iprox.cn/page/project.html?id=IPX0003955000
- ProteomeXchange: PXD030874 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD030874
- Organism: Mus musculus (lung). Instrument: Q Exactive.

## Why blocked
1. The runs are `LM2021-13694-F1` … `F15`, i.e. fifteen fractions of one TMT experiment, not fifteen
   samples. The design is three PM-treated and three saline-control lung samples labelled in one plex.
2. Neither the record nor the `Protein quantitation.xlsx` export maps a TMT channel to a PM or saline
   sample; the labelling scheme (reagent lot, channel assignment) is absent.
3. `sdrf-tools build` requires one row per (run, channel) with an explicit channel map; it cannot be
   derived from the deposit.

## What would unblock
- The TMT channel → sample table (channel 126…131 to PM/saline and replicate) plus the fraction list.
