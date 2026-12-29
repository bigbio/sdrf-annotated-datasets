# IPX0007646001 (PXD047365)

BLOCKED: the subproject has no protocol, no enzyme and no search parameters, and the two arms are
labelled only `ban` and `jiao`. No SDRF is provided.

- iProX: IPX0007646000 — https://www.iprox.cn/page/project.html?id=IPX0007646000
- ProteomeXchange: PXD047365 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD047365
- Organism: Homo sapiens (limbal stem cells). Instrument: Orbitrap Fusion Lumos.

## Why blocked
1. The subproject has no experiment or informatics protocol and no detail objects beyond the species;
   `comment[cleavage agent details]` is required and no protease is named anywhere.
2. The six runs are `XA04625B1LQ_ban1..3` and `XA04625B1LQ_jiao1..3`; the statistics file only compares
   `jiao/ban`. The codes are not defined in the deposit (they plausibly denote 2D plate versus 3D gel,
   but that is a guess), so the factor cannot be stated truthfully.
3. The only search output is a RAR archive (`Sum up.rar`) with no separately deposited parameter file.

## What would unblock
- The digestion/search protocol and a sample sheet defining `ban` and `jiao`.
