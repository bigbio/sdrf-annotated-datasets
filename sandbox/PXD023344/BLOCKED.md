# BLOCKED: PXD023344 - TMT channel map not documented

No SDRF is provided. The conditions are known, but no source says which TMT channel holds which sample.

## What is known

- Ten raw files, `1.raw` to `10.raw`: fractions 1 to 10 of one TMT 6-plex experiment, as listed in the deposited Proteome Discoverer file. Q Exactive HF-X.
- Six samples: PANC-1 cells treated with anlotinib or DMSO for 48 h, three biological replicates each.

## What was checked

| source | result |
|---|---|
| Paper (PMC7969999, doi:10.3389/fcell.2021.649265), full text | "labeled using Tandem Mass Tags"; no channel is named |
| `Data_Sheet_1.docx` | text has figure legends only, no channels |
| `Data_Sheet_2.xlsx` | Tables S1-S4: primers, transcriptomics, Cox analysis, GSEA; no channels |
| PRIDE record, https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD023344 | no channel is named |
| https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/09/PXD023344/Set_of_10_files.msf (study definition, read by HTTP range) | channels 126 to 131 have the default names "Set of 10 files - [126]" and so on, with empty factor values |
| https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/09/PXD023345/Set_of_4_files.msf (phosphoproteome of the same study) | the same default names |
| Raw file headers (first 1.5 MB of each of the 10 files) | file names 1 to 10 and vial positions, no sample or channel text |

In both .msf files channel 126 has the sample type "Control" and all others "Sample". With three DMSO samples this cannot be the design. It looks like a program default, so it is not used.

## Unblock

The channel (126, 127, 128, 129, 130, 131) of each of the six samples, from the submitters. The final Proteome Discoverer result (.pdResult) or a protein table with channel and sample names would also do.
