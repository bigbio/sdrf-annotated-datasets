# PXD076428 - BLOCKED (no file-to-sample map; deposit and paper disagree)

## What is established
- Human (Homo sapiens) peripheral-blood NK cells (CD56+CD3-, flow sorted), label-free DIA proteomics. The PRIDE protocol describes IL-2 (500 IU/ml, 18 h) stimulation.
- 26 raw files, AH-1 to AH-26 (AH-7 to AH-19 carry a "-Rep" suffix), plus a Spectronaut report and settings export.
- Raw headers (25 of 26 read; AH-6 reset the connection): Q Exactive Plus, method DIA_160min-205min_69win-35%, acquired August to September 2021.
- Settings export: Spectronaut 19.1 directDIA, human Swiss-Prot with isoforms, Trypsin/P, 2 missed cleavages, fixed Carbamidomethyl (C), variable Acetyl (protein N-term) and Oxidation (M).
- The export lists every run with Condition "Not Defined" and a running Replicate number 1 to 26 in file-name order. This number is not evidence of biological replicates.

## Disagreements
- Samples: the paper (PMID 41831610) reports proteomics of 6 donors, n=5 IL-2 stimulated and n=6 unstimulated. The deposit holds 26 runs. No source says which runs are these, or what the others are.
- Instrument and method: the paper describes an Orbitrap Astral with a Vanquish Neo; the PRIDE protocol describes a Q Exactive Plus; the PRIDE instrument field says Q Exactive HF. The raw headers say Q Exactive Plus.
- Database: PRIDE data processing says mouse; the settings export shows a human database.

## Searched without finding a map
PRIDE record and file list, the Spectronaut report columns and settings export, raw headers, the Europe PMC full text (PMC13100265). The article XML lists no supplementary table. The Europe PMC supplementaryFiles request returned an HTML page instead of an archive. The full text links no code or data repository other than PXD076428. A Europe PMC search found no other publication describing these runs.

Reason: nothing public assigns any of the 26 files to a condition (IL-2 or unstimulated), donor or replicate, and the deposit does not match the paper's proteomics experiment (run count and instrument). Assigning conditions from protein intensities or file numbering would be invention.

Unblock: the submitter provides a table of file name, donor, treatment (with any other conditions) and replicate type for AH-1 to AH-26 (including the meaning of "-Rep"), and confirms whether these Q Exactive Plus runs or an Orbitrap Astral dataset underlie the paper.

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD076428
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/04/PXD076428/
- https://europepmc.org/articles/PMC13100265
- https://doi.org/10.1016/j.jbc.2026.111367
