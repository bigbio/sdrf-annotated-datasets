# IPX0001185001 (PXD009314)

BLOCKED: the deposit is a single raw archive containing an iTRAQ8 experiment with no channel →
sample table. No SDRF is provided.

- iProX: IPX0001185000 — https://www.iprox.cn/page/project.html?id=IPX0001185000
- ProteomeXchange: PXD009314 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD009314
- Organism: Cucumis sativus. Instrument: TripleTOF 5600.

## Why blocked
1. The only RAW entry is `WIFF.SCAN.zip` (a WIFF archive), so individual injections are not
   addressable and `comment[data file]` cannot name per-run files.
2. The protocol labels the eight iTRAQ channels as `xxx,113` … `xxx,118`; neither the record nor the
   search file maps a channel to the fungus-inoculated versus control plants.
3. `sdrf-tools build` requires an explicit channel → sample map; it is absent.

## What would unblock
- Per-run raw files (or a documented archive-member list) and the iTRAQ channel → sample table.
