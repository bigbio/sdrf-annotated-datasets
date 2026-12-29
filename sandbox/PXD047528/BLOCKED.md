# PXD047528 - BLOCKED (no sample-to-clinical-group map; deposited raw files do not match the published acquisition)

## Established
- Publication: Ahmed et al., J Neurovirol 2022 (PMID 35639337, PMC9945916, doi:10.1007/s13365-022-01077-0). It reports plasma from 13 patients (8 people with HIV, 5 with herpes virus infections; HIV group split into cognitively normal, MND and HAD), perchloric-acid precipitation, trypsin, timsTOF Pro, 7 min gradient, DDA library plus diaPASEF, Spectronaut.
- Table 1 of the paper lists age, sex and diagnosis per patient but no sample identifier or run name.
- Deposit: 30 Thermo raw files (15 DDA dated 2019-11-18, 15 DIA dated 2020-01-07) for 15 sample codes (03M, 23Y, 32S, 41S, 44S, 47Y, 50V, 590, 60P, 61Q, 62R, 67W, 74D, 77K, 9T2), and one Spectronaut report.
- Raw-file headers name a Q Exactive with an Eksigent nanoLC. The DIA method file name indicates a 45 min gradient (method duration 58 min). The folder names are 20191118_SA_HIVplasmaCSF and 20200107_HIVplasmaMSternandPCA_DIA.
- The deposited report has 15 columns named after .d runs (7min_DIA_HIVPCA1 to HIVPCA15). No .d data are deposited, and the report carries no sample codes or clinical groups.
- The Zenodo record of a later reanalysis (doi:10.5281/zenodo.11216899) holds protein and peptide tables for this study with columns 1_Slot1 to 15_Slot1; no clinical labels were seen in its file list or table headers.
- The paper has no supplementary files in the PMC record; Europe PMC does not serve it as open access (text read from NCBI efetch).

Reason: No public source links any of the 15 sample codes to a patient, diagnosis, sex or age. The sample count (15) differs from the paper (13), and the deposited Thermo Q Exactive runs are not the timsTOF Pro diaPASEF runs that the paper and the PRIDE record describe.

Unblock: The submitter provides a table linking each sample code to group (HIV cognitively normal, MND, HAD, HSV-1, HSV-2, VZV, or other/control) and patient, explains the two extra samples, and states which acquisition the deposited raw files belong to (or deposits the timsTOF .d runs with their own map).

## Public evidence
- https://www.ebi.ac.uk/pride/archive/projects/PXD047528
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9945916/
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/03/PXD047528/
- https://zenodo.org/records/11216899
