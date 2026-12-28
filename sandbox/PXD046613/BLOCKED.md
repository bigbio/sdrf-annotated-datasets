# PXD046613 - BLOCKED

**Project:** Phospho proteomic profiling of Olaparib in UWB1.289 cells
**Publication:** PMID 38454145, PMC10987601, doi:10.1038/s44320-024-00025-w
**Reason:** no TMT10 channel-to-sample map was found. The protocol combines the samples (three dishes each for DMSO and 4 uM Olaparib) into one TMT10 experiment, but none of the sources read says which channel holds which dish, or what the other channels contain.
**Unblock:** the submitters provide the TMT10 channel table (channel, treatment, replicate, any empty or other channels) and say whether the 03126 fractions and the 07429 injections come from the same labelled mixture.

## What was checked

- PRIDE record and file list (https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD046613): 27 RAW (.raw.gz) and 27 Mascot search (.dat) files; no sample sheet or design file
- Start of each of the 27 Mascot .dat files (https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/05/PXD046613/); 26 parameter blocks were read (F494939.dat returned nothing). No channel or sample names in them
- Article full text (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10987601/fullTextXML): three independent replicates and TMT labelling are stated, the channel assignment is not
- Supplementary datasets EV1, EV3, EV4 and EV5 (from https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10987601/supplementaryFiles): result tables, no channel assignment seen in their sheet names and text cells
- Records of the sibling deposits PXD046536 (expression) and PXD046614 (thermal proteome profiling): protocol text and part of the file list; no channel table seen

## Not checked

- Supplementary datasets EV2 and EV6 and the appendix PDFs: the Europe PMC archive download timed out before reaching them and the publisher link answered HTTP 503
- The analysis repository named in the data availability statement (https://github.com/saezlab/COSMOS-TPP): not enabled for this session, and the request to add it was denied by the session permission check. It was not fetched by any other route
- GEO GSE243208 (transcriptomics) and the RAW file headers

## Technical facts read from the deposit (for a later annotation)

- 03126_F1_R1: 24 fractions (C01 to C24); parameter blocks read for 23. Variable modifications: Acetyl (Protein N-term), Oxidation (M), TMT6plex (N-term). No phosphorylation searched. Search instrument setting Q-Exactive, user QEx_01
- 07429_F1_R1, R2, R3: one position (A01), three files. Variable modifications also include Phospho (ST) and Phospho (Y). User Lumos_01
- All blocks read: fixed Carbamidomethyl (C) and TMT6plex (K); Trypsin/P, 3 missed cleavages; precursor 10 ppm, fragment 0.02 Da
- The article says phosphopeptide samples were measured without fractionation three times, so the 03126 fractions appear to be a different preparation from the 07429 injections; this is an inference
