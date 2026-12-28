# PXD044103 BLOCKED

Reason: files-missing. The HDX-MS Waters .raw runs are not deposited as individual files. They are bundled in five .tar.bz2 archives (28-76 GB each), each holding runs of several samples or states and time points, so no comment[data file] in the deposit's file list identifies one run or one sample.
Unblock: The submitter deposits each Waters .raw folder as its own file (for example one .raw.zip per run), with a run sheet giving state or ligand, deuteration time, biological replicate (protein production) and technical replicate.

Detail
- Listed acquisition files: Dataset1_small-ligands, Dataset1_arrestin-Dataset2_15485_25550, Dataset2_16840, Dataset2_arrestin, Dataset3_16840 (all .tar.bz2). The other files are Ion_Outputs.tar.bz2 (search output) and ACKR3_sequence.txt.
- The leading bytes of each archive show run folders named like date_ACKR3_state_time_NN.raw (60, 63, 33, 30 and 27 folder entries respectively). These names are inside the archives, not in the deposit's file list.
- To resolve with the run sheet: some run names read 15845 where the paper has VUF15485, and the NN suffix does not say whether it counts biological or technical replicates.

Sources
- https://www.ebi.ac.uk/pride/archive/projects/PXD044103
- https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/07/PXD044103/
- https://doi.org/10.1073/pnas.2404000121 (PMC11287255)
