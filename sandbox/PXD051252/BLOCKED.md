# PXD051252 — BLOCKED

`PXD051252` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD051252)) is held in `sandbox/PXD051252/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

PXD051252 (jPOST JPST003023) deposits no raw or acquisition files. Its four files are two .xls result tables and two .zip archives that repackage those tables (JPST003023_all.zip also nests proteomics.zip). No .raw, peak list or search-engine output is present, so comment[data file] has nothing valid to reference and no SDRF was built. The four names listed in raw_files.json are not acquisition files.

## Public Sources Checked

- ProteomeXchange XML: https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD051252&outputMode=XML (version 1, hosted by jPOST)
- jPOST FTP listing and download of all four files: ftp://ftp.jpostdb.org/JPST003023/
- Archive contents of JPST003023_all.zip and proteomics.zip: only the two .xls tables, the nested proteomics.zip and macOS metadata entries
- Cell-text search of the deposited spreadsheets: 59 distinct Mascot result names (F025590.dat to F026257.dat range) are cited, none deposited; no .raw, .mgf or .mzML names found
- Publication: https://doi.org/10.3390/cancers16091678 (PMC11083089), Methods, Results and Data Availability Statement, which names only JPST003023 / PXD051252
- Publisher supplement: https://www.mdpi.com/article/10.3390/cancers16091678/s1 (Table S1 and S2; same cell values as the deposited tables apart from the title cell)
- Europe PMC supplementaryFiles for PMC11083089: request failed with HTTP 429 (the publisher copy above was used instead)

## What Would Unblock This Dataset

The submitter deposits the LTQ FT acquisition files for the excised 2D-DIGE spots, with a map from each file to its spot and the gel or sample the spot was picked from.

## Files

- `sandbox/PXD051252/BLOCKED.md` — this note
- No SDRF was built (see reason above).
