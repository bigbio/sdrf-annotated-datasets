# IPX0006217000 (PXD041297) — BLOCKED

- iProX: IPX0006217000 — https://www.iprox.cn/page/project.html?id=IPX0006217000
- ProteomeXchange: PXD041297 — https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD041297

## Status

**BLOCKED — no SDRF generated.** The experiment is TMT-labelled and the channel map exists only in a
deposit file that cannot be downloaded.

## Dataset

C1 (an AMPK activator) in a mouse model of Duchenne muscular dystrophy. Subproject IPX0006217001 is
titled "TMT-labeled" and holds 30 RAW runs (`dmd-1` … `dmd-15`, `dmd2-1` … `dmd2-15`) plus one
spreadsheet `DMD-(1)用.xlsx`.

## Why it is blocked

1. **TMT channels are unassigned.** With a TMT experiment an SDRF needs one row per (run, channel) and
   the sample identity of each channel. The only file that could carry that map is
   `DMD-(1)用.xlsx`, which returns HTTP 404 on the download host (the raw files themselves download
   fine, so the path is correct and the spreadsheet is genuinely unavailable under its recorded name).
2. **The paper does not describe the channel layout in a form usable here.** The declared design is a
   dose comparison (18 mg/kg and 54 mg/kg for 8 weeks) but the record gives no channel table, and the
   run names `dmd-*`/`dmd2-*` carry no group or replicate token.
3. **No search output is deposited** that would list experiments per channel.

## What would unblock it

The `DMD-(1)用.xlsx` sheet (or any TMT design table) stating, for every run, which channels hold which
dose group and replicate.
