# PXD083628 — BLOCKED

`PXD083628` ([archive record](https://www.ebi.ac.uk/pride/archive/projects/PXD083628)) is held in `sandbox/PXD083628/` (CI-exempt) because required SDRF metadata cannot be truthfully established from public sources without fabrication, and is not ready for contribution to `datasets/`.

## Reason

The only deposited raw-data object, 'YAS202507130005-1-WT-3_S3-F4_1_18586.d (2).zip' (2928.64 MB, about 3.07 GB), cannot be downloaded (HTTP 404), so its contents cannot be listed. Its name indicates the single run WT-3, but the deposited Spectronaut experiment records a raw file size of 383,907,871 bytes for WT-3 and at most 729,516,149 bytes for any of the 12 searched runs, so the archive must hold more than that one run (or other content). Which runs, and therefore which samples, are in the deposit cannot be verified. A one-row SDRF (archive = WT-3) would probably be wrong, and per-run rows would invent the archive's membership.

## Public Sources Checked

- PRIDE REST API v3 (accession not in PRIDE)
- https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD083628&outputMode=XML
- https://www.iprox.cn/page/project.html?id=IPX0019373000 (project, subproject and file-list endpoints)
- http://download.iprox.org/IPX0019373000/IPX0019373001/IPX0019373001.xml
- http://download.iprox.org/IPX0019373000/IPX0019373001/chakuwenjian.rar (downloaded and parsed)
- Raw zip: HTTP 404 on download.iprox.org and download.iprox.cn (several encodings); iProX download endpoint returned no link; Aspera not tried (no client installed)
- Europe PMC, sdrf-probe lit search and web search: no publication or preprint of the origin study found (deposit says it was submitted to Virulence; publication pending)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC13799510/ (related paper from the same lab, no proteomics methods)
- bigbio/sdrf-annotated-datasets: no datasets/PXD083628 directory (HTTP 404)

## What Would Unblock This Dataset

['Depositor (iProX IPX0019373000) makes the raw archive downloadable, or re-uploads one archive per .d run.', "Or the depositor provides the archive's file listing: which of the 12 runs it contains.", 'Or someone with an Aspera client downloads it through the iProX page and runs a zip listing.', 'Confirm what the -1/-2/-3 suffixes mean (independent cultures or repeat preparations/injections). The proteomics Methods are not public.']

## Files

- `sandbox/PXD083628/BLOCKED.md` — this note
- No SDRF was built (see reason above).
