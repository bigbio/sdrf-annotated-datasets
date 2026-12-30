# PXD026278: BLOCKED (no-channel-map)

Reason: no-channel-map. The deposit is one TMTpro-labelled, 24-fraction experiment (wp-esf_178), but no source read states which reporter channel holds which treatment or DMSO replicate.

Unblock: obtain the per-channel sample table for wp-esf_178 (TMTpro channels: degrader, dose, DMSO replicate, and any empty channel) from the submitter or corresponding author (Fischer lab), or from the authors' webtool if they grant access.

## Established
- Paper: Xiong et al., Cell Chem Biol 2021, PMID 34314730, doi 10.1016/j.chembiol.2021.07.002, PMC9339248. It lists wp-esf_178 as PXD026278.
- Human KELLY neuroblastoma cells (CVCL_2092), from Table S1 and the paper.
- Table S1 lists 12 degrader treatments for wp178 (treatments 52-63), all KELLY, 5 h: XY-07-155 (1 and 5 uM), XY-07-156 (1 and 5 uM), XY-08-008, -009, -010, -011 (1 uM), XY-08-012 (1 and 5 uM), XY-08-013 (1 and 5 uM).
- The paper and PRIDE protocol state that DMSO controls were biological triplicates. The number of used and empty channels in this plex is not stated.
- 24 raw files, esf2_00364.raw to esf2_00387.raw. The deposited search output lists these 24 files in one search.
- Instrument: Orbitrap Eclipse (PRIDE and the header of esf2_00364.raw). SPS-MS3 workflow, CID MS2.
- Search (deposited pep.xml, Proteome Discoverer 2.4): trypsin, 2 missed cleavages; static TMTpro (K, peptide N-term) and carbamidomethyl (C); variable oxidation (M), phospho (S, T, Y), protein N-terminal acetyl, Met-loss and Met-loss+acetyl; Sequest HT tolerances 10 ppm and 0.2 Da.

## Conflicts between sources
- Fragment tolerance: 0.2 Da in the Sequest HT settings, 0.6 Da in the paper and PRIDE protocol.
- Precursor tolerance: 10 ppm (Sequest HT settings, paper), 20 ppm (PRIDE protocol).
- Variable modifications: the paper and PRIDE protocol name only methionine oxidation; the search output lists more.

## Sources tried for the channel map
- PRIDE record and file list (25 files: 24 raw, 1 pep.xml; no design or sample sheet).
- Paper full text (NCBI efetch, PMC9339248).
- Supplements from the publisher: Table S1 (mmc3.xlsx, every sheet), mmc4.xlsx and mmc5.xlsx (searched for channel labels), and the PDFs mmc1, mmc2 and mmc6 (text search). Europe PMC supplementaryFiles refused (article not open access).
- Code record doi 10.5281/zenodo.5020560 (analysis scripts only, no sample sheet).
- Deposited pep.xml: header and search settings, first 14.9 MB of about 272 MB (the transfer was cut off). No channel assignment or study factors in the settings.
- Header of esf2_00364.raw (first 1 MiB): sequence name wp-esf_178, method and instrument; no channel assignment found.
- Authors' webtool https://proteomics.fischerlab.org: its API requires authorization (HTTP 401); not accessed further.

The order of treatments in Table S1 or in the result columns is not a channel order and was not used.
