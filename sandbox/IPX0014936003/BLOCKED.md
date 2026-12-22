# IPX0014936003 (PXD072543)

BLOCKED: the raw data are two RAR volumes (`rawdata.part1.rar`, `rawdata.part2.rar`) and no per-run
sample identity is deposited. No SDRF is provided.

- iProX: IPX0014936000 — https://www.iprox.cn/page/project.html?id=IPX0014936000
- ProteomeXchange: PXD072543 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD072543
- Organism: Homo sapiens (gonadotropin drug samples). Instrument: Orbitrap Exploris 480.
- No publication linked.

## Why blocked
1. The only RAW entries are a two-part RAR archive; individual runs are not addressable.
2. The protocol names six drug products and three replicates per batch, but the archive members are not
   listed, so no run → (product, batch, replicate) table exists.
3. `comment[data file]` cannot reference archive members.

## What would unblock
- Per-run raw files (or a documented archive-member mapping) and the product/batch/replicate table.
