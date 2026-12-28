# PXD023664 - BLOCKED (no TMT channel map)

Phosphoproteome and proteome time courses of Schizosaccharomyces pombe after Torin1 treatment (Mak, Jones and Nurse, EMBO J 2021, PMID 34296454): an 85-min course in wild-type and Torin1-resistant cells and a 40-min course in wild-type and tor1-deletion cells, labelled with TMT10plex and measured on an Orbitrap Fusion Lumos. The deposit has 105 raw files and one MaxQuant output archive.

Reason: the reporter-channel to sample assignment is not given in any source that was read. The deposited MaxQuant summary assigns the runs to four mixes (CCC8831 Mix 1 and 2, CCC9825 Mix 1 and 2), but neither it, the paper, the PRIDE record nor supplement Tables EV1 and EV2 say which channel holds which condition, or which mix pair is which time course. Comparing the Table EV1 protein ratios with the deposited reporter intensities (partial proteinGroups.txt, about 3000 matched proteins) did not reproduce the published values, so no map was derived from the data. No SDRF was built.

Unblock: the sample in each TMT channel of each of the four mixes, from the submitter.

Checked: PRIDE record and file list; full paper text (Europe PMC); supplement members s003 (Table EV2), s004 (figure PDF) and s005 (Table EV1); MaxQuant parameters.txt, mqpar.xml, summary.txt and part of proteinGroups.txt. Not retrieved: supplement files s001, s002 and s006 (Europe PMC archive truncated; the PMC links returned an HTML page instead of the files). The paper cites no code repository; its Shiny app (tmak.shinyapps.io/TM_App-Table_EV3) was not examined.

Noted for a later annotation: the deposited search is MaxQuant 1.6.7.0, while the paper and PRIDE state 1.5.0.13. The search used Trypsin/P, fixed carbamidomethyl (C), variable oxidation (M) and protein N-terminal acetyl, plus phospho (STY) for the enriched runs, and 20 ppm FTMS MS/MS tolerance.

https://www.ebi.ac.uk/pride/archive/projects/PXD023664
