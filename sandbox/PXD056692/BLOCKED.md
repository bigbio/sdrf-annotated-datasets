# PXD056692: BLOCKED

Reason: no-sample-map. No source links any deposited run to a urine sample or to its protein concentration group (the compared factor), and replicate runs of the 8 replicated samples are not identified.
Unblock: The submitter provides a run-to-sample table giving, for each P4154 (neat) and P4649 (MagNet) file, the donor/sample ID, protein concentration group (<=0.5 or >0.5 g/L) and replicate or reinjection status.

Sources checked
- PRIDE record and file list (https://www.ebi.ac.uk/pride/archive/projects/PXD056692): two zips of Bruker .d data and two DIA-NN output zips; no sample sheet.
- Zip listings: 87 neat runs (P4154), 64 MagNet runs (P4649). Run names are serial codes.
- DIA-NN stats for both searches, the MagNet protein-group matrix header, the neat log command line: file names only.
- Bruker SampleInfo.xml: all 64 MagNet and 31 neat files read; SampleID repeats the serial code, Description is empty. The other neat files were not read.
- Paper (https://doi.org/10.1021/acs.jproteome.5c00060): only the abstract was available through Europe PMC (subscription full text). The Unpaywall lookup was refused without a personal email and was not pursued.
- ACS supplement (https://ndownloader.figshare.com/files/55371407): one figure and one summary table, no per-sample data.
- GitHub repository and Zenodo searches: nothing found.

Further gaps: P4154_04_1_1_8070.d and P4154_79_1_1_8103.d were searched but are not in the deposit (a reinjection of 79 is). No ExoNet runs are deposited.
