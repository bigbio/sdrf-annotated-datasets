# IPX0010992000 (PXD060493)

BLOCKED: the 25 raw runs are identified only by opaque FPEP/date codes, and no source maps a run
to its treatment group (PBS vs AD-PEI, saline vs RT+AD@PSSP). No SDRF is provided.

- iProX: IPX0010992000 — https://www.iprox.cn/page/project.html?id=IPX0010992000
- ProteomeXchange: PXD060493 —
  https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD060493
- Publication: Xu C et al., *Cell Rep Med* 2025;6(5):102078, doi:10.1016/j.xcrm.2025.102078
  (PMID 40233744, PMC12147856, open access).
- Organisms: Homo sapiens (HCT-116) and Mus musculus (TC-1).
- Recorded instrument: LTQ Orbitrap (PX and both subprojects) — contradicted by the files, see below.

## What is known

- Subproject IPX0010992001 (HCT-116): 6 `Astral-2_8_FPEP2401539xx-1A.raw` + 5
  `HFX7_FPEP23006918x/19x-1A.raw` = 11 runs.
- Subproject IPX0010992002 (TC-1): 14 runs, `Astral-2_8_FPEP2401539xx-1A.raw` (6) and
  `Astral-2_8_FPEP24015471x/72x/73x-1A.raw` (8).
- The paper's Methods give the replication: three biological replicates per group for cells, four
  for tumour tissue.
- The deposited result tables are TSV text files named `*.xls`. Two of the four are downloadable;
  their only sample identifier is a numeric column header equal to the last two digits of the
  corresponding FPEP run (`69 71 76 68 70 73` for the six non-RT HCT-116 runs, `58 61 63 65 66 60`
  for the six TC-1 cell runs). Neither table carries a group label.
- The two other result tables (HCT-116 post-RT; TC-1 tumour) return HTTP 404 from the download host.

## Why blocked

1. **No run → group map.** Group names appear only in the result-table titles ("PBS and AD-PEI",
   "saline and RT+AD@PSSP"). No file, table header or record field says which FPEP run is PBS and
   which is AD-PEI, nor which runs were irradiated.
2. **The replication counts do not close.** The paper specifies 3 + 3 post-RT HCT-116 samples but
   only five `HFX7_…` runs are deposited (one missing), so even the expected group sizes cannot be
   checked against the deposit.
3. **The ID-block reading is contradicted.** A tempting reading is that consecutive FPEP ranges are
   the two groups (958–961 vs 963–966; 715–723 vs 724–731), but the downloadable table orders the
   HCT-116 columns `69 71 76 | 68 70 73`, which does not follow the numeric blocks, and intensity
   checks on the paper's own markers (CHEK1/CDK1) do not separate the six columns cleanly. Using
   the ID blocks would be a guess that inverts the treatment contrast if wrong.
4. **Two instruments in one subproject.** The files are Thermo Astral (`Astral-2_8_…`) and HF-X
   (`HFX7_…`) data, while PX and the subprojects declare LTQ Orbitrap. The technical columns are
   file-wide, so a subproject that mixes two instruments cannot be expressed in one SDRF anyway.

## Would unblock

- A sample sheet listing each FPEP run with its group and replicate (and the missing sixth post-RT
  HCT-116 raw file), plus confirmation of the instrument per run.
