# PXD021179: BLOCKED (no SDRF built)

Rat aortic scaffolds, two TMT 11-plex sets, 20 bRP fractions each, Q Exactive HF (Tissue Eng Part A 2022, doi 10.1089/ten.tea.2021.0146).

## Established from the deposit
- Files to plex and fraction (WorkflowInputFiles table of the .msf): F1.1-F1.20 = QEHF_181005_06..25; F2.1-F2.20 = QEHF_181005_31..50.
- Channel to group (column headers of the protein xlsx):
  F1: 126 DLN, 127N DBNN, 127C DLDC, 128N/128C LNSC, 129N/129C LNO, 130N/130C LDCSC, 131N/131C LDCO.
  F2: 126 DBNN, 127N DLN, 127C DBNDC, 128N/128C BNNSC, 129N/129C BNNO, 130N/130C BNDCS, 131N/131C BNDCO.

## Why blocked
The protocol reports n=6 scaffolds, but each implant group has two channels. No accessible source says whether the two channels are two
animals, two pools, or two aliquots of one pool, so the biological sample behind each source name cannot be asserted.
(The pairs differ by a median 0.12-0.44 log2 in protein abundance, which does not settle it.)

## Sources tried
PRIDE record; deposited xlsx and .msf tables; Europe PMC (abstract only; preprint PPR241932 full-text XML returned HTTP 500);
publisher supplement (HTTP 403); figshare (nothing). The bioRxiv preprint 10.1101/2020.11.21.392654 was not obtained: the download was
rate limited, and a further attempt was stopped by the session's permission classifier. It was not retried.

## Needed to unblock
The preprint or paper methods / supplementary group table stating what each of the two channels per group contains.
With that, the SDRF (440 rows) follows directly from the maps above.
