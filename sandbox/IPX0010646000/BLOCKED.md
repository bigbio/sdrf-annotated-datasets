# IPX0010646001 (PXD059261)

BLOCKED: the six runs carry the group codes `WT` and `SY`, which the deposit never defines, and the
instrument is stated three different ways. No SDRF is provided.

- iProX: IPX0010646000 — https://www.iprox.cn/page/project.html?id=IPX0010646000
- ProteomeXchange: PXD059261 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD059261
- Organism: Brucella melitensis.

## Why blocked
1. The description compares "RS 17053 treatment groups and Mock groups", but the raw files are
   `XA05552DA_WT_1..3` and `XA05552DA_SY_1..3`. Nothing in the record, the DIA-NN `InputFiles.txt`
   (`WT_1..3`, `SY_1..3`) or the protocol states whether `WT` is the mock arm and `SY` the treated arm;
   the codes are not defined.
2. Instrument evidence conflicts: the subproject `instrument` field says LTQ, the protocol text says a
   Q Exactive HF-X with EASY-nLC 1200, and the files are Bruker `.d` archives processed with DIA-NN
   1.8.1 (a Bruker/timsTOF workflow). No single instrument can be asserted without guessing.
3. No quantification/statistics table names the two arms either.

## What would unblock
- A run → group table defining `WT` and `SY` (which is mock, which is RS 17053), and the corrected
  instrument model.
