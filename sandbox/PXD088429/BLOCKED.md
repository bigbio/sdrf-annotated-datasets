# PXD088429 — BLOCKED

`PXD088429` is held in `sandbox/PXD088429/` (CI-exempt) because its annotation is blocked or did not complete independent review, and is not ready for contribution to `datasets/`.

## Reason

## Why BLOCKED — missing TMTpro-18 channel → sample map

- `mqpar.xml` lists **18 TMTpro labels** (TMTpro16plex-Lys126C, -Lys127N, -Lys127C, -Lys128N,
-Lys128C, -Lys129N, -Lys129C, -Lys130N, -Lys130C, -Lys131N, -Lys131C, -Lys132N, -Lys132C,
-Lys133N, -Lys133C, -Lys134N, TMTpro18plex-Lys134C, TMTpro18plex-Lys135N) for one raw file.
An SDRF therefore needs **18 rows** (one per channel) with a sample identity for each.
- The PRIDE description gives only the study composition: two activation states (resting vs
anti-CD3/CD28-activated) × two/three pull-down conditions (3WJ bait, scrambled RNA control,
beads-only negative control) × 3 replicates. That composes arithmetically to 18 channels
(2 × 3 × 3), but **no source states which TMT channel holds which condition/replicate**.
- The accessible supplement (Data S1–S5, Figures S1–S8, Tables S1–S3) contains no proteomics
sample or channel table; Tables S1/S2 report only 3WJ-vs-scRNA logFC for resting and activated
cells. `mqpar.xml` carries no sample map (only experiment alias
`Molecure_MN_PD_Mar25.raw`). No sample sheet / design file exists 

**Status: BLOCKED (not annotatable).** No SDRF TSV was produced. PXD088429 is a single-run

## Open items / limitations

- **Blocker:** missing per-channel TMTpro-18 sample map (which channel = which activation state,
pull-down condition, and replicate).
- Main publication full text not read: Cloudflare/bot protection at cell.com/ScienceDirect,
Elsevier API key required for `view=FULL`, and the article is not yet in Europe PMC/PubMed/PMC
(published online 2026-12-22). Only Crossref/OpenAlex metadata + abstract and publisher
supplementary files were available.
- PRIDE REST API was down (HTTP 500); PRIDE record was reconstructed from ProteomeCentral PX XML
and the PRIDE FTP directory. PRIDE structured `modifications` says "No PTMs are included in
the dataset" (uninformative; mqpar is authoritative and lists modifications).

## Files

- `sandbox/PXD088429/BLOCKED.md` — this note
- No SDRF was built (see reason above).
