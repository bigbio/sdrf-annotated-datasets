# PXD000493: blocked

**Reason:** No source says which of the 35 SILAC experiments in the deposit ("ICPexperiment1" to "ICPexperiment35", 530 mzML files) is which experiment of Table 1 of the paper. Cell line, light/medium/heavy sample assignment, treatment and replicate status of every file are therefore unknown.

**Unblock:** The submitters provide a table mapping each ICPexperiment number (1-35) to a row of Table 1 (or to cell line, sample per SILAC label and replicate), with the Arg/Lys isotopes used in each experiment.

## What was checked

- PRIDE record and file list: 530 `ICPexperiment<N>file<M>.mzML.gz`, README.txt, parameters.txt, peptides.csv, proteinGroups.csv. https://www.ebi.ac.uk/pride/archive/projects/PXD000493
- proteinGroups.csv header: columns are "Exp 1" to "Exp 35" with no description. Experiments 1-24 have only H/L ratios, 25-35 also M/L and H/M. https://ftp.pride.ebi.ac.uk/pride/data/archive/2014/02/PXD000493/proteinGroups.csv
- mzML headers of a sample of files (experiments 1, 5, 8, 9, 17, 24, 25, 35, file 1): the source file is only "ICP experiment N, file M.RAW". Instruments seen: LTQ Orbitrap Velos (1, 8, 9), LTQ Orbitrap (5, 17, 24, 25, 35).
- Paper (PMID 24534090, PMC3983682, CC BY): Table 1 describes the experiments with letters in three groups, not with the numbers used in the deposit. It has 24 two-label and 11 three-label rows, which agrees with the ratio columns but does not give the order within either group. https://doi.org/10.1002/embj.201387614
- Paper supplements: the random forest input table uses "exp #1" to "exp #35" without descriptions; no supplement read or searched gave a key. https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3983682/supplementaryFiles
- ProteomeHD re-analysis PXD008888: experimentalDesignTemplate.txt maps original raw file names to experiment codes (for example "TNFa_1", "EHT_3", "CR"). It does not use the ICPexperiment numbers, the codes are not explained there, and Supplementary_Table_S2.xlsx describes it only per dataset. Using it would need matching files between the two deposits and decoding the codes. https://www.ebi.ac.uk/pride/archive/projects/PXD008888
- ProteomeHD paper (PMID 31690884): Europe PMC returned no supplementary files and no full text, so its supplements were not read. https://doi.org/10.1038/s41587-019-0298-5

Assigning experiments to Table 1 rows by their order, protein ratios or abundances would be inference, so no SDRF was written.
