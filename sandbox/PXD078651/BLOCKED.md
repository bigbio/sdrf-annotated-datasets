# PXD078651: blocked

Reason: the mouse cell line, primary cells or tissue used in either experiment is not stated in any public source read, so characteristics[organism part] (required by the corpus curation rules) cannot be filled.
Unblock: the cell type or cell line for the TurboID and the PNGase F experiments, from the submitter, an updated PRIDE record or the publication.

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD078651 (no publication linked; mouse only).
- Sample sheets metadata_turboID_LE2127.csv and metadata_glyco_LE1968.csv: https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/12/PXD078651/
- MQ_combined.zip: txt/summary.txt and txt/parameters.txt.
- Headers of the ten .raw files; SampleInfo.xml of the fifteen .d.zip files.
- Europe PMC searches: no publication for this study found. A web search tool declined the request and was not retried. The Spectronaut .sne file was not read.

## Partial files
Both SDRFs have the sample-to-file mapping established; only organism part / cell type and other sample attributes are missing.
- PXD078651-turboid-dia.sdrf.tsv (15 runs), manifest PXD078651.evidence.json
- PXD078651-glyco-dda.sdrf.tsv (10 runs), manifest PXD078651-glyco-dda.evidence.json
- Glyco: deposited x240917_LE1968_05 to _08 correspond to acquisition files _07 to _10 named in the sheet and the search (original path and sample name in the raw headers).
