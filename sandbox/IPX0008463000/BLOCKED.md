# IPX0008463001 (PXD052266)

BLOCKED: the six runs carry sample codes `16YH` and `31ZM` that are never defined, and the split is
5 runs versus 1, so no stage II / stage III assignment can be made. No SDRF is provided.

- iProX: IPX0008463000 — https://www.iprox.cn/page/project.html?id=IPX0008463000
- ProteomeXchange: PXD052266 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD052266
- Organism: Acipenser sinensis. Instrument: Q Exactive HF-X.

## Why blocked
1. The project description only says "different stages of ovarian development"; the runs are
   `Fl16YH_a3_1_1_A1_1_2834.d` (1 run) and `Fl31ZM_F2/F3_*` (5 runs). Neither the record, the
   subproject, nor `mqpar.xml` defines `16YH` or `31ZM` or maps them to ovarian stage II versus III.
2. With one run on one side and five on the other, the design cannot be inferred as a balanced stage
   comparison either.
3. `mqpar.xml` assigns each raw file its own MaxQuant experiment, so it carries no group information.

## What would unblock
- A sample sheet mapping each run (or each fish/stage code) to ovarian development stage II or III,
  and the number of biological replicates per stage.
