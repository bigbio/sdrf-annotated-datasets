Reason: PXD085732 is a reanalysis of already annotated public datasets (duplicate), and its deposit holds no mass spectrometry data files.
Unblock: nobody - no new annotation is needed; use the SDRF files of the original datasets. A reanalysis-specific SDRF would be a curator policy decision, since the raw files stay in the original deposits.

# PXD085732: BLOCKED

- The PRIDE record describes a quantmsdiann/DIA-NN reanalysis of public DIA datasets and states that no new samples were prepared and raw files were not re-uploaded.
- The file list (88 files) holds the per-run SDRF files, DIA-NN output archives, QPX archives and one raw_files.raw.zip. That zip contains only raw_files.txt and raw_files.tsv, which list 15,246 raw files with their URLs in the original deposits.
- None of the listed raw file names is a file of this deposit, so comment[data file] cannot point to a file that exists in PXD085732.
- The listed sources are MSV000093870, PXD003539, PXD004701, PXD017199, PXD030304, PXD034128, PXD034623, PXD041421, PXD046357, PXD049412, PXD049692, PXD062685, PXD064049, PXD070049, PXD071075 and ProteoBench Module 7. Each of the 15 accessions has a folder with SDRF files in bigbio/sdrf-annotated-datasets, and ProteoBench Module 7 is there as ProteoBench-Astral-Module7.

Sources checked: PRIDE project record, PRIDE file list, raw_files.raw.zip, the header and first rows of one deposited SDRF (PXD046357, v1.8.1), and the folder names of the community repository. The DIA-NN output and QPX archives were not downloaded. Completeness of the existing SDRF files against each listed raw file was not audited.

Sources:
- https://www.ebi.ac.uk/pride/ws/archive/v3/projects/PXD085732
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2026/10/PXD085732/raw_files.raw.zip
- https://github.com/bigbio/sdrf-annotated-datasets/tree/main/datasets
