# IPX0009899000 (PXD063258)

BLOCKED: the run -> sample map for the proteomics study samples is not recoverable from the public
record, and the deposited platform metadata contradicts the paper. No SDRF is provided. Do not write
one until the map is known.

- iProX: IPX0009899000 — https://www.iprox.cn/page/project.html?id=IPX0009899000
- ProteomeXchange: PXD063258 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD063258
- Publication: Guo Q, Xie M, Wang X, Han C, Gao G, Wang QN, Li J, Duan L, Bao X. *Multi-omic serum
  analysis reveals ferroptosis pathways and diagnostic molecular signatures associated with Moyamoya
  diseases.* J Neuroinflammation 2025;22(1):123. PMID 40301939, doi:10.1186/s12974-025-03446-y
  (open access, PMC12042548).
- Organism: Homo sapiens. Material: serum. Design: Moyamoya disease (MMD) vs healthy control (HC).

## What the paper settles

- Proteomics test cohort: 60 serum samples, MMD n=30 and HC n=30 (external validation, HC 13 / MMD 17,
  was used only for ELISA and targeted metabolomics, not proteomics).
- Library: pooled serum, 4 HPLC fractions, DDA on an EASY-nLC 1200 + Orbitrap Q-Exactive HF-X.
- Quantitation: DIA on the same Q-Exactive HF-X, 30 windows, MS1 60k / MS2 30k, NCE 27%, analysed with
  Proteome Discoverer 2.2 and Spectronaut 9.0 (MS2-based label-free).
- Sample prep: DTT reduction, iodoacetic acid alkylation, trypsin Gold, 37 C 16 h.
- Supplementary Table S2 (proteomics matrix) names the 60 sample columns **A1-A30 (MMD)** and
  **B1-B30 (HC)**; it gives no run or raw-file names.

## What is deposited, and why it does not resolve the map

The PX file list has 99 entries in two iProX subprojects:

- `IPX0009899001` (24 files): 22 Q-Exactive `.raw` files (`HF2_1999212_CP_QC1..7`, `HF3_1999212_CN_QC1..7`,
  two `blank`s and six `QC_ddMS2-100-510 / -500-1010 / -1000-1500` runs) plus the two
  `Raw_file-X101SC23041946_Z01_{F001,J001}_B1_43.zip` archives. The `.raw` runs are QC / blank /
  m/z-window DDA runs, not the 60 study samples.
- `IPX0009899002` (72 files): one duplicate `Raw_file-X101SC...F001....zip` plus 71 Bruker
  `TIMS-TOF_*.d.zip` directories (4 QC + 60 `FPEP230031938..997` + 7 `FFRA23H000657-2A..7A` /
  `FFRA23H000668-2A`).
- Two `Match_result-X101SC...zip` search-output archives are listed without a download URI.

Three independent problems block a defensible SDRF:

1. **The study raw files are inside opaque archives.** The 60 DIA raw files can only be inside the
   `Raw_file-*.zip` archives, whose contents are not enumerable from the record. `download.iprox.org`
   (HTTP, HTTPS and FTP) timed out on every attempt from this environment, and the iProX download
   controller redirects to CAS login, so the archives and the `Match_result` search output (the only
   likely source of a raw-file -> experiment table) could not be read.
2. **No public run -> sample manifest exists.** Neither the paper, its supplementary tables (Table S1,
   S2, S5, S6), nor the PX XML maps A1-A30 / B1-B30, or the `FPEP...`/`FFRA...` ids, to individual raw
   files or to MMD vs HC. Deriving an order from the `Slot` numbering would be an assumption, not
   evidence.
3. **The deposited platform contradicts the paper and the PX instrument list.** The paper and PX describe
   Q-Exactive HF-X / Q-Exactive HF DIA; 71 deposited runs are Bruker timsTOF `.d` directories
   (`TIMS-TOF_..._Slot...d.zip`), and the PX `InstrumentList` contains no Bruker instrument. Which runs
   are the proteomics study data (vs metabolomics or a second acquisition) cannot be established from
   the record.

The earlier local drafts (`PXD063258-dda.sdrf.tsv`, `PXD063258-dia.sdrf.tsv`) were not used: the DDA
draft assigns "Moyamoya disease"/"normal" to QC injections, and the DIA draft uses a non-spec
`comment[dia method]` column and leaves 68 of 72 rows `not available` for disease.

## Unblock

Any one of:

- the deposited `Raw_file-*.zip` archives (raw-file names) together with `Match_result-*.zip` or their
  `experimentalDesign` / Spectronaut sample sheet, showing which run is A1-A30 (MMD) or B1-B30 (HC); or
- an author-provided run -> sample table; and
- confirmation of which platform produced the DIA study runs (Q-Exactive HF-X per the paper, or the
  deposited timsTOF `.d` runs), so `comment[instrument]` is not a guess.

Do not infer group membership from file order or slot numbers.
