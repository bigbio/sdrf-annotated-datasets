# PXD082317 — BLOCKED

`PXD082317` is held in `sandbox/PXD082317/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

## Why BLOCKED — channel-evidence ladder exhausted

| # | Source checked | Result |
|---|---|---|
| 1 | Paper + supplementary | Full article (`mmc5.pdf`), STAR Methods, Figures S1–S8 and all supplementary workbooks (`mmc1.pdf`, `mmc2–4.xlsx`) read. The paper reports proteomic analyses of catechol-treated DLD-1 and H460 cells (Figure 2D/E volcano plots: catechol vs DMSO; Table S2 per-cell-line log2FC). The Methods describe TMTpro 18plex labelling, 24 fractions, LC-MS/MS and Comet search, but **state no channel→sample assignment and no full sample/replicate layout**. No supplementary table lists TMT channels (Table S1 metabolites, Table S2 differential proteins, Table S3 TH expression, Table S4 patient characteristics). |
| 2 | Deposited PRIDE files (`files/all` v3 API; file list asserted to contain PXD082317) | 72 files = 24 raw + 24 mzXML + 24 mzId only. No sample sheet, experimental design, MaxQuant/Comet parameter file, PD study file, or reporter matrix. PRIDE v3 `/samples` and `/experiments` endpoints return 404. Range-read raw header (`Fr1`) holds only instrument/method/sample fi

**Status:** **BLOCKED** — no SDRF was built.

## Files

- `sandbox/PXD082317/BLOCKED.md` — this note
- No SDRF was built (see reason above).
