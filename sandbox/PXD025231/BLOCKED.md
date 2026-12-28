# PXD025231: not annotated

Reason: The deposit is one TMT 11-plex set (24 fractions, esf_2232.raw to esf_2255.raw), but no public source read says which cell line and VTP-50469 pretreatment arm it holds, or which TMT channel carries which treatment and replicate.

Unblock: The submitters provide, for this accession, the cell line, the pretreatment (DMSO or VTP-50469) and the 11-channel table (channel, IMiD treatment, replicate).

## What was checked

- PRIDE record and file list (https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD025231): 24 raw files and one pep.xml, no design file. The record text is shared with sibling accessions and names three cell lines (MV4;11, MOLM13, OCI-AML2).
- Paper (https://doi.org/10.1038/s43018-022-00366-1, full text PMC9404532): lists PXD025227 to PXD025232, PXD025271 and PXD025272 together and gives no accession-to-cell-line or channel table.
- Search output (https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/03/PXD025231/wp-esf_090_f24_20190227.pep.xml, first 200 kB header and last 100 kB): search settings and the 24 input files; no sample or channel names found in the parts read.
- Header of esf_2232.raw (first 1.5 MB): study label wp-esf_090, method and LC settings; no cell line, treatment or channel names found.
- Sibling PRIDE records PXD025227 to PXD025230, PXD025232, PXD025271, PXD025272: file lists and descriptions; no design file.
- Supplementary files: Europe PMC supplementaryFiles for PMC9404532 returned only one figure image; the publisher site answered HTTP 503 for the supplementary files and the article page. Supplementary Table 2 (the IMiD proteomics results) was therefore not read.

## Search settings found, for a later annotation

Proteome Discoverer 2.2, Sequest HT: trypsin (full; the protocol adds Lys-C), 2 missed cleavages, precursor 10 ppm, fragment 0.6 Da. Static: carbamidomethyl C, TMT6plex K and peptide N-term. Variable: oxidation M, deamidation N/Q, phospho S/T/Y, protein N-term acetyl, Met-loss, Met-loss+acetyl. These differ from the PRIDE and paper text (20 ppm; oxidation as the only variable modification).
