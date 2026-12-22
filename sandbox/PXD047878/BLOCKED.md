# PXD047878 - BLOCKED

Tumor-selective effects of active RAS inhibition in pancreatic ductal adenocarcinoma (TMTpro 16plex, one plex, 23 RAW files: fractions F1-F24 without F10).

**Missing:** the TMTpro channel to sample map. The methods describe two mouse cell lines, each with DMSO or 10 nM RMC-7977 for 24 h in triplicate (12 samples) plus four pooled samples. No source found says which channel holds which sample or pool.

## Checked

| Source | Result |
|---|---|
| PRIDE record, https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD047878 | Design only, no channels |
| https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/03/PXD047878/sample_list.csv | RAW file, experiment "KPC" and fraction number; no channels |
| .../proteinGroups.txt | Reporter columns are numbered 1 to 16 for "KPC", no sample names |
| .../mzTab.mztab.gz | Identification only, no assay, sample or label entries |
| RAW headers (all 23 files) and the rest of the PRIDE file list (MaxQuant .apl files) | No sample or channel information; no mqpar.xml or experimental design |
| Preprint full text, PMC10723304 (doi:10.1101/2023.12.03.569791) | Contains no proteomics methods or channel table |
| Nature paper, PMC11111406 (doi:10.1038/s41586-024-07379-z) | Same methods text as PRIDE, no channels |
| Nature supplement, https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-024-07379-z/MediaObjects/ files 41586_2024_7379_MOESM1_ESM.pdf to MOESM5_ESM.xlsx | Tables 1-10 list the reagent kit only; the source data have no proteomics sheet (Fig. 6d is missing); no channel named in the PDFs |

Not checked: the two preprint supplements (media-1.xlsx, media-2.xlsx). bioRxiv answered HTTP 429 and the Europe PMC archive did not download completely.

## Also open

- The second cell line is K18905 in the methods and in PRIDE, but K18509R in the results, the figure and Supplementary Table 5 of the Nature paper.
- The composition of the four pooled samples is not described.
- Fraction 10 is not deposited, and fraction 8 is named F8_R3.

## Needed to unblock

A table from the submitters with cell line, treatment, replicate or pool for each of the 16 TMTpro channels.
