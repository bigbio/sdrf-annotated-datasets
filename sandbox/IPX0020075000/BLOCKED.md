# IPX0020075000 (PXD085341)

BLOCKED: the deposit exposes a single 13.7 GB `raw data.d.zip` and the nine runs inside it are named
only `MKK2606431_P1_1_B-H4` … `MKK2606439_P9_9_B-H12`; no source maps them to the three C/N
conditions. No SDRF is provided.

- iProX: IPX0020075000 — https://www.iprox.cn/page/project.html?id=IPX0020075000
- ProteomeXchange: PXD085341 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD085341
- Organism: Paracoccus denitrificans SD1. Instrument: Orbitrap Astral.
- Publication: none linked.

## What is known

- One RAW entry `raw data.d.zip` (13 707 024 522 bytes). Range-reading its ZIP64 central directory
  (216 members) lists nine Bruker `.d` folders: `MKK2606431_P1_1_B-H4_1_12472.d` … `MKK2606439_P9_9_B-H12_1_12480.d`.
- Each `.d` carries `analysis.tdf`, a `DIAParameters.txt`, a `SCPdiaPASEF.layout` and a PASEF/DIA method.
- Project description: proteome of P. denitrificans under low C/N, sufficient C/N, and low C/N with
  mycelia addition.

## Why blocked

1. **No per-run deposited file.** `comment[data file]` must name a deposited raw file; the deposit
   has one archive and the runs exist only as members inside it.
2. **No run → condition map.** The nine names carry a serial `P1..P9` and a plate position; nothing
   states which three belong to low C/N, sufficient C/N or the mycelia addition.
3. **No publication or sample sheet** is linked, and the archive cannot be split anonymously.

## What would unblock it

- Per-run raw files deposited individually (or a documented archive-member → run mapping), plus the
  run → condition/replicate table.
