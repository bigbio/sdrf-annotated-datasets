# PXD015325: BLOCKED

Reason: no-channel-map. The ten TMT channels cannot be assigned to strain, arsenite treatment or biological replicate from any source that could be read.
Unblock: A channel-to-sample table from the authors, or a readable copy of Table S3 (Proteomic Data) if its headers name the channels.

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD015325 (12 raw, 12 peak and 12 search archives; no design file)
- Article text (author manuscript): https://pmc-oa-opendata.s3.amazonaws.com/PMC7263400.1/PMC7263400.1.txt states hog1-delta cells with Hog1 or Hog1-3C, untreated in duplicate and 1 mM sodium arsenite for 1 h in triplicate, but no channel order.
- One SEQUEST search archive (364483_out.tgz) and the start of one peak archive: scan-level files with no sample names. One raw header: TMT 10plex method, no sample map.
- Supplement: not read (publisher returned 403; the PMC copy served a browser check; Europe PMC does not serve it as the article is not open access).

## Draft
PXD015325.sdrf.tsv (12 fractions x 10 channels) carries verified technical metadata; source names are channel-neutral and genotype and treatment are 'not available'.
