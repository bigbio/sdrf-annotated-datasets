# PXD027897 - BLOCKED

**Project:** Proteomic characterization of hepatic expression signatures affected in ZHX2 liver conditional knockout mice
(Zhang et al., Nat Commun 2023, https://doi.org/10.1038/s41467-023-43439-0). Mus musculus liver, iTRAQ 8plex, DDA.

## What is established
- Proteomics (done by BGI) used liver from Zhx2-WT and Zhx2-KOhep mice 48 h after 2/3 partial hepatectomy (Methods; Fig. 3 legend).
- The deposited Mascot result (`dat.tar.gz`, one .dat file) records iTRAQ 8plex with components 113-119 and 121,
  trypsin, Carbamidomethyl (C) fixed, Oxidation (M) and Deamidated (NQ) variable, 20 ppm / 0.05 Da.
  Its spectrum titles that were inspected cite input files File147697 to File147716.
- Raw data are deposited only as five archives, `Rawdata_1.tar.gz` to `Rawdata_5.tar.gz` (about 13.6 GB together).

## Why no SDRF is proposed
No source read states which mouse or group is in which iTRAQ channel: not the PRIDE record, the article,
its supplementary PDFs, the source-data workbook (the proteomics sheets only point back to PRIDE) or the
Mascot result header, which names only the reporter channels. `sdrf-tools channel-evidence` gathered
the paper and record and the bundle names no channel. Writing the channel rows would mean inventing the map.

## Not done
The raw archives were not downloaded or listed, so the deposited raw file names are not verified here.

## What would unblock it
The submitter's (or BGI's) iTRAQ labelling table: channel 113-121 to mouse ID and genotype (WT or KOhep),
including which channels, if any, are unused or a pooled reference.

## Relevance
Liver-disease related: hepatocyte-specific Zhx2 knockout in liver regeneration and acute liver injury.
