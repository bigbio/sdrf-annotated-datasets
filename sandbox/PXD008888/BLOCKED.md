# PXD008888 - BLOCKED (no channel-to-condition map for much of the deposit)

## Established
- Human SILAC chromatin proteomics (ChEP and Nascent Chromatin Capture), the in-house part of ProteomeHD (Kustatscher et al. 2019, PMID 31690884, doi:10.1038/s41587-019-0298-5).
- PRIDE lists 827 raw files. The deposited MaxQuant experimentalDesignTemplate.txt (inside MaxQuant_output.zip) assigns all of them to 62 experiment codes (80 SILAC ratios). The 5 files of g3_KW35_wE_2 are written "+E" in the template and "E" in the deposit; this match is by name. Per-experiment list: experiments.tsv.
- Run-to-experiment map and the label set of each group (g1, g3, g4) are therefore known.
- Search settings (parameters.txt; paper Online Methods): MaxQuant 1.5.2.8, carbamidomethyl (C) fixed, oxidation (M) and protein N-terminal acetyl variable, precursor 4.5 ppm (main search), FTMS MS2 20 ppm, ITMS MS2 0.5 Da, up to 2 missed cleavages, trypsin (project table), match between runs off.
- NCC1 (3 experiments, 63 files): nascent chromatin is heavy and mature chromatin light (Alabert et al. 2014, PMID 24561620, Fig. 2 legend). Linking g4_NCC1_A/B/C to that study rests on the project table (NCC1 = PMID 24561620).
- GK1 (23 experiments, 391 files): Table 1 of Kustatscher et al. 2014 (PMID 24534090) gives light/medium/heavy conditions and cell lines for published experiments. It does not use the deposit's experiment codes. Some codes can be linked by run names (serum, camptothecin, radiation, TNF-alpha); the repeated estradiol/tamoxifen (EHT_1..6), macroH2A and cell-cycle codes include label swaps in that table, and no source says which code is which.

## Not established
- KW experiments (24 codes, 208 files) and NCC2 to NCC5 (12 codes, 165 files), together 373 of 827 files: unpublished. The project-level Supplementary Table S2 gives cell lines, treatment sets and label sets per group, but not which condition is in which SILAC channel, or which condition each KW code is. NCC inhibitors are stated as undisclosed.
- The NCC1 orientation was not carried over to NCC2 to NCC5, and run-name tokens (ET, nE, wE) were not used to assign channels.

Reason: the condition in each SILAC channel cannot be established for at least 373 of 827 raw files (KW and NCC2-5), and the link from several published GK1 codes to their conditions is ambiguous.
Unblock: a table from the submitter giving, for each of the 62 experiment codes in experimentalDesignTemplate.txt, the cell line and the condition in the light, medium and heavy channel (including the NCC2-NCC5 inhibitors, or confirmation that they stay undisclosed), and which experiments are biological replicates.

## Sources checked
- https://www.ebi.ac.uk/pride/archive/projects/PXD008888 (record, file list, Supplementary_Table_S2.xlsx, MaxQuant_output.zip: design template and parameters.txt)
- https://www.biorxiv.org/content/10.1101/582247v1 (supplementary archive: its Table S2 is byte-identical to the PRIDE copy)
- https://www.pure.ed.ac.uk/ws/files/122461480/NBT_version_for_PURE.pdf (accepted manuscript, Online Methods)
- https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3983682/fullTextXML
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4283098
- https://www.ebi.ac.uk/pride/archive/projects/PXD000493 (record and file list: the 2014 classifier deposit, files renamed; no name overlap)
- https://github.com/Rappsilber-Laboratory/ProteomeHD (web page: no conditions file seen)
