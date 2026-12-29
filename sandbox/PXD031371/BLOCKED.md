# PXD031371 (blocked)

Reason: the 10 deposited runs (PROTAC_1 to PROTAC_10) cannot be assigned to DMSO or NC4 treatment, and replicate numbers are not stated anywhere public.
Unblock: the submitter provides treatment, dose, time, cell line and replicate number for each run, and says what PROTAC_11 to PROTAC_20 are.

## Checked
- PRIDE record and file list: https://www.ebi.ac.uk/pride/archive/projects/PXD031371 (10 .d.zip files and combined.pep.xml; no design, manifest or result table)
- Paper text, Fig. 2, supplementary PDF, reporting summary and source-data workbook: https://doi.org/10.1038/s41467-022-29670-1 (PMC9019100). Fig. 2h gives the comparison only; the workbook has no proteomics sheet.
- Head of https://ftp.pride.ebi.ac.uk/pride/data/archive/2022/05/PXD031371/combined.pep.xml: 20 input runs, no condition labels
- SampleInfo.xml inside the .d.zip archives (8 of 10 read; PROTAC_3 and PROTAC_6 could not be fetched): label only

Run-wise reporter signal in the search output was not used to guess the groups: that would be inferring the sample map from results.

## Notes for a later annotation
- Human, 293T cells expressing the H-FF-N-F reporter (Fig. 2h legend); timsTOF Pro 2; DDA-PASEF; label-free.
- Search output: stricttrypsin, 2 missed cleavages; Carbamidomethyl (C) fixed; Oxidation (M) and protein N-terminal acetylation variable; precursor 20 ppm.
- Disagreements with the paper: the search output gives fragment tolerance 25 ppm and MSFragger 3.4; the paper gives 20 ppm and MSFragger 3.1.
