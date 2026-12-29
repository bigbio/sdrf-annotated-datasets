# IPX0014533000 (PXD071749)

BLOCKED: the deposit exposes a single 37.9 GB `archive.zip` as its only RAW entry, so the six
per-run `.d` acquisitions inside it are not addressable as deposited data files. No SDRF is provided.

- iProX: IPX0014533000 — https://www.iprox.cn/page/project.html?id=IPX0014533000
- ProteomeXchange: PXD071749 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD071749
- Organism: Homo sapiens (glioma cells). Recorded instrument: Q Exactive HF-X.
- Study: LINC00499 down-regulates PCK2 and its anti-tumour effect in glioma.

## What is known

- Subproject IPX0014533001 has three files: `archive.zip` (RAW, 37.9 GB), `txt.zip`
  (SEARCH, 411 MB) and the subproject XML.
- Reading the `archive.zip` central directory (range reads against the 38 785 092 630-byte
  archive) lists 211 members: a `Swissprot_Homo_sapiens_20405_20230103.fasta`, six Bruker `.d`
  folders and a MaxQuant `txt/` set (`summary.txt`, `proteinGroups.txt`, `peptides.txt`,
  `parameters.txt`, `msms.txt`, `evidence.txt`, `allPeptides.txt`, …).
- The six `.d` samples are **CTROL1, CTROL2, CTROL3** (`S5-A10/11/12`) and **OE_LNC1, OE_LNC2,
  OE_LNC3** (`S5-A7/8/9`), i.e. a clean control versus LINC00499-overexpression design with three
  replicates each. Each `.d` carries `analysis.tdf` (timsTOF) and a PASEF method, so the record's
  Q Exactive HF-X also conflicts with the files.

## Why blocked

1. **No per-run deposited data file.** `comment[data file]` must name the deposited raw file of a
   row. The deposit contains one `archive.zip`; the six `.d` runs exist only as members inside it,
   so a six-row SDRF cannot point at deposited files without inventing member paths.
2. **The archive cannot be split anonymously.** The zip uses streamed local headers (flag 0x0808)
   and its central-directory offsets do not resolve to local headers at the recorded absolute
   positions, so a single member cannot be extracted by range request; the full 37.9 GB would have
   to be downloaded to obtain the raw files.
3. **The search outputs are also packaged.** `txt.zip` (411 MB) is the only SEARCH entry, so the
   MaxQuant `parameters.txt` that would document modifications and tolerances is not directly
   readable either.

## What would unblock it

- Per-run raw files (`.d` or `.d.zip`) deposited individually, or a documented archive-member →
  run mapping that the community SDRF convention can reference.
