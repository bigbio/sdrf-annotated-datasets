# IPX0007704001 (PXD047635)

BLOCKED: the subproject contains a single archived raw file, so individual runs cannot be addressed
and no per-sample design is deposited. No SDRF is provided.

- iProX: IPX0007704000 — https://www.iprox.cn/page/project.html?id=IPX0007704000
- ProteomeXchange: PXD047635 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD047635
- Organism: Tetranychus pueraricola (spider mite). Instrument: Q Exactive HF-X.

## Why blocked
1. The only RAW entry is `Raw_file-X101SC23090975-Z01-J001_B1_43.zip`; the archive members are not
   listed, so `comment[data file]` cannot reference individual runs and the GC16-treated versus control
   samples cannot be separated.
2. The subproject text is a generic Chinese label-free protocol (Novogene template); it describes no
   sample groups, replicates or treatment design.
3. The deposited search files (`PeptideGroups.txt`, `Proteins.txt`) are a single PD export, not a
   per-run design table.

## What would unblock
- Per-run raw files (or an archive member list) and a sample sheet defining the GC16 and control groups.
