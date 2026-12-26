# PXD016996: BLOCKED

## Reason
The dataset is one TMT 11-plex experiment (36 high-pH fractions) on human NK cells. No source read
says which channel (126 to 131C) holds which sample, or how many samples belong to each condition.
A channel map would have to be invented, so no SDRF was written.

## Established
- Paper: Poznanski et al. 2021, Cell Metabolism 33:1205, https://doi.org/10.1016/j.cmet.2021.03.023 (PMID 33852875).
- Design, from the Figure S5 legend: pbNK or exNK cells, 3 days in malignant ascites (ascTME) or media (Ctl).
- 11 protein samples, TMT11-labelled and pooled (PRIDE sample processing protocol).
- Organism Homo sapiens; instrument Q Exactive HF (PRIDE record).

## Evidence checked
- PRIDE record and file list, https://www.ebi.ac.uk/pride/archive/projects/PXD016996 : 36 raw files and one .msf; no design file.
- The deposited .msf (https://ftp.pride.ebi.ac.uk/pride/data/archive/2021/04/PXD016996/), read in part by HTTP range
  requests (AnalysisDefinition, WorkflowInputFiles, Workflows, WorkflowInfo): the 11 samples are named only by
  run stem and channel, factor values are empty, 126 is typed "Control" and the others "Sample".
  "Control" alone does not identify the cell type, treatment or donor. Other tables were not read.
- Supplemental PDF, https://ars.els-cdn.com/content/image/1-s2.0-S1550413121001303-mmc1.pdf : figure legends and
  Figure S5 heatmaps (one column per condition group, no replicates or channels).
- Requests for mmc2-mmc5 at the same address pattern returned 404 (these names were guesses).
- Europe PMC: abstract only, no PMC copy; the supplementaryFiles request returned nothing.
- Article PDF at cell.com: refused (HTTP 403). The main text and STAR Methods were not read.
- McMaster MacSphere thesis record (https://macsphere.mcmaster.ca/items/7c41126b-f4cb-4daa-9ecd-36375be3773f):
  access denied. Not read.
- Refused downloads were not retried by other routes.

## What would unblock it
A channel table (TMT channel to cell type, treatment and donor) from the authors, or from the STAR Methods,
a supplementary table or the thesis if it states one.
