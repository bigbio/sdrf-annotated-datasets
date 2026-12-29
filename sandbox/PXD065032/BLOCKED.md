# PXD065032: not ready for datasets/

The text below is the annotating agent's report.

# PXD065032 - BLOCKED (no SDRF built)

Study: Glocker et al., Proteomics 2026, doi:10.1002/pmic.70179 (PMC13816495). Jurkat 2D-TPP and Kinobeads, TMTpro 16-plex DDA (Orbitrap) and diaPASEF (timsTOF Pro 2), plus a HeLa/E. coli mixture.

## Why
- The TMTpro channel to dose/temperature/condition map is not established. The deposited Metadata.xlsx (TMT sheet) names pools, replicate or temperature pair and raw files, but no channels. The article text states which conditions were combined per plex, not which channel carried which.
- The TMT and diaPASEF parts are one deposit; a guessed or partial SDRF was not built.
- Raw data are deposited only as large .7z archives, so the run names in Metadata.xlsx are not deposit file names.

## Sources tried
- PRIDE record and file list: read. Metadata.xlsx: read. Europe PMC full text: read.
- Supplement (8 files): Europe PMC supplementaryFiles returned "Connection refused" (twice); Wiley downloadSupplement returned HTTP 403; PMC returned a download challenge page. Not worked around.

## Unblock
A per-channel TMTpro layout for the 2D-TPP and Kinobeads plexes (from the authors or the supplement).
