# PXD005273 - BLOCKED

**Project:** Study of the plasma membrane proteome dynamics reveals novel targets of the nitrogen regulation in yeast
**Publication:** Villers et al., Mol Cell Proteomics 2017, PMID 28679684, PMC5587864, doi:10.1074/mcp.M116.064923
**Reason:** no readable source assigns the iTRAQ reporter channels of each deposited run to a condition and biological replicate.
**Unblock:** a table of run, reporter channel, condition (nitrogen source or minutes after ammonium addition) and biological replicate, from the submitters or from the paper's supplementary Tables S5/S6 if their columns state it.

## Why

- The PRIDE sample protocol gives one 4-plex map: 114 control, 115 10 min, 116 30 min, 117 90 min.
- The article describes a time course of 0, 15, 45 and 90 min with three biological replicates, and a steady-state comparison of proline-grown and ammonium-grown cells with four. The file names (Kin_15, Kin_45, Kin_90) follow 15/45/90, not 10/30/90.
- Kin_90_R2_Kin_15_45_90_R3 was searched as iTRAQ 8-plex; no source read gives an 8-plex map.
- Steady-state_R1_R2 (searched as 4-plex) and Steady-state_R3_R4 have no channel map either.
- Kin_15_R1 was searched as 4-plex, but its name lists one time point only, so its four channels are not identified.
- The two ProteinPilot .group files read hold reporter ratios between all channel pairs and no sample names.

## What was checked

- PRIDE record and file list: https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD005273 (7 .dmp files listed as raw, plus .mgf peak lists, .group search files, .xml Mascot exports and .pdf files)
- quantificationofrelativechangemethod.pdf (deposited): statistics only
- Mascot XML headers of Kin_15_R1, Kin_90_R2_Kin_15_45_90_R3 and Steady-state_R1_R2: search settings and label type, no channel map
- Kin_15_R1.group and Kin_90_R2_Kin_15_45_90_R3.group (deposited)
- Article: https://pmc.ncbi.nlm.nih.gov/articles/PMC5587864/ (read through a summarising fetch tool; no reporter assignment was found)
- Supplementary files: Europe PMC supplementaryFiles answers that the article is not open access; the PMC file links return a download interstitial page instead of the file; the publisher page returned HTTP 403. None of the supplements was read.
- Institutional repository copy (https://hdl.handle.net/2078.5/177096): connection reset, not read

## What is known

- Organism: Saccharomyces cerevisiae, CEN.PK113-7D background (article)
- Plasma membrane enriched fractions; trypsin; MMTS; iTRAQ; LC-MALDI on a 4800 MALDI TOF/TOF (PRIDE record)
